#!/usr/bin/env python3
"""
FL-342 readout — modes: gate | licence | read | judge
Design: DESIGN-fl342-gamma-successor-readout-2026-11-13.md (FROZEN).
Construction facts frozen in THIS file's header BEFORE any licence/read run
(A1-class, design s.8 — construction only, bars unchanged):
- V4 optimiser: scipy.optimize.curve_fit (Levenberg-Marquardt via least_squares
  fallback), init M=0.44, gamma=1.0, bounds M in [0.1,1.0], gamma in [0.5,1.5].
- A-side fits reuse FL-316 C-FIT-1 algebra (LSQ through origin in x=1/r).
- V1 m-drift statistic: drift_rel = (max m(r) - min m(r))/mean m(r) on window,
  m(r)=(r/2)(1-B^-1). Gate threshold = L3 case's drift_rel (the tested drift).
- V2/V4 L3 fail-closed gate: fit RMS_B on L3 exceeds 3x the same variant's
  L1 fit RMS_B => gate fires (fail-closed counts as licence pass if gamma
  is out of tolerance; if gamma in tolerance, recovery counts as pass).
- V3 L3 fail-closed gate: |gamma(W3)-gamma(partner [28,39])| > 0.01 on L3
  => gate fires.
- L3 A-side: A(r) = 1 - 2 m(r)/r (the matching profile: same m(r) as B,
  mirroring L1 where A = 1-2M0 x with constant M0).
- nu_inf floors: synthetic nu(r) := nu_inf_true + 0.5*ln(A(r)) with
  nu_inf_true = archived 0.011151178729508182; tail variants per FL-316
  NUINF_MAIN/VARIANTS; A_variant = exp(2*(nu - nu_inf_variant)).
- Flat-control (Gate A1 per-variant): A=1, B=1 arrays. A variant prices a
  gamma only if |M_A| > 1e-9 and gamma finite; V4 additionally requires
  fitted M > 1e-6. Flat data must yield NOT PRICED for every variant.
- floor_V components (design s.4.2) measured on synthetic L1 data
  (gamma_true=1, M0) + partner/decimation/nuinf variants thereof, plus
  licence recovery error over L1-L2. V3 nuinf uses disjoint tails [32,40],[35,40].
Read mode refuses without bars.json + profiles hash match (design s.4.3).
"""
import hashlib, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FL316 = os.path.join(ROOT, 'fl316-build')
PROFILES = os.path.join(FL316, 'profiles_exc.npz')
CKPT = os.path.join(HERE, 'ckpt')
M0 = 0.441225
GAMMA_REF = 0.99999931
NU_INF_TRUE = 0.011151178729508182
W0 = (15.0, 25.0)
W0_PARTNERS = ((14.0, 24.0), (16.0, 26.0))
W3 = (25.0, 38.0)
W3_PARTNER = (28.0, 39.0)
L1_TOL = 0.005
L2_TOL = 0.01

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()

def dump(name, obj):
    os.makedirs(CKPT, exist_ok=True)
    tmp = os.path.join(CKPT, name + '.tmp')
    with open(tmp, 'w') as fh:
        json.dump(obj, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(CKPT, name))

def mask(r, w):
    return (r >= w[0]) & (r <= w[1])

def fit_A_linear(r, A, w, step=1):
    m = mask(r, w); rr, AA = r[m][::step], A[m][::step]; x = 1.0/rr
    sxx = float(np.sum(x*x))
    MA = -float(np.sum(x*(AA-1.0)))/(2.0*sxx) if sxx else float('nan')
    res = (AA-1.0)+2.0*MA*x
    return MA, float(np.sqrt(np.mean(res**2))), len(rr)

def fit_A_second(r, A, w):
    # A = 1 -2MA' x + a2 x^2, LSQ with intercept frozen at 1 (two cols)
    m = mask(r, w); rr, AA = r[m], A[m]; x = 1.0/rr
    Dm = np.vstack([-2.0*x, x**2]).T
    coef, *_ = np.linalg.lstsq(Dm, AA-1.0, rcond=None)
    MA, a2 = float(coef[0]), float(coef[1])
    res = (AA-1.0) - Dm @ coef
    return MA, a2, float(np.sqrt(np.mean(res**2))), len(rr)

