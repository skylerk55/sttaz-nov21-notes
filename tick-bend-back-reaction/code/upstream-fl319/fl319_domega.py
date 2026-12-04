"""
FL-319 — CLOCKS DOWN THE CURVATURE runner.
Design: DESIGN-fl319-clocks-down-the-curvature-2026-11-16.md (FROZEN
Nov 16, 2026). Implements the design exactly: Gates G0 / G1 / G-S /
R1a calibration / R1b anchor / R2 back-reaction, Bars D0 (nulls) ->
D1 (detection) -> S1 (shape) -> S2 (scaling), verdict grammar of
design section 6. No bar is moved here. The perturbation machinery
is FL-306's, generalised to two distinct profiles in THIS file;
fl306_domega.py is not modified.

=====================================================================
DERIVATION (printed before any FL-319 read, per the print-before-
read discipline of FL-306 sec. 7, carried into FL-319 design sec. 3)
=====================================================================
Freeze: m = 1, lam = 1, gam(field) = 0.5, flat space (G = 0).
Probe: gated w_p = 0.85 profile f_p(r) at the origin. Source: gated
profile f_s at separation d z-hat, tone w_s in {0.85 (main), 0.80
(scaling)}. At FIXED probe profile, the source changes the density
the probe's stationary problem sees by
    ds_theta = 2 cos(theta) f_p f_n + f_n^2,
    dmu2(x)  = V''(s_p(r)) * ds_theta(x),   V''(s) = -2 + 3 s,
    d(w^2)   = Int dmu2 f_p^2 d^3x / Int f_p^2 d^3x,
    domega(d, theta) := d(w^2) / (2 w_p).
Components computed once per (source, d):
    J_cross = Int V''(s_p) * 2 f_p^3 f_n d^3x   (x cos theta)
    J_dens  = Int V''(s_p) * f_p^2 f_n^2 d^3x   (theta-blind)
    domega(d, theta) = (cos theta * J_cross + J_dens) / Den / (2 w_p),
    Den = Int f_p^2 d^3x (= 214.9726 for the 0.85 probe, on record).
BACK-REACTION (design R2): the swapped computation -- the source's
own first-order shift due to the probe, roles exchanged:
    domega_back(d, theta) = (cos theta * J_cross' + J_dens')
                            / Den_s / (2 w_s),
with J' computed over the SOURCE's volume against the probe's field
and Den_s = Int f_s^2 d^3x.

RECORDED CONSTRUCTION FACTS (FL-306 sec. 8 class: derivation facts
only, recorded BEFORE any read; identical bars):
(C319-1) MIXED-TONE AVERAGING (the scaling source). FL-306's arms
are same-tone pairs: a common co-rotating frame exists, theta is a
constant of the construction, and Gate G-S licenses the stationary
problem. The scaling pair (w_s = 0.80, w_p = 0.85) has NO common
co-rotating frame: in the probe's frame the source's phase drifts
at Dw = w_s - w_p = -0.05, the cross term oscillates as
2 cos(theta0 + Dw t) f_p f_n, and its average over the beat period
2 pi / |Dw| = 125.66 is zero -- the same averaging FL-305's record
establishes for the counter-rotating pair (cross term at 2 w0) and
FL-313 prices for force. The stationary first-order read licensed
for a mixed-tone pair is therefore the BEAT-AVERAGED shift
    domega_avg(d) := J_dens / Den / (2 w_p),
arm-independent (the density term f_n^2 is time-independent). The
scaling source's judged reads (Bars D1 / S1 / S2, and its
back-reaction gate read, swapped-averaged identically) are
domega_avg; the fixed-theta totals are computed and printed
descriptively at every scaling station and judge nothing. The
main source (same tone) is judged on its arm totals exactly as
FL-306 was. Gate G-S is verified verbatim for the main source;
for the scaling source the build prints the mixed pair's raw
field beat variation descriptively and verifies the averaged
construction's density perturbation is time-independent (it is
f_n^2, stationary by construction).
(C319-2) S2 COMPARISON FORM. Design sec. 5 Bar S2 judges the
scaling profile against the main profile "per arm". Under
(C319-1) the scaling side carries one arm-independent read per
station; the frozen comparison is therefore run against BOTH main
arms, and a station counts as deepening only if the scaling read
exceeds BOTH main arms' |domega| there (the conservative reading).
Recorded here, before reads; the bar's thresholds (4 of 5 / 1 of
5) are unchanged.

FLOORS (design sec. 3 = FL-306 sec. 3 verbatim): floor(d) = max of
 (i) quadrature doubling spread (radial shells 2000 -> 4000 on
     [0, 25]; angular Gauss-Legendre 192 -> 384);
 (ii) tail-gate spread: max deviation under neighbour-field
     variants replacing the gated interpolant by the gated tail
     form (A_t/r') e^{-kappa_fit r'} for r' >= 8, with (A_t,
     kappa_fit) as gated for that source and A_t scaled by
     (1 +- rel_residual of that source's G1);
 (iii) profile doubling spread (n = 600 vs n = 1200 solutions).
A read CERTIFIES iff |domega| >= 5 x floor (design sec. 3).
Main read: profiles n = 1200 at R = 40 (the FL-304 G0(c) route);
neighbour field = the gated source profile's own interpolant for
r' <= 40, gated tail form beyond (reached only by the d = 40 null).

Modes: desk | gate | perturb | judge | run-all
Checkpoint: fl319_state.json (atomic tmp+rename), saved after each
(source, d) point; judge writes fl319_numbers.json.
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import simpson
from numpy.polynomial.legendre import leggauss

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "branch_scan"))
from branch_scan import solve_profile  # noqa: E402  UNMODIFIED

M, LAM, GAM = 1.0, 1.0, 0.5
W_PROBE = 0.85
SOURCES = {
    "main": dict(w=0.85, ladder=[8.0, 10.0, 12.0, 14.0, 20.0],
                 kappa=0.526782687642637,
                 record=dict(f0=1.0633443474195214, E=337.6411715718055,
                             Q=365.45335472254436,
                             Rrms=3.5343998026304293),
                 s_table={8.0: 0.139414, 10.0: 0.104400, 12.0: 0.081187,
                          14.0: 0.064617, 20.0: 0.034794}),
    "scaling": dict(w=0.80, ladder=[12.3, 15.4, 18.4, 21.5, 30.7],
                    kappa=0.6,
                    record=dict(f0=1.0563980986526773,
                                E=997.9097227299864,
                                Q=1172.3416200611618,
                                Rrms=4.687520001678896),
                    s_table={12.3: 0.173405, 15.4: 0.122998, 18.4: 0.090390,
                             21.5: 0.066255, 30.7: 0.023325}),
}
FAR_D = 40.0
ARMS = {"+": 0.0, "-": np.pi}
GS_BAR = 1e-10
NULL_BAR = 1e-12
EPS_BACK = 0.02                      # design R2, frozen
CERT = 5.0                           # certification multiple
STRAIN = 0.05                        # FL-306 strain clause
STATE = os.path.join(HERE, "fl319_state.json")
NUMS = os.path.join(HERE, "fl319_numbers.json")
N306 = os.path.join(ROOT, "fl306-build", "fl306_numbers.json")
MC_SEED = 319
MC_DRAWS = 20000


def Vpp_of_s(s):
    return -2.0 * LAM + 6.0 * GAM * s


# ------------------------------------------------------------ checkpoint --
def ckpt_load():
    if os.path.exists(STATE):
        with open(STATE) as fh:
            return json.load(fh)
    return {}


def ckpt_save(state):
    tmp = STATE + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(state, fh, indent=1)
    os.replace(tmp, STATE)


# ----------------------------------------------------------------- sols ---
_SOL = {}


def get_sol(w, n):
    key = (w, n)
    if key not in _SOL:
        _SOL[key] = solve_profile(w, 40.0, n=n)
    return _SOL[key]


def profile_den(sol):
    xx = np.linspace(0, 40.0, 8000)
    f, _ = sol.sol(xx)
    return float(4 * np.pi * simpson(f**2 * xx**2, xx))


def tail_form(rp, A_t, kap):
    rp = np.asarray(rp, dtype=float)
    out = np.zeros_like(rp)
    pos = rp > 1e-12
    out[pos] = (A_t / rp[pos]) * np.exp(-kap * rp[pos])
    out[~pos] = A_t * 1.0
    return out


def make_neighbour(sol, A_t, kap_fit, kind):
    def interp_field(rp):
        rp = np.asarray(rp, dtype=float)
        out = np.empty_like(rp)
        inside = rp <= 40.0
        if np.any(inside):
            out[inside] = sol.sol(rp[inside])[0]
        if np.any(~inside):
            out[~inside] = tail_form(rp[~inside], A_t, kap_fit)
        return out
    if kind == "main":
        return interp_field

    def tail_field(rp):
        rp = np.asarray(rp, dtype=float)
        base = interp_field(rp)
        far = rp >= 8.0
        if np.any(far):
            base[far] = tail_form(rp[far], A_t, kap_fit)
        return base
    return tail_field


def tail_fit(sol, w):
    """FL-305 G1 form (as FL-306 D-G1): fit log(f*r) on r in [8,18]."""
    xx = np.linspace(0, 40.0, 8000)
    fv, _ = sol.sol(xx)
    win = (xx >= 8.0) & (xx <= 18.0)
    xw, fw = xx[win], fv[win]
    A_mat = np.vstack([np.ones_like(xw), -xw]).T
    coef, *_ = np.linalg.lstsq(A_mat, np.log(fw * xw), rcond=None)
    lnA, kap = float(coef[0]), float(coef[1])
    fit = (np.exp(lnA) / xw) * np.exp(-kap * xw)
    relres = float(np.sqrt(np.mean((fw - fit) ** 2))
                   / np.sqrt(np.mean(fw**2)))
    return kap, float(np.exp(lnA)), relres


# ------------------------------------------------------------- integrals --
def components(probe_sol, neigh, d, n_r, n_u, amp=1.0):
    """FL-306's components(), probe/sol generalised: the field at the
    origin is probe_sol; neigh is the other lump's field callable.
    Returns (J_cross, J_dens, Den)."""
    r = np.linspace(0.0, 25.0, n_r)
    u, wu = leggauss(n_u)
    f_r, _ = probe_sol.sol(r)
    Vpp = Vpp_of_s(f_r**2)
    rp = np.sqrt(r[:, None]**2 + d**2 - 2.0 * r[:, None] * d * u[None, :])
    f_n = amp * neigh(rp)
    wgt = (Vpp * f_r**2)[:, None] * (r**2)[:, None] * wu[None, :]
    J_cross = float(2 * np.pi * simpson(
        np.sum(wgt * (2.0 * f_r[:, None] * f_n), axis=1), r))
    J_dens = float(2 * np.pi * simpson(
        np.sum(wgt * f_n**2, axis=1), r))
    Den = profile_den(probe_sol)
    return J_cross, J_dens, Den


QUAD_A = (2000, 192)
QUAD_B = (4000, 384)


def point_passes(probe_w, src_w, d, g1_src, g1_probe):
    """All six variant passes in one direction (probe_w lump at the
    origin, src_w lump as the neighbour). Returns per-arm reads."""
    psolA, ssolA = get_sol(probe_w, 1200), get_sol(src_w, 1200)
    psolB, ssolB = get_sol(probe_w, 600), get_sol(src_w, 600)
    A_t, kap, relres = g1_src["A_t"], g1_src["kappa_fit"], \
        g1_src["rel_residual"]
    neigh = {
        "main": make_neighbour(ssolA["sol"], A_t, kap, "main"),
        "profB": make_neighbour(ssolB["sol"], A_t, kap, "main"),
        "tail": make_neighbour(ssolA["sol"], A_t, kap, "tail"),
        "tailA+": make_neighbour(ssolA["sol"], A_t * (1 + relres), kap,
                                 "tail"),
        "tailA-": make_neighbour(ssolA["sol"], A_t * (1 - relres), kap,
                                 "tail"),
    }
    passes = {}
    passes["main"] = components(psolA["sol"], neigh["main"], d, *QUAD_A)
    passes["quadB"] = components(psolA["sol"], neigh["main"], d, *QUAD_B)
    passes["profB"] = components(psolB["sol"], neigh["profB"], d, *QUAD_A)
    for k in ("tail", "tailA+", "tailA-"):
        passes[k] = components(psolA["sol"], neigh[k], d, *QUAD_A)
    w_probe = probe_w
    out = {}
    for arm, th in ARMS.items():
        vals = {}
        for k, (Jc, Jd, Den) in passes.items():
            vals[k] = float((np.cos(th) * Jc + Jd) / Den / (2 * w_probe))
        main = vals["main"]
        sp_i = abs(vals["quadB"] - main)
        sp_ii = max(abs(vals[k] - main) for k in ("tail", "tailA+", "tailA-"))
        sp_iii = abs(vals["profB"] - main)
        floor = max(sp_i, sp_ii, sp_iii)
        Jc, Jd, Den = passes["main"]
        out[arm] = dict(
            domega=main, variants=vals, spread_quad=sp_i,
            spread_tailgate=sp_ii, spread_profile=sp_iii, floor=floor,
            certified=bool(abs(main) >= CERT * floor),
            strained=bool(abs(main) / w_probe >= STRAIN),
            domega_cross_only=float(np.cos(th) * Jc / Den / (2 * w_probe)),
            domega_dens_only=float(Jd / Den / (2 * w_probe)))
    # beat-averaged read (density channel; judged for mixed tones)
    Jc, Jd, Den = passes["main"]
    avg_main = float(Jd / Den / (2 * w_probe))
    avg_vals = {k: float(v[1] / v[2] / (2 * w_probe))
                for k, v in passes.items()}
    sp_i = abs(avg_vals["quadB"] - avg_main)
    sp_ii = max(abs(avg_vals[k] - avg_main) for k in ("tail", "tailA+",
                                                     "tailA-"))
    sp_iii = abs(avg_vals["profB"] - avg_main)
    avg_floor = max(sp_i, sp_ii, sp_iii)
    out["avg"] = dict(domega=avg_main, variants=avg_vals,
                      spread_quad=sp_i, spread_tailgate=sp_ii,
                      spread_profile=sp_iii, floor=avg_floor,
                      certified=bool(abs(avg_main) >= CERT * avg_floor),
                      strained=bool(abs(avg_main) / w_probe >= STRAIN))
    return out


# ----------------------------------------------------------------- desk ---
def mode_desk(state):
    print("=" * 100)
    print("FL-319 DESK — derivation and frozen tables, BEFORE any read")
    print("-" * 100)
    doc = __doc__
    a = doc.index("=====")
    b = doc.index("=====", a + 5)
    print(doc[a:b + 5])
    print("-" * 100)
    print("FROZEN TABLES (design sec. 2):")
    for name, src in SOURCES.items():
        print(f"  source {name}: w_s = {src['w']}, kappa = {src['kappa']}, "
              f"ladder = {src['ladder']}")
        for d in src["ladder"]:
            print(f"    d = {d:6.1f}   s(d) = {src['s_table'][d]:.6f}")
    print("  probe: w_p = 0.85 at every station; arms theta = 0 / pi; "
          "back-reaction eps = 0.02 (design R2); certification 5 x floor.")
    state["desk"] = dict(printed=True)
    ckpt_save(state)


# ----------------------------------------------------------------- gate ---
def mode_gate(state):
    g = {}
    for name, src in SOURCES.items():
        res = get_sol(src["w"], 1200)
        rec = src["record"]
        diffs = dict(df0=abs(res["f0"] - rec["f0"]),
                     dE=abs(res["E"] - rec["E"]),
                     dQ=abs(res["Q"] - rec["Q"]),
                     dRrms=abs(res["Rrms"] - rec["Rrms"]))
        ok = bool(diffs["df0"] <= 0.01 and diffs["dE"] <= 0.5
                  and diffs["dQ"] <= 0.5 and diffs["dRrms"] <= 0.05)
        print(f"  G0 [{name}] regen n=1200 R=40 (w={src['w']}): "
              f"f0={res['f0']:.4f} E={res['E']:.4f} Q={res['Q']:.4f} "
              f"Rrms={res['Rrms']:.4f}; diffs df0={diffs['df0']:.2e} "
              f"dE={diffs['dE']:.2e} dQ={diffs['dQ']:.2e} "
              f"dRrms={diffs['dRrms']:.2e} -> {'PASS' if ok else 'FAIL'}",
              flush=True)
        kap, A_t, relres = tail_fit(res["sol"], src["w"])
        g1 = bool(abs(kap - src["kappa"]) <= 0.01 and relres <= 0.01)
        print(f"  G1 [{name}] tail fit r in [8,18]: kappa_fit={kap:.6f} "
              f"vs frozen {src['kappa']:.6f} (|d|={abs(kap - src['kappa']):.2e},"
              f" bar 0.01); A_t={A_t:.4f}; rel residual={relres:.3e} "
              f"(bar 1%) -> {'PASS' if g1 else 'FAIL'}", flush=True)
        g[name] = dict(G0=dict(pass_=ok, diffs=diffs, E=res["E"],
                               Q=res["Q"], f0=res["f0"], Rrms=res["Rrms"]),
                       G1=dict(pass_=g1, kappa_fit=kap, A_t=A_t,
                               rel_residual=relres))
    print("  G0 S1 dependency: FL-304 S1 PASSED at all 28 rungs incl. "
          "w=0.80 (dE/dQ = 0.85121) and w=0.85 (0.92390 segment / dev "
          "0.0009), VB-R82 -> BLOCKED-INPUT does not trigger", flush=True)
    # G-S verbatim for the main source (same-tone pair, FL-306's gate)
    sol = get_sol(0.85, 1200)["sol"]
    d = 12.0
    ax = np.arange(-12.0, 12.01, 1.5)
    az = np.arange(-6.0, 26.01, 1.5)
    gx, gy, gz = np.meshgrid(ax, ax, az, indexing="ij")
    pts = np.column_stack([gx.ravel(), gy.ravel(), gz.ravel()])
    rp_ = np.sqrt(np.sum(pts**2, axis=1))
    rn_ = np.sqrt(np.sum((pts - np.array([0.0, 0.0, d]))**2, axis=1))
    fp_ = np.where(rp_ <= 40.0, sol.sol(np.minimum(rp_, 40.0))[0], 0.0)
    fn_ = np.where(rn_ <= 40.0, sol.sol(np.minimum(rn_, 40.0))[0], 0.0)
    T = 2 * np.pi / W_PROBE
    devs = {}
    for arm, th in ARMS.items():
        mx = 0.0
        s_0 = None
        for t in (0.0, T / 4, T / 2, 3 * T / 4):
            phi = (fp_ * np.exp(1j * W_PROBE * t)
                   + np.exp(1j * th) * fn_ * np.exp(1j * W_PROBE * t))
            s_t = np.abs(phi)**2
            if t == 0.0:
                s_0 = s_t
            mx = max(mx, float(np.max(np.abs(s_t - s_0))))
        devs[arm] = mx
        print(f"  G-S [main] arm {arm}: max |s(t)-s(0)| = {mx:.3e} "
              f"(bar {GS_BAR:.0e})", flush=True)
    gs_main = bool(all(v <= GS_BAR for v in devs.values()))
    print(f"  G-S [main]: {'PASS' if gs_main else 'FAIL'}", flush=True)
    # Scaling pair: descriptive beat print (C319-1) -- the raw field of
    # the mixed pair is NOT stationary; the averaged density is.
    sol80 = get_sol(0.80, 1200)["sol"]
    fn80 = np.where(rn_ <= 40.0, sol80.sol(np.minimum(rn_, 40.0))[0], 0.0)
    beat = []
    for t in (0.0, 31.4, 62.8, 94.2):
        phi = fp_ * np.exp(1j * W_PROBE * t) + fn80 * np.exp(1j * 0.80 * t)
        beat.append(np.abs(phi)**2)
    beat_var = float(np.max(np.max(beat, axis=0) - np.min(beat, axis=0)))
    print(f"  G-S [scaling] (descriptive, C319-1): raw mixed-pair s "
          f"variation over the beat = {beat_var:.4f} (expected: the "
          f"pair has no common rotating frame; the judged read is the "
          f"beat-averaged density channel, time-independent by "
          f"construction)", flush=True)
    g["G_S"] = dict(main_pass=gs_main, main_dev=devs,
                    scaling_beat_variation_descriptive=beat_var)
    state["gate"] = g
    ckpt_save(state)
    return g


# -------------------------------------------------------------- perturb ---
def compute_point(state, src_name, d, with_back=True):
    src = SOURCES[src_name]
    g1_src = state["gate"][src_name]["G1"]
    g1_probe = state["gate"]["main"]["G1"] if src_name != "main" \
        else g1_src
    fwd = point_passes(W_PROBE, src["w"], d, g1_src, g1_probe)
    rec = dict(forward=fwd)
    if with_back:
        back = point_passes(src["w"], W_PROBE, d, g1_probe, g1_src)
        for arm in list(ARMS) + ["avg"]:
            e = back[arm]
            e["frac"] = abs(e["domega"]) / src["w"]
            e["flagged"] = bool(e["frac"] > EPS_BACK)
        rec["back"] = back
    for arm in ARMS:
        e = fwd[arm]
        print(f"  [{src_name}] d={d:6.1f} arm {arm}: domega="
              f"{e['domega']:+.6e} floor={e['floor']:.3e} certified="
              f"{e['certified']} strained={e['strained']}", flush=True)
    ea = fwd["avg"]
    print(f"  [{src_name}] d={d:6.1f} avg(dens): domega={ea['domega']:+.6e}"
          f" floor={ea['floor']:.3e} certified={ea['certified']}",
          flush=True)
    if with_back:
        for arm in ARMS:
            e = rec["back"][arm]
            print(f"  [{src_name}] d={d:6.1f} back arm {arm}: "
                  f"domega_back={e['domega']:+.6e} frac={e['frac']:.5f} "
                  f"flagged={e['flagged']}", flush=True)
    return rec


def mode_perturb(state):
    pert = state.get("perturb", {})
    # R1b anchor FIRST: (main, 12.0) forward passes
    anchor = state.get("anchor", {})
    if "first" not in anchor:
        rec = compute_point(state, "main", 12.0)
        anchor["first"] = rec["forward"]
        state["anchor"] = anchor
        pert.setdefault("main", {})["12.0"] = rec
        state["perturb"] = pert
        ckpt_save(state)
    jobs = [("main", d) for d in SOURCES["main"]["ladder"] + [FAR_D]]
    jobs += [("scaling", d) for d in SOURCES["scaling"]["ladder"]]
    for src_name, d in jobs:
        key = str(d)
        if key in pert.get(src_name, {}):
            print(f"  [{src_name}] d={d}: checkpointed, skipped",
                  flush=True)
            continue
        rec = compute_point(state, src_name, d)
        pert.setdefault(src_name, {})[key] = rec
        state["perturb"] = pert
        ckpt_save(state)
    # D0(i) construction nulls: identical code path, amp = 0
    if "null_construction" not in state:
        nulls = {}
        psol = get_sol(W_PROBE, 1200)
        for src_name, d in (("main", 10.0), ("main", 20.0),
                            ("scaling", 15.4), ("scaling", 30.7)):
            src = SOURCES[src_name]
            g1 = state["gate"][src_name]["G1"]
            ssol = get_sol(src["w"], 1200)
            neigh = make_neighbour(ssol["sol"], g1["A_t"],
                                   g1["kappa_fit"], "main")
            for arm, th in ARMS.items():
                Jc, Jd, Den = components(psol["sol"], neigh, d,
                                         *QUAD_A, amp=0.0)
                val = float((np.cos(th) * Jc + Jd) / Den / (2 * W_PROBE))
                nulls[f"{src_name}|{d}|{arm}"] = val
                print(f"  D0(i) null [{src_name}] d={d} arm {arm}: "
                      f"domega={val:.3e} (bar |.| <= {NULL_BAR:.0e})",
                      flush=True)
        state["null_construction"] = nulls
        ckpt_save(state)
    # R1b anchor LAST: recompute (main, 12.0) forward passes fresh
    if "last" not in anchor:
        rec = compute_point(state, "main", 12.0, with_back=False)
        anchor["last"] = rec["forward"]
        state["anchor"] = anchor
        ckpt_save(state)
    return pert


# ---------------------------------------------------------------- judge ---
def shape_read(dw_list, fl_list, s_list):
    """Design sec. 5 Bar S1 on one (source, read-series). dw/fl/s are
    aligned lists over the fittable stations (ladder order)."""
    dw = np.asarray(dw_list, float)
    fl = np.asarray(fl_list, float)
    s = np.asarray(s_list, float)
    y = np.abs(dw) / abs(dw[0])
    x = s / s[0]
    beta = float(np.sum(x * y) / np.sum(x * x))
    resid = y - beta * x
    floor_y = y * np.sqrt((fl / np.abs(dw))**2 + (fl[0] / abs(dw[0]))**2)
    rng = np.random.default_rng(MC_SEED)
    draws = dw[None, :] + rng.normal(0.0, fl[None, :],
                                     size=(MC_DRAWS, len(dw)))
    yb = np.abs(draws) / np.abs(draws[:, [0]])
    betas = np.sum(x[None, :] * yb, axis=1) / np.sum(x * x)
    sigma_beta = float(np.std(betas))
    breaks = [int(i) for i in range(1, len(dw))
              if abs(resid[i]) > 3 * floor_y[i]]
    return dict(x=x.tolist(), y=y.tolist(), beta=beta,
                sigma_beta=sigma_beta, resid=resid.tolist(),
                floor_y=floor_y.tolist(), shape_break_idx=breaks)


def mode_judge(state):
    gate = state["gate"]
    pert = state["perturb"]
    detail = {}
    verdict = None
    riders = []

    gate_fail = []
    for name in SOURCES:
        if not gate[name]["G0"]["pass_"]:
            gate_fail.append(f"G0 ({name})")
        if not gate[name]["G1"]["pass_"]:
            gate_fail.append(f"G1 tail ({name})")
    if not gate["G_S"]["main_pass"]:
        gate_fail.append("G-S (main)")
    if gate_fail:
        verdict = "NOT EXTRACTED (gate)"
        detail["gate_failures"] = gate_fail
    else:
        # R1a calibration vs FL-306's certified table
        n306 = json.loads(open(N306).read())
        calib = {}
        calib_ok = True
        for d in SOURCES["main"]["ladder"]:
            for arm in ARMS:
                got = pert["main"][str(d)]["forward"][arm]["domega"]
                ref = n306["perturb"][str(d)]["arms"][arm]
                bar = max(10 * ref["floor"], 0.005 * abs(ref["domega"]))
                ok = bool(abs(got - ref["domega"]) <= bar)
                calib[f"{d}|{arm}"] = dict(got=got, ref=ref["domega"],
                                           bar=bar, pass_=ok)
                calib_ok &= ok
        detail["calibration"] = dict(per_point=calib, pass_=calib_ok)
        # R1b anchor drift
        anch = {}
        anch_ok = True
        for arm in ARMS:
            f = state["anchor"]["first"][arm]
            l = state["anchor"]["last"][arm]
            bar = max(5 * f["floor"], 1e-9)
            ok = bool(abs(l["domega"] - f["domega"]) <= bar)
            anch[arm] = dict(first=f["domega"], last=l["domega"],
                             bar=bar, pass_=ok)
            anch_ok &= ok
        detail["anchor"] = dict(per_arm=anch, pass_=anch_ok)
        if not calib_ok:
            verdict = "NOT EXTRACTED (calibration)"
            bad = [k for k, v in calib.items() if not v["pass_"]]
            detail["calibration_failures"] = bad
        elif not anch_ok:
            verdict = "NOT EXTRACTED (anchor)"
        else:
            # Bar D0(i) construction nulls
            nulls = state["null_construction"]
            d0i = all(abs(v) <= NULL_BAR for v in nulls.values())
            detail["D0i"] = dict(values=nulls, pass_=bool(d0i))
            # Bar D0(ii) far null, main source d = 40
            far = {}
            d0ii = True
            for arm in ARMS:
                e = pert["main"][str(FAR_D)]["forward"][arm]
                bar = max(5 * e["floor"], 1e-4)
                ok = bool(abs(e["domega"]) <= bar)
                far[arm] = dict(domega=e["domega"], floor=e["floor"],
                                bar=bar, pass_=ok)
                d0ii &= ok
            detail["D0ii"] = dict(per_arm=far, pass_=bool(d0ii))
            if not d0i:
                verdict = "NOT EXTRACTED (null, construction)"
            elif not d0ii:
                verdict = "NOT EXTRACTED (null, far)"
            else:
                verdict, riders = judge_bars(state, detail)
    detail["riders"] = riders
    state["verdict"] = verdict
    state["judge_detail"] = detail
    ckpt_save(state)
    with open(NUMS, "w") as fh:
        json.dump(state, fh, indent=1)
    print("VERDICT:", verdict)
    for r in riders:
        print("RIDER:", r)
    return verdict


def fittable(state, src_name, series):
    """Certified, unflagged (back-reaction), unstrained points of one
    series ('+'/'-' arm totals, or 'avg'), in ladder order."""
    src = SOURCES[src_name]
    pts = []
    for d in src["ladder"]:
        rec = state["perturb"][src_name][str(d)]
        e = rec["forward"][series]
        back_flag = rec["back"][series]["flagged"] if series != "avg" \
            else rec["back"]["avg"]["flagged"]
        pts.append(dict(d=d, domega=e["domega"], floor=e["floor"],
                        certified=e["certified"],
                        strained=e["strained"], back_flagged=back_flag,
                        fit=bool(e["certified"] and not e["strained"]
                                 and not back_flag),
                        cross_only=e.get("domega_cross_only"),
                        dens_only=e.get("domega_dens_only")))
    return pts


def judge_bars(state, detail):
    pert = state["perturb"]
    # Back-reaction LIMITED arms (R2): >= 2 flagged stations
    limited = {}
    for src_name in SOURCES:
        for series in (["+", "-"] if src_name == "main" else ["avg"]):
            pts = fittable(state, src_name, series)
            nflag = sum(int(p["back_flagged"]) for p in pts)
            limited[f"{src_name}|{series}"] = bool(nflag >= 2)
    detail["backreaction_limited"] = limited

    # Bar D1 per source/read
    d1 = {}
    for src_name in SOURCES:
        series_list = ["+", "-"] if src_name == "main" else ["avg"]
        for series in series_list:
            pts = fittable(state, src_name, series)
            ncert = sum(int(p["certified"]) for p in pts)
            bound = max(abs(p["domega"]) + 5 * p["floor"] for p in pts)
            d1[f"{src_name}|{series}"] = dict(
                n_certified=ncert, detected=bool(ncert >= 4),
                upper_bound=bound,
                points=[{k: p[k] for k in ("d", "domega", "floor",
                                            "certified", "strained",
                                            "back_flagged")} for p in pts])
    detail["D1"] = d1

    # Bar S1 per source/read (fittable points only, >= 4 required)
    s1 = {}
    for src_name in SOURCES:
        series_list = ["+", "-"] if src_name == "main" else ["avg"]
        for series in series_list:
            pts = fittable(state, src_name, series)
            fit_pts = [p for p in pts if p["fit"]]
            key = f"{src_name}|{series}"
            if len(fit_pts) < 4:
                s1[key] = dict(read="UNCLEAR (certification)",
                               n_fit=len(fit_pts))
                continue
            s_list = [SOURCES[src_name]["s_table"][p["d"]]
                      for p in fit_pts]
            sr = shape_read([p["domega"] for p in fit_pts],
                            [p["floor"] for p in fit_pts], s_list)
            sr["stations"] = [p["d"] for p in fit_pts]
            if src_name == "scaling" and sr["sigma_beta"] > 0.01:
                sr["read"] = "UNPRICED (noise)"
            elif sr["shape_break_idx"]:
                sr["read"] = "DOES NOT TRACK — SHAPE BREAK"
                sr["break_stations"] = [fit_pts[i]["d"]
                                        for i in sr["shape_break_idx"]]
            elif 0.95 <= sr["beta"] <= 1.05:
                sr["read"] = "TRACKS"
            elif sr["beta"] < 0.95:
                sr["read"] = "DOES NOT TRACK — TICKS FALL FASTER " \
                             "THAN THE BEND"
            else:
                sr["read"] = "DOES NOT TRACK — TICKS REACH FARTHER " \
                             "THAN THE BEND"
            # channel betas (descriptive; main arms only have channels
            # per point on the forward record)
            if series in ARMS:
                for ch in ("cross_only", "dens_only"):
                    vals = [p[ch] for p in fit_pts]
                    if all(v is not None for v in vals):
                        csr = shape_read(vals,
                                         [p["floor"] for p in fit_pts],
                                         s_list)
                        sr[f"beta_{ch}"] = csr["beta"]
            s1[key] = sr
    detail["S1"] = s1

    # Bar S2 — scaling vs main, matched by ladder index (C319-2)
    s2_counts = {}
    s2_detail = {}
    main_ladder = SOURCES["main"]["ladder"]
    scal_ladder = SOURCES["scaling"]["ladder"]
    for arm in ARMS:
        cnt = 0
        rows = []
        for i, (dm, ds) in enumerate(zip(main_ladder, scal_ladder)):
            em = pert["main"][str(dm)]["forward"][arm]
            es = pert["scaling"][str(ds)]["forward"]["avg"]
            both = bool(em["certified"] and es["certified"])
            deep = bool(both and abs(es["domega"]) > abs(em["domega"]))
            cnt += int(deep)
            rows.append(dict(index=i, d_main=dm, d_scaling=ds,
                             main_domega=em["domega"],
                             scaling_domega=es["domega"],
                             both_certified=both, deepening=deep,
                             ratio=(abs(es["domega"]) / abs(em["domega"])
                                    if em["domega"] != 0 else None)))
        s2_counts[arm] = cnt
        s2_detail[arm] = rows
    detail["S2"] = dict(counts=s2_counts, per_arm=s2_detail)
    deep_arms = [a for a in ARMS if s2_counts[a] >= 4]
    flat_arms = [a for a in ARMS if s2_counts[a] <= 1]
    if len(deep_arms) == 2:
        s2_read = "PROFILE DEEPENS WITH SOURCE E/Q"
    elif len(flat_arms) == 2:
        s2_read = "DOES NOT DEEPEN"
    else:
        s2_read = "DEEPENING MIXED"
    detail["S2_read"] = s2_read

    # Headline assembly (design sec. 6 order)
    riders = []
    main_det = [d1["main|+" ]["detected"], d1["main|-"]["detected"]]
    if not any(main_det):
        verdict = "NO SHIFT WITHIN FLOOR — MAP RESULT, THIS FREEZE"
    else:
        reads = []
        unclear = False
        for arm in ARMS:
            key = f"main|{arm}"
            if limited[key]:
                riders.append(f"main arm {arm}: BACK-REACTION LIMITED")
                unclear = True
                continue
            r = s1[key].get("read", "UNCLEAR (certification)")
            reads.append(r)
            if r.startswith("UNCLEAR"):
                unclear = True
        if unclear and not reads:
            verdict = "UNCLEAR (back-reaction)"
        elif any(r.startswith("UNCLEAR") for r in reads):
            verdict = "UNCLEAR (certification)"
        elif all(r == "TRACKS" for r in reads) and len(reads) == 2:
            verdict = ("TICK PROFILE TRACKS THE SPACE CURVE — "
                       "MAP RESULT, THIS FREEZE")
        elif reads:
            verdict = ("TICK PROFILE DOES NOT TRACK THE SPACE CURVE — "
                       "MAP RESULT, THIS FREEZE")
        else:
            verdict = "UNCLEAR (certification)"
    # Riders: scaling S1, S2, limited arms
    sr = detail["S1"].get("scaling|avg", {})
    riders.append(f"scaling shape (S1): {sr.get('read', 'n/a')}"
                  + (f" beta={sr['beta']:.4f} +- {sr['sigma_beta']:.2e}"
                     if "beta" in sr else ""))
    riders.append(f"scaling (S2): {s2_read} "
                  f"(counts per main arm: {s2_counts})")
    for key, lim in limited.items():
        if lim and not key.startswith("main|"):
            riders.append(f"{key}: BACK-REACTION LIMITED")
    for arm in ARMS:
        r = detail["S1"].get(f"main|{arm}", {})
        if "beta" in r:
            riders.append(f"main arm {arm} shape: {r['read']} "
                          f"(beta={r['beta']:.4f} +- "
                          f"{r['sigma_beta']:.2e})")
    return verdict, riders


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run-all"
    state = ckpt_load()
    if mode in ("desk", "run-all"):
        mode_desk(state)
    if mode in ("gate", "run-all"):
        print("== GATE (G0, G1, G-S) ==", flush=True)
        mode_gate(state)
    if mode in ("perturb", "run-all"):
        print("== PERTURB ==", flush=True)
        mode_perturb(state)
    if mode in ("judge", "run-all"):
        print("== JUDGE ==", flush=True)
        mode_judge(state)


if __name__ == "__main__":
    main()
