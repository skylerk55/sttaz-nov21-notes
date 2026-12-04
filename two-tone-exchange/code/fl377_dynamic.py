"""
FL-377 dynamic instrument test — runner + judge.
Design/bars frozen in DESIGN-fl377-dynamic-instrument-2026-11-20.md BEFORE this run.
Machinery: step2_time_evolution.py lineage (read-only original), official solver convention.
"""
import numpy as np, json, os, sys, resource
from scipy.integrate import solve_bvp, simpson

m, lam, gam = 1.0, 1.0, 0.5
W0 = 0.85
OUT = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(OUT, "fl377_state.json")
NUMBERS = os.path.join(OUT, "fl377_numbers.json")

def save(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f: json.dump(obj, f, indent=1)
    os.replace(tmp, path)

def profile(w, R=40.0, n=800):
    x = np.linspace(0, R, n)
    def fun(x, y):
        f, fp = y
        base = (m*m - w*w)*f - 2*lam*f**3 + 3*gam*f**5
        d2 = np.where(x > 1e-10, base - 2*fp/np.maximum(x, 1e-10), base/3.0)
        return np.vstack((fp, d2))
    sol = solve_bvp(fun, lambda a, b: np.array([a[1], b[0]]), x,
                    np.vstack((0.95*np.exp(-(x/4)**2)+0.05, np.zeros_like(x))),
                    tol=1e-9, max_nodes=20000)
    assert sol.success
    return sol

def stationary(w):
    sol = profile(w)
    xs = np.linspace(0, 40, 8001)
    f, fp = sol.sol(xs)
    V = m*m*f**2 - lam*f**4 + gam*f**6
    Ekin = 4*np.pi*simpson(w*w*f**2 * xs**2, x=xs)
    Egrad = 4*np.pi*simpson(fp**2 * xs**2, x=xs)
    Epot = 4*np.pi*simpson(V * xs**2, x=xs)
    Q = 8*np.pi*w*simpson(f**2 * xs**2, x=xs)
    return dict(w=w, E=Ekin+Egrad+Epot, Q=Q, Ekin=Ekin, Egrad=Egrad, Epot=Epot, f0=float(f[0]))

def evolve(scale, dr, T=160.0, out_dt=0.5):
    sol = profile(W0)
    R = 40.0
    r = np.arange(0, R+dr, dr); N = len(r)
    xs = np.linspace(0, 40, 8001); f0 = sol.sol(xs)[0]
    f_init = np.interp(r, xs, f0) * scale
    dt = 0.4*dr; steps = int(round(T/dt)); out_every = int(round(out_dt/dt))
    phi1, phi2 = f_init.copy(), np.zeros(N)
    pi1, pi2 = np.zeros(N), W0*f_init.copy()
    def lap(u):
        L = np.zeros(N)
        L[1:-1] = (u[2:]-2*u[1:-1]+u[:-2])/dr**2 + (2/r[1:-1])*(u[2:]-u[:-2])/(2*dr)
        L[0] = 6*(u[1]-u[0])/dr**2
        L[-1] = 0.0
        return L
    def accel(a, b):
        s = a*a+b*b; c = (m*m - 2*lam*s + 3*gam*s*s)
        return lap(a)-c*a, lap(b)-c*b
    def reads(a, b, pa, pb):
        s = a*a+b*b
        V = m*m*s - lam*s**2 + gam*s**3
        ga = np.gradient(a, dr); gb = np.gradient(b, dr)
        w4 = 4*np.pi*r**2
        Ekin = simpson((pa**2+pb**2)*w4, x=r)
        Egrad = simpson((ga**2+gb**2)*w4, x=r)
        Epot = simpson(V*w4, x=r)
        Q = 8*np.pi*simpson((a*pb-b*pa)*r**2, x=r)
        num = simpson((a*pb-b*pa)*r**2, x=r); den = simpson(s*r**2, x=r)
        winst = num/den if den > 0 else np.nan
        Rrms = np.sqrt(simpson(s*r**4, x=r)/den) if den > 0 else np.nan
        return dict(Ekin=float(Ekin), Egrad=float(Egrad), Epot=float(Epot),
                    E=float(Ekin+Egrad+Epot), Q=float(Q), winst=float(winst),
                    Rrms=float(Rrms), amp0=float(np.hypot(a[0], b[0])))
    rows = [dict(t=0.0, **reads(phi1, phi2, pi1, pi2))]
    a1, a2 = accel(phi1, phi2)
    for k in range(1, steps+1):
        pi1 += 0.5*dt*a1; pi2 += 0.5*dt*a2
        phi1 += dt*pi1; phi2 += dt*pi2
        phi1[-1] = 0.0; phi2[-1] = 0.0
        a1, a2 = accel(phi1, phi2)
        pi1 += 0.5*dt*a1; pi2 += 0.5*dt*a2
        if k % out_every == 0:
            rows.append(dict(t=round(k*dt, 6), **reads(phi1, phi2, pi1, pi2)))
    return rows

def series(rows, key):
    return np.array([r[key] for r in rows])

def spec_amp(t, x, f):
    # complex amplitude at frequency f (rad/unit t -> cycles: use angular freq)
    w = 2*np.pi*f
    c = np.exp(-1j*w*t)
    return 2*np.mean(x*c)  # for real sinusoid amp*exp(i phase) approx

def analyse(rows):
    t = series(rows, "t")
    win = t >= 5.0
    tw = t[win]
    Ekin = series(rows, "Ekin")[win]; Egrad = series(rows, "Egrad")[win]
    Epot = series(rows, "Epot")[win]; E = series(rows, "E")[win]
    Q = series(rows, "Q")[win]; winst = series(rows, "winst")[win]
    Rrms = series(rows, "Rrms")[win]
    Espace = Egrad + Epot
    x = Egrad/np.mean(Egrad) - 1.0
    y = winst/np.mean(winst) - 1.0
    # FFT dominant freq of x
    dt = tw[1]-tw[0]
    xw = (x - np.mean(x)) * np.hanning(len(x))
    F = np.fft.rfft(xw); freqs = np.fft.rfftfreq(len(x), d=dt)
    mag = np.abs(F); mag[0] = 0
    k = int(np.argmax(mag)); fb = float(freqs[k])
    # spectral amplitudes at fb (unwindowed, detrended)
    xd = x - np.mean(x); yd = y - np.mean(y)
    xa = spec_amp(tw, xd, fb); ya = spec_amp(tw, yd, fb)
    gain = float(abs(ya)/abs(xa)) if abs(xa) > 0 else np.nan
    lag = float(np.angle(ya*np.conj(xa))) if abs(xa) > 0 and abs(ya) > 0 else np.nan
    r_ex = float(np.corrcoef(Ekin, Espace)[0, 1])
    A_slosh = float(np.std(Ekin)/np.mean(E))
    # half splits
    h = len(tw)//2
    halves = []
    for sl in (slice(0, h), slice(h, None)):
        xh = xd[sl]; yh = yd[sl]; th = tw[sl]
        xha = spec_amp(th, xh - np.mean(xh), fb); yha = spec_amp(th, yh - np.mean(yh), fb)
        if abs(xha) > 0 and abs(yha) > 0:
            halves.append((float(abs(yha)/abs(xha)), float(np.angle(yha*np.conj(xha)))))
    out = dict(fb=fb, peak_mag=float(mag[k]), gain=gain, lag=lag, r_ex=r_ex,
               A_slosh=A_slosh, x_amp=float(abs(xa)), y_amp=float(abs(ya)),
               E_drift_win=float((E[-1]-E[0])/E[0]), halves=halves,
               mean_winst=float(np.mean(winst)), mean_Egrad=float(np.mean(Egrad)),
               x_R_amp=None)
    # companion Rrms spectral amp at fb
    xR = Rrms/np.mean(Rrms) - 1.0
    out["x_R_amp"] = float(abs(spec_amp(tw, xR - np.mean(xR), fb)))
    return out

def main():
    state = {}
    if os.path.exists(STATE):
        state = json.load(open(STATE))
    # --- static comparator (frozen §3) ---
    if "static" not in state:
        st = {str(w): stationary(w) for w in (0.80, 0.85, 0.90)}
        def G(wa, wb):
            a, b = st[str(wa)], st[str(wb)]
            return ((wb-wa)/0.85) / ((b["Egrad"]-a["Egrad"])/st["0.85"]["Egrad"])
        state["static"] = dict(profiles=st, G_centred=float(G(0.80, 0.90)),
                               G_low=float(G(0.80, 0.85)), G_high=float(G(0.85, 0.90)))
        save(STATE, state); print("static done", flush=True)
    arms = [("CTRL", 1.00, 0.05), ("PERT+", 1.05, 0.05), ("PERT-", 0.95, 0.05), ("RES", 1.05, 0.10)]
    for name, scale, dr in arms:
        if name in state.get("arms", {}): continue
        rows = evolve(scale, dr)
        state.setdefault("arms", {})[name] = dict(scale=scale, dr=dr, rows=rows,
                                                  analysis=analyse(rows))
        save(STATE, state); print(f"arm {name} done", flush=True)
    # --- t=0 diagnostics (FL-146 cross-check vs official stationary) ---
    st85 = state["static"]["profiles"]["0.85"]
    ctrl0 = state["arms"]["CTRL"]["rows"][0]
    diag = dict(winst0=ctrl0["winst"], winst0_err=abs(ctrl0["winst"]-W0),
                E0=ctrl0["E"], E_stat=st85["E"], E0_rel_err=abs(ctrl0["E"]-st85["E"])/st85["E"],
                Q0=ctrl0["Q"], Q_stat=st85["Q"], Q0_rel_err=abs(ctrl0["Q"]-st85["Q"])/st85["Q"])
    # --- noise pricing (frozen §4 recipe) ---
    A = {k: v["analysis"] for k, v in state["arms"].items()}
    ctrl, pert, pertm, res = A["CTRL"], A["PERT+"], A["PERT-"], A["RES"]
    fb = pert["fb"]
    # CTRL spectral level at fb: recompute ratio from peak magnitudes scaled by x_amp relation:
    # use CTRL x_amp at its own peak as floor proxy AND its amp at pert fb via stored analysis (fb differs);
    # frozen recipe approximation recorded on RESULTS face: floor = CTRL x_amp (at CTRL peak)
    hs = pert["halves"]
    half_gain_sc = abs(hs[0][0]-hs[1][0])/np.sqrt(2) if len(hs) == 2 else np.nan
    half_lag_sc = abs(hs[0][1]-hs[1][1])/np.sqrt(2) if len(hs) == 2 else np.nan
    res_gain = abs(pert["gain"]-res["gain"]); res_lag = abs(pert["lag"]-res["lag"])
    sig_gain = float(np.sqrt(half_gain_sc**2 + res_gain**2))
    sig_lag = float(np.sqrt(half_lag_sc**2 + res_lag**2))
    # --- validity gates (frozen §5) ---
    ctrl_rows = state["arms"]["CTRL"]["rows"]
    Ec = series(ctrl_rows, "E"); Qc = series(ctrl_rows, "Q")
    gates = dict(
        t0_pass=bool(diag["E0_rel_err"] <= 0.005 and diag["Q0_rel_err"] <= 0.005 and diag["winst0_err"] < 1e-6),
        ctrl_E_drift=float((Ec.max()-Ec.min())/Ec[0]), ctrl_Q_drift=float((Qc.max()-Qc.min())/Qc[0]),
        pert_E_change_win=pert["E_drift_win"], pertm_E_change_win=pertm["E_drift_win"])
    gates["ctrl_pass"] = bool(gates["ctrl_E_drift"] <= 0.01 and gates["ctrl_Q_drift"] <= 0.01)
    gates["pert_pass"] = bool(abs(gates["pert_E_change_win"]) <= 0.02 and abs(gates["pertm_E_change_win"]) <= 0.02)
    # --- EXCHANGE bar (frozen) ---
    # spectral peak ratio: pert x_amp vs ctrl x_amp (floor)
    peak_ratio = float(pert["x_amp"]/ctrl["x_amp"]) if ctrl["x_amp"] > 0 else np.inf
    slosh_ratio = float(pert["A_slosh"]/ctrl["A_slosh"]) if ctrl["A_slosh"] > 0 else np.inf
    exchange = bool(pert["r_ex"] <= -0.80 and slosh_ratio >= 10 and peak_ratio >= 10)
    exchange_m = bool(pertm["r_ex"] <= -0.80)
    # --- core judgement (frozen grammar) ---
    G_stat = state["static"]["G_centred"]
    dgain = abs(pert["gain"]-G_stat); lag = pert["lag"]
    lag_line = max(0.30, 3*sig_lag)
    if not (gates["t0_pass"] and gates["ctrl_pass"] and gates["pert_pass"]):
        verdict = "UNRESOLVED"
    elif not exchange and not exchange_m:
        verdict = "NO"
    elif exchange and (dgain > 3*sig_gain or abs(lag) > lag_line):
        verdict = "YES"
    elif exchange:
        verdict = "NO"
    else:
        verdict = "UNRESOLVED"
    numbers = dict(diag=diag, gates=gates, static=state["static"],
                   analysis={k: {kk: vv for kk, vv in v.items()} for k, v in A.items()},
                   pricing=dict(half_gain_sc=float(half_gain_sc), half_lag_sc=float(half_lag_sc),
                                res_gain=float(res_gain), res_lag=float(res_lag),
                                sig_gain=sig_gain, sig_lag=sig_lag, peak_ratio=peak_ratio,
                                slosh_ratio=slosh_ratio),
                   judgement=dict(G_stat=G_stat, G_dyn=pert["gain"], dgain=float(dgain),
                                  three_sig_gain=float(3*sig_gain), lag=lag, lag_line=float(lag_line),
                                  exchange=exchange, exchange_pertminus=exchange_m, verdict=verdict),
                   peak_rss_kb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    save(NUMBERS, numbers)
    print(json.dumps(numbers["judgement"], indent=1))
    print("VERDICT:", verdict)

if __name__ == "__main__":
    main()