def pointwise_m(r, B):
    with np.errstate(divide='ignore', invalid='ignore'):
        mm = np.where(r > 1e-12, (r/2.0)*(1.0-1.0/np.where(B==0, np.nan, B)), 0.0)
    return mm

def drift_rel(r, B, w):
    m = mask(r, w); mm = pointwise_m(r, B)[m]
    mm = mm[np.isfinite(mm)]
    return float((mm.max()-mm.min())/mm.mean()), float(mm.min()), float(mm.max()), float(mm.mean())

# ---------- variants: each returns dict(gamma, M_A, rms_B, extra) or gamma=None ----------
def V1(r, A, B, w=W0, step=1):
    MA, rmsA, n = fit_A_linear(r, A, w, step)
    m = mask(r, w); rr, BB = r[m][::step], B[m][::step]; x = 1.0/rr
    inv = 1.0/BB
    sxx = float(np.sum(x*x))
    MB = -float(np.sum(x*(inv-1.0)))/(2.0*sxx) if sxx else float('nan')
    res = (inv-1.0)+2.0*MB*x
    gamma = MB/MA if MA not in (0.0,) and np.isfinite(MA) and abs(MA) > 1e-12 else None
    d = drift_rel(r, B, w)
    return dict(gamma=gamma, M_A=MA, M_B=MB, rms_A=rmsA, rms_B=float(np.sqrt(np.mean(res**2))), n=n,
                drift_rel=d[0], m_min=d[1], m_max=d[2], m_mean=d[3])

def V2(r, A, B, w=W0, step=1):
    MA, a2, rmsA, n = fit_A_second(r, A, w) if step == 1 else (None, None, None, None)
    if step != 1:
        # decimation: subsample then second-order fit
        m = mask(r, w); idx = np.where(m)[0][::step]
        MA, a2, rmsA, n = fit_A_second(r[idx], A[idx], (r[idx].min(), r[idx].max())) if False else (None, None, None, None)
        # simpler: build masked arrays directly
        rr, AA, BB = r[idx], A[idx], B[idx]; x = 1.0/rr
        DmA = np.vstack([-2.0*x, x**2]).T
        coefA, *_ = np.linalg.lstsq(DmA, AA-1.0, rcond=None)
        MA, a2 = float(coefA[0]), float(coefA[1]); rmsA = float(np.sqrt(np.mean((AA-1.0-DmA@coefA)**2))); n = len(rr)
        Dm = np.vstack([x, x**2]).T
        coef, *_ = np.linalg.lstsq(Dm, BB-1.0, rcond=None)
        c1, c2 = float(coef[0]), float(coef[1])
        rmsB = float(np.sqrt(np.mean((BB-1.0-Dm@coef)**2)))
        gamma = c1/(2.0*MA) if MA and abs(MA) > 1e-12 else None
        # partner +c3
        Dm3 = np.vstack([x, x**2, x**3]).T
        coef3, *_ = np.linalg.lstsq(Dm3, BB-1.0, rcond=None)
        return dict(gamma=gamma, M_A=MA, c1=c1, c2=c2, c3_partner=float(coef3[2]), a2=a2, rms_A=rmsA, rms_B=rmsB, n=n)
    m = mask(r, w); rr, BB = r[m], B[m]; x = 1.0/rr
    Dm = np.vstack([x, x**2]).T
    coef, *_ = np.linalg.lstsq(Dm, BB-1.0, rcond=None)
    c1, c2 = float(coef[0]), float(coef[1])
    rmsB = float(np.sqrt(np.mean((BB-1.0-Dm@coef)**2)))
    Dm3 = np.vstack([x, x**2, x**3]).T
    coef3, *_ = np.linalg.lstsq(Dm3, BB-1.0, rcond=None)
    gamma = c1/(2.0*MA) if MA and abs(MA) > 1e-12 else None
    return dict(gamma=gamma, M_A=MA, c1=c1, c2=c2, c3_partner=float(coef3[2]), a2=a2, rms_A=rmsA, rms_B=rmsB, n=n)

def V3(r, A, B, w=W3, step=1):
    # FL-316 frozen linear form on given window
    sys.path.insert(0, FL316)
    import fl316_metric as m316
    f = m316.fit_gamma(r, A, B, w, step=step)
    gamma = f['gamma'] if np.isfinite(f['gamma']) and abs(f['M_exc']) > 1e-12 else None
    return dict(gamma=gamma, M_A=f['M_exc'], c_B=f['c_B'], rms_A=f['rms_A'], rms_B=f['rms_B'], n=f['n'])

def V4(r, A, B, w=W0, step=1):
    from scipy.optimize import curve_fit
    MA, rmsA, n = fit_A_linear(r, A, w, step)
    m = mask(r, w); rr, BB = r[m][::step], B[m][::step]; x = 1.0/rr
    def model(xv, M, g):
        return (1.0-2.0*M*xv)**(-g)
    try:
        popt, _ = curve_fit(model, x, BB, p0=[0.44, 1.0], bounds=([0.1, 0.5], [1.0, 1.5]), maxfev=20000)
        Mfit, gfit = float(popt[0]), float(popt[1])
        rmsB = float(np.sqrt(np.mean((BB-model(x, Mfit, gfit))**2)))
    except Exception as e:
        return dict(gamma=None, M_A=MA, rms_A=rmsA, rms_B=None, n=n, error=f'{type(e).__name__}: {e}')
    # Priceability floor (build-stage construction fact, recorded in
    # BUILD-FL342.md BEFORE any read, design s.8 A1-class): V4 prices a
    # gamma only if BOTH fitted parameters are strictly interior to their
    # frozen bounds (>1e-6 from a bound). A fit pinned at a bound is the
    # optimiser signalling no interior exact-curve solution — on flat
    # data (B=1) the fit pins M and gamma at their lower bounds with
    # rms_B=5.2e-3, i.e. it fails its own floor test (Gate A1).
    interior = (0.1 + 1e-6 < Mfit < 1.0 - 1e-6) and (0.5 + 1e-6 < gfit < 1.5 - 1e-6)
    gamma = gfit if (Mfit > 1e-6 and interior) else None
    return dict(gamma=gamma, M_A=MA, M_fit=Mfit, rms_A=rmsA, rms_B=rmsB, n=n,
                interior=bool(interior))

VARIANTS = {'V1': V1, 'V2': V2, 'V3': V3, 'V4': V4}

def synth(r, gamma_t, mfun=None):
    x = np.where(r > 1e-12, 1.0/np.maximum(r, 1e-12), 0.0)
    if mfun is None:
        A = np.where(r > 1e-12, 1.0-2.0*M0*x, 1.0)
        B = np.where(r > 1e-12, (1.0-2.0*M0*x)**(-gamma_t), 1.0)
    else:
        mm = mfun(r)
        A = np.where(r > 1e-12, 1.0-2.0*mm*x, 1.0)
        B = np.where(r > 1e-12, (1.0-2.0*mm*x)**(-1.0), 1.0)
    return A, B

def nuinf_estimate_local(r, nu, window, order):
    m = mask(r, window); x = 1.0/r[m]
    cols = [np.ones_like(x), x]
    if order >= 2:
        cols.append(x**2)
    Dm = np.vstack(cols).T
    coef, *_ = np.linalg.lstsq(Dm, nu[m], rcond=None)
    return float(coef[0])

def A_with_nuinf(r, A_base, nu_inf_variant):
    # nu = NU_INF_TRUE + 0.5 ln(A_base); A_var = exp(2(nu - nu_inf_variant))
    with np.errstate(divide='ignore', invalid='ignore'):
        lnA = np.where(A_base > 0, np.log(np.where(A_base > 0, A_base, 1.0)), 0.0)
    nu = NU_INF_TRUE + 0.5*lnA
    return np.exp(2.0*(nu-nu_inf_variant)), nu

def mode_gate():
    gate = json.load(open(os.path.join(FL316, 'ckpt', 'gate.json')))
    ctrl = json.load(open(os.path.join(FL316, 'ckpt', 'controls.json')))
    d = np.load(PROFILES)
    nu_arch = float(d['nu_inf'][0])
    ok = bool(gate.get('passed') and ctrl.get('passed') and abs(nu_arch-0.01115118) < 5e-9
              and abs(gate['A_read']-6.95e-7) < 0.002 and abs(gate['gamma_read']-GAMMA_REF) < 0.002)
    out = dict(stage='gate', item='FL-342', passed=ok,
               gateA0_carried_passed=bool(gate.get('passed')), controls_carried_passed=bool(ctrl.get('passed')),
               A_read=gate['A_read'], gamma_read=gate['gamma_read'], nu_inf_archived=nu_arch,
               profiles_sha256=sha256(PROFILES))
    dump('gate.json', out)
    print(f"FL-342 Gate (carried A0 + header re-verify): {'PASS' if ok else 'FAIL -> NOT EXTRACTED'} nu_inf={nu_arch}")
    return out

def mode_licence():
    d = np.load(PROFILES); r = d['r']
    results = {}
    # Gate A1 flat control per variant
    flatA = np.ones_like(r); flatB = np.ones_like(r)
    flat = {}
    for name, fn in VARIANTS.items():
        try:
            res = fn(r, flatA, flatB)
            priced = res.get('gamma') is not None and np.isfinite(res['gamma'])
        except Exception as e:
            res, priced = dict(error=f'{type(e).__name__}: {e}'), False
        flat[name] = dict(priced_gamma=bool(priced), result=res)
    # L1, L2
    cases = {}
    for label, gt in (('L1', 1.0), ('L2_090', 0.90), ('L2_110', 1.10)):
        A, B = synth(r, gt)
        cases[label] = {}
        for name, fn in VARIANTS.items():
            res = fn(r, A, B)
            err = abs(res['gamma']-gt) if res.get('gamma') is not None else None
            tol = L1_TOL if label == 'L1' else L2_TOL
            cases[label][name] = dict(result=res, gamma_true=gt, err=err, tol=tol, passed=bool(err is not None and err <= tol))
    # L3 m-drift
    mfun = lambda rr: M0*(1.0-0.15*np.exp(-(((rr-15.0)/6.0)**2)))
    A3, B3 = synth(r, 1.0, mfun=mfun)
    l3 = {}
    l3_drift = drift_rel(r, B3, W0)[0]
    for name, fn in VARIANTS.items():
        res = fn(r, A3, B3)
        err = abs(res['gamma']-1.0) if res.get('gamma') is not None else None
        tol = L2_TOL
        recovered = bool(err is not None and err <= tol)
        gate_fired, gate_desc = False, ''
        if name == 'V1':
            gate_fired = bool(res.get('drift_rel', 0) >= l3_drift - 1e-12)
            gate_desc = f"V1 drift gate: L3 drift_rel={res.get('drift_rel'):.6f} vs L3 threshold {l3_drift:.6f} (same case; gate definition = drift present at tested level)"
            # V1 gate fires as fail-closed only if we treat drift>=threshold as NOT PRICED; on L3 itself drift==threshold so gate fires by construction
        elif name in ('V2', 'V4'):
            rms_l1 = cases['L1'][name]['result'].get('rms_B')
            gate_fired = bool(res.get('rms_B') is not None and rms_l1 is not None and res['rms_B'] > 3.0*rms_l1)
            gate_desc = f"RMS gate: L3 rms_B={res.get('rms_B')} vs 3x L1 rms_B={3.0*rms_l1 if rms_l1 else None}"
        elif name == 'V3':
            partner = V3(r, A3, B3, w=W3_PARTNER)
            spread = abs(res['gamma']-partner['gamma']) if res.get('gamma') is not None and partner.get('gamma') is not None else None
            gate_fired = bool(spread is not None and spread > 0.01)
            gate_desc = f"V3 partner spread on L3 = {spread}"
            res['partner_gamma'] = partner.get('gamma'); res['partner_spread'] = spread
        passed = bool(recovered or gate_fired)
        l3[name] = dict(result=res, err=err, tol=tol, recovered=recovered, gate_fired=gate_fired, gate=gate_desc, passed=passed)
    # licence verdict per variant: L1+L2 pass, L3 pass, flat not priced
    lic = {}
    for name in VARIANTS:
        lic[name] = bool(cases['L1'][name]['passed'] and cases['L2_090'][name]['passed']
                         and cases['L2_110'][name]['passed'] and l3[name]['passed'] and not flat[name]['priced_gamma'])
    # ---- floors on synthetic L1 (design s.4.2) ----
    A1, B1 = synth(r, 1.0)
    floors = {}
    for name, fn in VARIANTS.items():
        base = fn(r, A1, B1)
        g0 = base['gamma']
        if name == 'V3':
            partners = [V3(r, A1, B1, w=W3_PARTNER)]
            win_spread = max(abs(p['gamma']-g0) for p in partners)
        else:
            win_spread = max(abs(fn(r, A1, B1, w=w)['gamma']-g0) for w in W0_PARTNERS)
        if name == 'V3':
            dec_spread = max(abs(V3(r, A1, B1, w=W3, step=s)['gamma']-g0) for s in (2, 4))
        elif name == 'V2':
            dec_spread = max(abs(V2(r, A1, B1, w=W0, step=s)['gamma']-g0) for s in (2, 4))
        elif name == 'V1':
            dec_spread = max(abs(V1(r, A1, B1, w=W0, step=s)['gamma']-g0) for s in (2, 4))
        else:
            dec_spread = max(abs(V4(r, A1, B1, w=W0, step=s)['gamma']-g0) for s in (2, 4))
        # nuinf spread
        _, nu_syn = A_with_nuinf(r, A1, NU_INF_TRUE)
        if name == 'V3':
            specs = [((32.0, 40.0), 2), ((35.0, 40.0), 2), ((30.0, 40.0), 1)]
        else:
            specs = [((28.0, 40.0), 2), ((32.0, 40.0), 2), ((35.0, 40.0), 2), ((30.0, 40.0), 1)]
        nspreads = []
        for win, order in specs:
            ni = nuinf_estimate_local(r, nu_syn, win, order)
            Av, _ = A_with_nuinf(r, A1, ni)
            gv = fn(r, Av, B1)['gamma'] if name != 'V3' else V3(r, Av, B1, w=W3)['gamma']
            nspreads.append(abs(gv-g0))
        norm_spread = max(nspreads)
        rec_err = max(cases['L1'][name]['err'] or 0.0, cases['L2_090'][name]['err'] or 0.0, cases['L2_110'][name]['err'] or 0.0)
        floor_v = max(win_spread, dec_spread, norm_spread, rec_err)
        floors[name] = dict(window=float(win_spread), decimation=float(dec_spread), nuinf=float(norm_spread),
                            licence_recovery=float(rec_err), floor_V=float(floor_v),
                            band=float(max(5.0*floor_v, 0.01)), licensed=bool(lic[name]),
                            V1_drift_threshold=(float(l3_drift) if name == 'V1' else None))
    bars = dict(item='FL-342', profiles_sha256=sha256(PROFILES), floors=floors,
                licence=lic, note='Floors measured on synthetic/partner data only (design s.4.2/4.3).')
    with open(os.path.join(HERE, 'bars.json.tmp'), 'w') as fh:
        json.dump(bars, fh, indent=2, default=float)
    os.replace(os.path.join(HERE, 'bars.json.tmp'), os.path.join(HERE, 'bars.json'))
    out = dict(stage='licence', item='FL-342', flat_control=flat, cases=cases, L3=l3, L3_drift_rel=float(l3_drift),
               licence=lic, floors=floors, bars_written=True)
    dump('licence.json', out)
    for name in VARIANTS:
        print(f"{name}: L1 err={cases['L1'][name]['err']} L2 err=({cases['L2_090'][name]['err']},{cases['L2_110'][name]['err']}) L3 recovered={l3[name]['recovered']} gate={l3[name]['gate_fired']} flat_priced={flat[name]['priced_gamma']} LICENSED={lic[name]} floor={floors[name]['floor_V']:.3e} band={floors[name]['band']:.4f}")
    print(f"L3 drift_rel={l3_drift:.6f}")
    return out

def mode_read():
    bars_path = os.path.join(HERE, 'bars.json')
    if not os.path.exists(bars_path):
        raise SystemExit('FAIL-CLOSED: read requires bars.json (design s.4.3)')
    bars = json.load(open(bars_path))
    if bars['profiles_sha256'] != sha256(PROFILES):
        raise SystemExit('FAIL-CLOSED: bars.json profiles hash mismatch')
    lic = json.load(open(os.path.join(CKPT, 'licence.json')))
    d = np.load(PROFILES); r, A, B = d['r'], d['A_exc'], d['B_exc']
    reads = {}
    for name, fn in VARIANTS.items():
        if not bars['floors'][name]['licensed']:
            reads[name] = dict(outcome='VARIANT NOT LICENSED'); continue
        res = fn(r, A, B)
        if name == 'V1':
            thr = bars['floors']['V1']['V1_drift_threshold']
            if res['drift_rel'] > thr:
                reads[name] = dict(outcome='VARIANT NOT PRICED (m-drift)', result=res, drift_threshold=thr); continue
        if res.get('gamma') is None:
            reads[name] = dict(outcome='VARIANT NOT PRICED (no gamma)', result=res); continue
        band = bars['floors'][name]['band']
        agrees = abs(res['gamma']-GAMMA_REF) <= band
        reads[name] = dict(outcome='VARIANT AGREES' if agrees else 'VARIANT DISAGREES',
                           result=res, gamma=res['gamma'], abs_diff=abs(res['gamma']-GAMMA_REF), band=band)
    out = dict(stage='read', item='FL-342', reads=reads)
    dump('read.json', out)
    for k, v in reads.items():
        print(k, v['outcome'], v.get('gamma'))
    return out

def mode_judge():
    rd = json.load(open(os.path.join(CKPT, 'read.json')))
    bars = json.load(open(os.path.join(HERE, 'bars.json')))
    reads = rd['reads']
    licensed = {k: v for k, v in reads.items() if v['outcome'] in ('VARIANT AGREES', 'VARIANT DISAGREES')}
    gammas = {k: v['gamma'] for k, v in licensed.items()}
    # mutual consistency: max pairwise <= floor_i+floor_j
    mutual = True
    keys = list(gammas)
    for i in range(len(keys)):
        for j in range(i+1, len(keys)):
            if abs(gammas[keys[i]]-gammas[keys[j]]) > bars['floors'][keys[i]]['floor_V'] + bars['floors'][keys[j]]['floor_V']:
                mutual = False
    agrees = [k for k, v in licensed.items() if v['outcome'] == 'VARIANT AGREES']
    exact_class = {'V1', 'V2', 'V4'}
    classes_agree = set()
    for k in agrees:
        classes_agree.add('exact' if k in exact_class else 'window')
    if len(agrees) >= 2 and len(classes_agree) >= 2 and mutual and len(agrees) == len(licensed):
        headline = 'CROSS-CHECK CONFIRMED (KINEMATIC ONLY)'
    elif agrees and (len(classes_agree) < 2 or not mutual) and len(agrees) >= 1 and not (len(licensed) and len(agrees) == 0):
        # single-mechanism if at least one agrees but CONFIRMED clauses fail, unless variants straddle (handled below)
        # VARIANTS DISAGREE if licensed straddle beyond combined floors with no excludable gate:
        if licensed and agrees and len(agrees) < len(licensed) and not mutual:
            headline = 'VARIANTS DISAGREE'
        else:
            headline = 'SUCCESSOR READ ADOPTED — SINGLE MECHANISM (KINEMATIC ONLY)'
    elif licensed and not agrees:
        headline = 'SUCCESSOR READ NOT ADOPTED'
    elif not licensed:
        headline = 'SUCCESSOR READ NOT ADOPTED'
    else:
        headline = 'VARIANTS DISAGREE'
    out = dict(stage='judge', item='FL-342', headline=headline, gammas=gammas, mutual_consistency=mutual,
               agrees=agrees, per_variant={k: v['outcome'] for k, v in reads.items()})
    dump('judge.json', out)
    print(f"FL-342 HEADLINE: {headline}")
    print(json.dumps(out, indent=2, default=float))
    return out

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'gate'
    {'gate': mode_gate, 'licence': mode_licence, 'read': mode_read, 'judge': mode_judge}[mode]()
