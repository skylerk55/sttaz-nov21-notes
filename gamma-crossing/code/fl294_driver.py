"""
FL-294 — a rung exactly at the gravity crossing
G* = 0.0056214, on a branch-certified ladder.
Design: ../DESIGN-fl294-exact-rung-einstein-crossing-2026-11-10.md
(DESIGN FROZEN Nov 10, 2026, Skyler-commissioned Nov 10, 2026;
machinery copied from the FL-267 package verbatim — generation,
Gates 0-3, BVP/FD control admission — with the scored set, the
anchor identities, the section-4 branch-identity certification
and the section-5 grammar of the FL-294 design. Release gate:
FL-292 CERTIFIED (VB-R72) — satisfied Nov 10, 2026.)

Modes:
  smoke — Gate 0 (flat pipeline identity) + Step 9 regeneration with
          Gate 1 at every documented rung (lapse identity incl.) and
          the record-free Gate 1 checks at the non-documented rungs
          + endpoint identity (the §1 read at G = 0.0055 / 0.006
          must reproduce FL-260's judged A = +0.001569 / -0.004959
          within the Gate 2 tolerance 0.002) + control admission at
          the interior rung G = 0.0057 through the §4 ladder (BVP
          attempt + FD validation and FD admission exercised; FD
          A's printed descriptive only). NO other gravitating A is
          priced in smoke (design §8).
  full  — everything in smoke's machinery, plus the §1 read at all
          six scored rungs, Gates 2/3, §4 controls at every rung,
          the Gate 1 endpoint-identity requirement at
          G = 0.0055 / 0.006, §5 scoring + headline grammar
          (strongest rung = G = 0.006), writes fl294_numbers.json,
          checkpointed per rung (atomic temp + rename).
          NOT run by the build; the pipeline launches it in queue
          order.

Machinery provenance (nothing re-invented):
  - gravitating profiles: ../step9_gravity.py, archiving-patched by
    make_patched_step9.py (equations/settings byte-identical except
    the archive block and the design §2 sequence extension);
  - flat BVP profiles: branch_scan.solve_profile (validated solver,
    unmodified), box escalation per FL-211 §2;
  - flat FD profiles: the Step-12 FD Newton method, copied from the
    record's validated implementations (branch_scan/branch_scan_fd.py
    and the FL-206 build) — same residual, Jacobian, Thomas solver,
    damping and RMS < 1e-10 criterion; grid spacing parameterised
    (h = 0.10 is the record's grid; h = 0.05 its refinement);
  - the read: FL-211 §1 / FL-253 §1 chain verbatim (δ = 2mωf² − ε,
    D enclosed deficit, A tail-completed with D(R)/R, whole-field
    E_read under the flat formulas, γ = 1/(1 + A)).
"""
import json
import os
import subprocess
import sys

import numpy as np
from scipy.integrate import cumulative_trapezoid, simpson

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'branch_scan'))
from branch_scan import solve_profile  # noqa: E402  (validated, unmodified)

M = 1.0
A_REF = 0.061245          # census route, ω = 0.85 (FL-211/FL-223/FL-250)
GAM_REF = 0.942289
GATE0_TOL = 0.002
MOVE_BAND = 0.002         # §5 CLOSER/FARTHER band; Gate 2 precision
AT_EINSTEIN = 1.3e-4
WINDOW = (0.804, 1.204)
SUBBAND = (0.804, 1.200)

# Step 9 record (step9_gravity_output.txt, printed precision) — Gate 1
# for the documented rungs (FL-253's table, verbatim).
RECORD = {
    0.0005: dict(w_phys=0.8460, E_GR=231.56, Q=247.42, EQ=0.9359, Rrms=3.22),
    0.0010: dict(w_phys=0.8370, E_GR=190.26, Q=202.82, EQ=0.9381, Rrms=3.05),
    0.0020: dict(w_phys=0.8196, E_GR=144.77, Q=154.20, EQ=0.9389, Rrms=2.82),
    0.0030: dict(w_phys=0.8042, E_GR=117.81, Q=125.46, EQ=0.9390, Rrms=2.66),
    0.0050: dict(w_phys=0.7794, E_GR=85.44, Q=90.80, EQ=0.9410, Rrms=2.40),
    0.0075: dict(w_phys=0.7573, E_GR=62.42, Q=65.89, EQ=0.9472, Rrms=2.18),
    0.0100: dict(w_phys=0.7425, E_GR=48.12, Q=50.26, EQ=0.9574, Rrms=2.01),
}
LAPSE_9B = {0.0010: 0.906, 0.0050: 0.690}   # step9b_dynamic_results.md α₀

# FL-267's scored rungs (design §2): the VB-R41 bracket
# (0.0055, 0.006) at 0.0001 spacing, endpoints included.
GSTAR = 0.0056214
FINE_RUNGS = [0.0056, GSTAR, 0.0057]   # FL-294 scored set (design s.2)
# The four NEW interior rungs (design §3: no record row; Gate 1 is
# the two record-free checks).
NEW_RUNGS = [GSTAR]
# Every non-documented rung in the regeneration chain gets the
# record-free Gate 1 checks (FL-260 precedent, carried).
UNDOCUMENTED = [0.0055, 0.0056, GSTAR, 0.0057, 0.0058, 0.0059,
                0.006, 0.0065, 0.007]
CHAIN_GS = [0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.0055, 0.0056,
            GSTAR, 0.0057, 0.0058, 0.0059, 0.006, 0.0065, 0.007,
            0.0075, 0.01]
WINDOW_GS = [0.005, 0.0055, 0.0056, GSTAR, 0.0057, 0.0058, 0.0059,
             0.006]   # s.4(b) continuity window, consecutive pairs
# FL-260's judged endpoint A values (VB-R41) — Gate 1 additional
# requirement (design §3) and smoke identity targets.
# FL-267's JUDGED anchor A values (VB-R68) — Gate 1 additional
# requirement (design s.3/s.4(d)) and smoke identity targets.
JUDGED_ENDPOINT_A = {0.0056: 0.000278, 0.0057: -0.001020}

# FD fallback frozen bars (design §4, from the method's validated class).
FD_RMS_BAR = 1e-10
FD_VALID_TOL = 0.01       # E, Q, E/Q, R_rms rel. diff vs BVP (branch_scan_fd)
FD_VALID_F0 = 0.01
FD_EGRID_TOL = 0.01       # |E(h=0.05) - E(h=0.10)| / E(h=0.05)
FD_STEP = 0.0005          # chain stepping (branch_scan_fd.py)
FD_SEED_W = 0.80
FD_VALID_WS = (0.80, 0.78)


# ---------------------------------------------------------------- read
def deficit_read(r, f, fp, w):
    """The FL-211 §1 chain on one profile (flat formulas, ω = w).
    (FL-253's function, verbatim.)"""
    V = M * M * f**2 - f**4 + 0.5 * f**6
    eps = w * w * f**2 + fp**2 + V
    delta = 2.0 * M * w * f**2 - eps
    E_read = float(4 * np.pi * simpson(eps * r**2, r))
    Q_read = float(8 * np.pi * w * simpson(f**2 * r**2, r))
    D = 4 * np.pi * cumulative_trapezoid(delta * r**2, r, initial=0.0)
    integrand = np.zeros_like(D)
    np.divide(D, M * r**2, out=integrand, where=(r > 1e-12))
    I_D = float(simpson(integrand, r)) + float(D[-1] / r[-1])
    A = I_D / (M * E_read)
    return dict(A=float(A), gamma=float(1.0 / (1.0 + A)), E_read=E_read,
                Q_read=Q_read, D_inf=float(D[-1]))


def read_with_precision(r, f, fp, w):
    """Full read + Gate 2 (dense vs 4x-decimated) + Gate 3 (identity).
    (FL-253's function, verbatim.)"""
    full = deficit_read(r, f, fp, w)
    coarse = deficit_read(r[::4], f[::4], fp[::4], w)
    dA = abs(full['A'] - coarse['A'])
    gate2 = bool(dA <= MOVE_BAND)
    ident = abs(full['D_inf'] - (M * full['Q_read'] - full['E_read']))
    gate3 = bool(ident <= 1.0)
    return full, dict(gate2=gate2, dA=float(dA), gate3=gate3,
                      identity_resid=float(ident),
                      extracted=bool(gate2 and gate3))


# ------------------------------------------------------- flat BVP route
def _solve_with_box(w, guess_sol=None):
    from branch_scan import solve_with_box
    return solve_with_box(w, guess_sol=guess_sol)


def flat_read(w, guess_sol=None):
    """Flat profile at ω via branch_scan box escalation + the read.
    (FL-253's function, verbatim.)"""
    res, _note = _solve_with_box(w, guess_sol)
    R = float(res['R'])
    r = np.linspace(0, R, int(R / 0.002) + 1)
    f, fp = res['sol'].sol(r)
    read, _prec = read_with_precision(r, f, fp, w)
    return read, res


def gate0():
    """Gate 0: the read pipeline on the flat ω = 0.85 profile.
    (FL-253's function, verbatim.)"""
    read, res = flat_read(0.85)
    ok = (abs(read['A'] - A_REF) <= GATE0_TOL and
          abs(read['gamma'] - GAM_REF) <= GATE0_TOL)
    return dict(A=read['A'], gamma=read['gamma'], E=res['E'], Q=res['Q'],
                f0=res['f0'], Rrms=res['Rrms'], passed=bool(ok)), res


def bvp_control_admission(w, guess_sol=None):
    """Matched-ω flat control admission, BVP route (FL-253 §2,
    verbatim): solves at R = 40 and R = 60 must both succeed with
    |ΔE|/E ≤ 0.1% between boxes, and the read must pass Gates 2/3.
    Returns dict or raises."""
    res40 = solve_profile(w, 40.0, n=1200, guess_sol=guess_sol)
    res60 = solve_profile(w, 60.0, n=1800, guess_sol=guess_sol)
    dE = abs(res40['E'] - res60['E']) / res60['E']
    if dE > 1e-3:
        raise RuntimeError(f'control box disagreement |dE|/E={dE:.2e}')
    r = np.linspace(0, 40.0, int(40.0 / 0.002) + 1)
    f, fp = res40['sol'].sol(r)
    read, prec = read_with_precision(r, f, fp, w)
    if not prec['extracted']:
        raise RuntimeError(f'control read not extracted: {prec}')
    return dict(read=read, prec=prec, res=res40, dE_box=float(dE),
                route='BVP')


def bvp_chain_guess(w_target, anchor_sol):
    """Continuation stepping stones for the BVP route: descend from
    ω = 0.85 in 0.01 steps (solve_with_box, first success per step),
    keeping the last good solution as the next guess (FL-253 chain
    semantics). Returns the guess solution nearest the target."""
    sol = anchor_sol
    w = 0.85
    while w - 0.01 > w_target + 1e-9:
        w = round(w - 0.01, 10)
        try:
            res, _note = _solve_with_box(w, guess_sol=sol)
            sol = res['sol']
        except Exception:  # noqa: BLE001 - keep last good guess
            pass
    return sol


# --------------------------------------------------------- FD fallback
# The Step-12 FD Newton method, copied from the record's validated
# implementations (branch_scan/branch_scan_fd.py; local-fl206 build):
# finite-difference Newton, Thomas algorithm, damped steps, residual
# RMS < 1e-10. Grid spacing h is a parameter (0.10 = the record's
# grid, 0.05 = its refinement); box r = 0..60, as in the record.
def _fd_residual(f, w, r, h):
    n = len(r)
    res = np.zeros(n)
    Vp = 1.0 - 2.0 * f**2 + 1.5 * f**4
    coeff = w * w - Vp
    res[0] = 6.0 * (f[1] - f[0]) / h**2 + coeff[0] * f[0]
    res[1:-1] = ((f[2:] - 2 * f[1:-1] + f[:-2]) / h**2
                 + (1.0 / r[1:-1]) * (f[2:] - f[:-2]) / h
                 + coeff[1:-1] * f[1:-1])
    res[-1] = f[-1]
    return res


def _fd_jacobian(f, w, r, h):
    n = len(r)
    dcoef = w * w - 1.0 + 6.0 * f**2 - 7.5 * f**4
    a = np.zeros(n)
    b = np.zeros(n)
    c = np.zeros(n)
    b[0] = -6.0 / h**2 + dcoef[0]
    c[0] = 6.0 / h**2
    a[1:-1] = 1.0 / h**2 - 1.0 / (r[1:-1] * h)
    b[1:-1] = -2.0 / h**2 + dcoef[1:-1]
    c[1:-1] = 1.0 / h**2 + 1.0 / (r[1:-1] * h)
    b[-1] = 1.0
    return a, b, c


def _thomas(a, b, c, d):
    n = len(d)
    cp = np.zeros(n)
    dp = np.zeros(n)
    x = np.zeros(n)
    cp[0] = c[0] / b[0]
    dp[0] = d[0] / b[0]
    for i in range(1, n):
        mm = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / mm if i < n - 1 else 0.0
        dp[i] = (d[i] - a[i] * dp[i - 1]) / mm
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def _fd_solve(w, f_guess, r, h):
    f = f_guess.copy()
    for _ in range(100):
        res = _fd_residual(f, w, r, h)
        rms = float(np.sqrt(np.mean(res**2)))
        if rms < FD_RMS_BAR:
            return f, rms
        a, b, c = _fd_jacobian(f, w, r, h)
        delta = _thomas(a, b, c, -res)
        alpha = 1.0
        improved = False
        for _ in range(25):
            f_new = f + alpha * delta
            if np.sqrt(np.mean(_fd_residual(f_new, w, r, h)**2)) < rms:
                improved = True
                break
            alpha *= 0.5
        if not improved:
            raise RuntimeError(f'FD Newton stalled at w={w}: rms={rms:.3e}')
        f = f_new
    raise RuntimeError(f'FD Newton did not converge at w={w}')


def _fd_diagnostics(f, w, r):
    fp = np.gradient(f, r, edge_order=2)
    s = f**2
    V = s - s**2 + 0.5 * s**3
    E = 4 * np.pi * simpson((w**2 * s + fp**2 + V) * r**2, r)
    Q = 8 * np.pi * w * simpson(s * r**2, r)
    Rrms = np.sqrt(simpson(s * r**4, r) / simpson(s * r**2, r))
    return dict(f0=float(f[0]), E=float(E), Q=float(Q),
                EQ=float(E / Q), Rrms=float(Rrms))


def _fd_grid(h):
    return np.arange(0, 60.0 + h / 2, h)


def fd_chain(targets, h, seed_res):
    """FD continuation from the BVP seed at ω = 0.80 down through
    `targets` (descending ω values), stepping 0.0005 with a final
    partial step onto each target exactly (design §4). Snapshots
    are taken at the validation ωs (0.80, 0.78) and at every
    target. Returns {w_key: dict(f, diag, rms)} keyed by
    round(w, 6)."""
    r = _fd_grid(h)
    xs = np.linspace(0, 20.0, 8000)
    f_seed = np.interp(r, xs, seed_res['sol'].sol(xs)[0],
                       left=float(seed_res['f0']), right=0.0)
    want = sorted(set([FD_SEED_W] + list(FD_VALID_WS) +
                      [float(t) for t in targets]), reverse=True)
    want_set = set(want)
    waypoints = set(want_set)
    w = FD_SEED_W
    while w > min(want) - 1e-12:
        waypoints.add(round(w, 6))
        w = round(w - FD_STEP, 10)
    route = sorted(waypoints, reverse=True)
    snaps = {}
    f_cur = f_seed
    for w in route:
        f_cur, rms = _fd_solve(w, f_cur, r, h)
        if w in want_set:
            snaps[round(w, 6)] = dict(f=f_cur.copy(), rms=float(rms),
                                      diag=_fd_diagnostics(f_cur, w, r))
    return snaps, r


def fd_validate(snaps10, bvp_refs):
    """Chain validation (design §4): FD diagnostics at ω = 0.80 and
    0.78 vs the BVP solver's at the branch_scan_fd validation bars.
    bvp_refs: {w: solve_profile result dict}."""
    out = {}
    ok_all = True
    for w in FD_VALID_WS:
        snap = snaps10.get(round(w, 6))
        ref = bvp_refs[w]
        if snap is None:
            out[f'{w}'] = dict(passed=False, error='no FD snapshot')
            ok_all = False
            continue
        d = snap['diag']
        rel = {k: abs(d[k] - ref[k]) / ref[k] for k in ('E', 'Q', 'EQ', 'Rrms')}
        ok = (all(v <= FD_VALID_TOL for v in rel.values())
              and abs(d['f0'] - ref['f0']) <= FD_VALID_F0)
        out[f'{w}'] = dict(passed=bool(ok), rel=rel,
                           df0=float(abs(d['f0'] - ref['f0'])),
                           fd_diag=d,
                           bvp_diag={k: float(ref[k])
                                     for k in ('f0', 'E', 'Q', 'EQ', 'Rrms')})
        ok_all = ok_all and ok
    return dict(passed=bool(ok_all), per_w=out)


def fd_control_admission(w, snaps05, snaps10):
    """Per-rung FD admission (design §4 bars). Returns dict or
    raises with the failing check named."""
    s05 = snaps05.get(round(w, 6))
    s10 = snaps10.get(round(w, 6))
    if s05 is None or s10 is None:
        raise RuntimeError(f'FD chain did not reach w={w}')
    dE = abs(s05['diag']['E'] - s10['diag']['E']) / s05['diag']['E']
    if dE > FD_EGRID_TOL:
        raise RuntimeError(f'FD grid E disagreement |dE|/E={dE:.3e} '
                           f'> {FD_EGRID_TOL}')
    r05 = _fd_grid(0.05)
    r10 = _fd_grid(0.10)
    read05 = deficit_read(r05, s05['f'], np.gradient(s05['f'], r05,
                                                     edge_order=2), w)
    read10 = deficit_read(r10, s10['f'], np.gradient(s10['f'], r10,
                                                     edge_order=2), w)
    dA = abs(read05['A'] - read10['A'])
    if dA > MOVE_BAND:
        raise RuntimeError(f'FD Gate-2 analogue |dA|={dA:.3e} '
                           f'> {MOVE_BAND}')
    ident = abs(read05['D_inf'] - (M * read05['Q_read'] - read05['E_read']))
    if ident > 1.0:
        raise RuntimeError(f'FD Gate 3 identity resid={ident:.3e} > 1.0')
    return dict(read=read05, route='FD', dE_grid=float(dE),
                dA_grids=float(dA), identity_resid=float(ident),
                rms05=s05['rms'], rms10=s10['rms'])


# --------------------------------------------------------- regeneration
def regenerate():
    """Run the archiving-patched Step 9 sequence (subprocess, cwd=HERE)."""
    log_path = os.path.join(HERE, 'regen_log.txt')
    with open(log_path, 'w') as log:
        proc = subprocess.run(
            [sys.executable, os.path.join(HERE, 'step9_gravity_arch.py')],
            cwd=HERE, stdout=log, stderr=subprocess.STDOUT)
    if proc.returncode != 0:
        raise RuntimeError(f'regeneration failed rc={proc.returncode}; '
                           f'see regen_log.txt')
    return log_path


def load_rung(G):
    path = os.path.join(HERE, 'profiles', f'step9_G{G:.7f}.npz')
    z = np.load(path)
    keys = ['G', 'w_sol', 'w_phys', 'nu_inf', 'M', 'E_GR', 'Q', 'EQ',
            'Rrms', 'r99', 'C', 'f0', 'resid']
    scalars = dict(zip(keys, [float(x) for x in z['scalars']]))
    return z, scalars


def gate1_rung(G):
    """Gate 1 identity for one regenerated DOCUMENTED rung
    (FL-253 §3 tolerances, verbatim)."""
    z, s = load_rung(G)
    rec = RECORD[G]
    checks = {}
    checks['w_phys'] = abs(s['w_phys'] - rec['w_phys']) <= 5e-4
    checks['E_GR'] = abs(s['E_GR'] - rec['E_GR']) / rec['E_GR'] <= 1e-3
    checks['Q'] = abs(s['Q'] - rec['Q']) / rec['Q'] <= 1e-3
    checks['EQ'] = abs(s['EQ'] - rec['EQ']) <= 0.002
    checks['Rrms'] = abs(s['Rrms'] - rec['Rrms']) <= 0.01
    checks['f0'] = abs(s['f0'] - 1.0633) <= 5e-4
    checks['resid'] = s['resid'] <= 1e-5
    lapse = None
    if G in LAPSE_9B:
        lapse = float(np.exp(z['nu_phys'][0]))
        checks['lapse_9b'] = abs(lapse - LAPSE_9B[G]) <= 0.005
    return dict(G=G, scalars=s, checks=checks, lapse=lapse,
                passed=bool(all(checks.values())))


def gate1_fine(G):
    """Gate 1 for an undocumented fine rung (design §3): the two
    record-free checks — solver residual and the f(0) boundary
    condition."""
    _z, s = load_rung(G)
    checks = {}
    checks['resid'] = s['resid'] <= 1e-5
    checks['f0'] = abs(s['f0'] - 1.0633) <= 5e-4
    return dict(G=G, scalars=s, checks=checks,
                passed=bool(all(checks.values())))


# ------------------------------------------------------------- scoring
def score(A):
    """FL-253 §4 per-rung labels, verbatim."""
    labels = []
    if abs(A) <= AT_EINSTEIN:
        labels.append('AT EINSTEIN')
    g = 1.0 / (1.0 + A)
    if WINDOW[0] <= g <= WINDOW[1]:
        labels.append('IN WINDOW' + (' (both legs)' if g <= SUBBAND[1]
                                     else ''))
    if A <= A_REF - MOVE_BAND:
        labels.append('CLOSER')
    elif A >= A_REF + MOVE_BAND:
        labels.append('FARTHER')
    else:
        labels.append('NO MOVEMENT')
    return labels


def headline(rows):
    """FL-253 §4 headline grammar via FL-260; strongest rung =
    G = 0.006, the largest G in the scored set (design §5;
    rows in ascending G order)."""
    priced = [r for r in rows if r.get('status') == 'PRICED']
    if not priced:
        return 'NO PRICED RUNGS'
    strongest = priced[-1]
    closer = any('CLOSER' in r['labels'] or 'AT EINSTEIN' in r['labels']
                 for r in priced)
    farther = any('FARTHER' in r['labels'] for r in priced)
    s_labels = strongest['labels']
    if all('NO MOVEMENT' in r['labels'] for r in priced):
        head = 'NO MOVEMENT'
    elif (('CLOSER' in s_labels or 'AT EINSTEIN' in s_labels)
          and not farther):
        head = 'GRAVITY MOVES THE SHAPE TOWARD EINSTEIN'
    elif 'FARTHER' in s_labels and not closer:
        head = 'GRAVITY MOVES THE SHAPE AWAY'
    else:
        head = 'MIXED'
    if head in ('GRAVITY MOVES THE SHAPE TOWARD EINSTEIN',
                'GRAVITY MOVES THE SHAPE AWAY'):
        shapes = [r['delta_shape'] for r in priced
                  if r.get('delta_shape') is not None]
        if shapes and all(abs(d) <= MOVE_BAND for d in shapes):
            head = 'THE MOVEMENT IS THE FREQUENCY SLIDE'
    at_e = [r['G'] for r in priced if 'AT EINSTEIN' in r['labels']]
    if at_e:
        head += f' — AT EINSTEIN rung(s): {at_e}'
    return head


# ---------------------------------------------------------------- smoke
def _dump_smoke(out):
    tmp = os.path.join(HERE, 'fl294_smoke.json.tmp')
    with open(tmp, 'w') as fh:
        json.dump(out, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(HERE, 'fl294_smoke.json'))


def run_smoke():
    out = {'mode': 'smoke'}
    regenerate()
    print('regeneration done', flush=True)
    out['gate1'] = {}
    for G in RECORD:
        g1 = gate1_rung(G)
        out['gate1'][f'{G:.7f}'] = g1
        print(f"Gate 1 G={G:.7f} (documented): "
              f"{'PASS' if g1['passed'] else 'FAIL'} {g1['checks']}",
              flush=True)
        _dump_smoke(out)  # per-rung checkpoint (atomic temp+rename)
    for G in UNDOCUMENTED:
        g1 = gate1_fine(G)
        out['gate1'][f'{G:.7f}'] = g1
        print(f"Gate 1 G={G:.7f} (fine, record-free checks): "
              f"{'PASS' if g1['passed'] else 'FAIL'} {g1['checks']} "
              f"w_phys={g1['scalars']['w_phys']:.6f}", flush=True)
        _dump_smoke(out)  # per-rung checkpoint (atomic temp+rename)

    g0, res85 = gate0()
    out['gate0'] = g0
    print(f"Gate 0: A={g0['A']:.6f} (ref {A_REF}) "
          f"gamma={g0['gamma']:.6f} (ref {GAM_REF}) "
          f"-> {'PASS' if g0['passed'] else 'FAIL'}", flush=True)
    _dump_smoke(out)

    # endpoint identity vs FL-260's judged A values (design §8)
    out['endpoint_identity'] = {}
    for G, A_judged in JUDGED_ENDPOINT_A.items():
        z, s = load_rung(G)
        read, prec = read_with_precision(z['r'], z['f'], z['fp'],
                                         s['w_phys'])
        dA = abs(read['A'] - A_judged)
        ok = bool(dA <= MOVE_BAND)
        out['endpoint_identity'][f'{G:.7f}'] = dict(
            A=read['A'], gamma=read['gamma'], A_judged=A_judged,
            dA=float(dA), passed=ok, prec=prec, w_phys=s['w_phys'])
        print(f"Endpoint identity G={G:.7f}: A={read['A']:+.6f} vs "
              f"judged {A_judged:+.6f}, |dA|={dA:.2e} "
              f"-> {'PASS' if ok else 'FAIL'}", flush=True)
    _dump_smoke(out)

    # control admission at the headline rung G* (smoke scope:
    # machinery only; the G* A read is NOT priced in smoke)
    _z, s57 = load_rung(GSTAR)
    w57 = s57['w_phys']
    out['control_smoke'] = {'G': GSTAR, 'omega_phys': w57}
    guess = bvp_chain_guess(w57, res85['sol'])
    try:
        adm = bvp_control_admission(w57, guess_sol=guess)
        out['control_smoke']['bvp'] = dict(
            admitted=True, A=adm['read']['A'], gamma=adm['read']['gamma'],
            dE_box=adm['dE_box'])
        print(f"Control smoke (BVP) w={w57:.6f}: ADMITTED, "
              f"A={adm['read']['A']:.6f} (descriptive)", flush=True)
    except Exception as e:  # noqa: BLE001
        out['control_smoke']['bvp'] = dict(
            admitted=False, error=f'{type(e).__name__}: {e}')
        print(f"Control smoke (BVP) w={w57:.6f}: NOT ADMITTED ({e})",
              flush=True)
    _dump_smoke(out)

    # FD route: seed + chains + validation + admission at w65
    seed80 = solve_profile(FD_SEED_W, 20.0)
    bvp_refs = {FD_SEED_W: seed80}
    try:
        bvp_refs[0.78] = solve_profile(0.78, 20.0)
    except Exception:  # noqa: BLE001 - chained guess fallback
        bvp_refs[0.78] = solve_profile(0.78, 20.0, guess_sol=seed80['sol'])
    targets = [w57]
    snaps10, _r10 = fd_chain(targets, 0.10, seed80)
    snaps05, _r05 = fd_chain(targets, 0.05, seed80)
    val = fd_validate(snaps10, bvp_refs)
    out['control_smoke']['fd_validation'] = val
    print(f"FD validation: {'PASS' if val['passed'] else 'FAIL'}",
          flush=True)
    if val['passed']:
        try:
            adm = fd_control_admission(w57, snaps05, snaps10)
            out['control_smoke']['fd'] = dict(
                admitted=True, A=adm['read']['A'],
                gamma=adm['read']['gamma'], dE_grid=adm['dE_grid'],
                dA_grids=adm['dA_grids'],
                identity_resid=adm['identity_resid'])
            print(f"Control smoke (FD) w={w57:.6f}: ADMITTED, "
                  f"A={adm['read']['A']:.6f} (descriptive)", flush=True)
        except Exception as e:  # noqa: BLE001
            out['control_smoke']['fd'] = dict(
                admitted=False, error=f'{type(e).__name__}: {e}')
            print(f"Control smoke (FD) w={w57:.6f}: NOT ADMITTED ({e})",
                  flush=True)
    else:
        out['control_smoke']['fd'] = dict(
            admitted=False, error='FD chain validation failed')
    _dump_smoke(out)

    out['smoke_pass'] = bool(
        g0['passed']
        and all(g['passed'] for g in out['gate1'].values())
        and all(e['passed'] for e in out['endpoint_identity'].values())
        and out['control_smoke']['fd_validation']['passed']
        and out['control_smoke']['fd'].get('admitted', False))
    _dump_smoke(out)
    print(f"SMOKE {'PASS' if out['smoke_pass'] else 'FAIL'}", flush=True)
    return out


# ----------------------------------------------------------------- full
def regenerate_into(subdir):
    """Second-generation regeneration in HERE/subdir (the arch
    script writes profiles/ under its cwd)."""
    d = os.path.join(HERE, subdir)
    os.makedirs(d, exist_ok=True)
    log_path = os.path.join(d, 'regen_log.txt')
    with open(log_path, 'w') as log:
        proc = subprocess.run(
            [sys.executable, os.path.join(HERE, 'step9_gravity_arch.py')],
            cwd=d, stdout=log, stderr=subprocess.STDOUT)
    if proc.returncode != 0:
        raise RuntimeError(f'gen2 regeneration failed rc={proc.returncode}')
    return d


def load_rung_from(profdir, G):
    path = os.path.join(profdir, f'step9_G{G:.7f}.npz')
    z = np.load(path)
    keys = ['G', 'w_sol', 'w_phys', 'nu_inf', 'M', 'E_GR', 'Q', 'EQ',
            'Rrms', 'r99', 'C', 'f0', 'resid']
    scalars = dict(zip(keys, [float(x) for x in z['scalars']]))
    return z, scalars


def run_full():
    out = {'mode': 'full', 'rows': []}
    regenerate()
    g1 = {}
    for G in RECORD:
        g1[G] = gate1_rung(G)
    for G in UNDOCUMENTED:
        g1[G] = gate1_fine(G)
    out['gate1'] = {f'{G:.7f}': g for G, g in g1.items()}
    g0, res85 = gate0()
    out['gate0'] = g0
    if not g0['passed']:
        out['verdict'] = 'VOID (BUILD) \u2014 Gate 0'
        _dump_full(out)
        return out
    if not g1[0.0010]['passed'] and not g1[0.0050]['passed']:
        out['verdict'] = ('VOID (BUILD) \u2014 Gate 1 at both '
                          'anchor rungs')
        _dump_full(out)
        return out
    omegas = {G: load_rung(G)[1]['w_phys'] for G in FINE_RUNGS}
    out['omegas'] = {f'{G:.7f}': w for G, w in omegas.items()}

    # s.5 controls at every scored rung (FL-267 s.4 ladder:
    # BVP first, FD fallback).
    controls = {}
    prev_guess = res85['sol']
    need_fd = []
    for G in sorted(FINE_RUNGS, key=lambda g: -omegas[g]):
        w = omegas[G]
        guess = bvp_chain_guess(w, prev_guess)
        try:
            adm = bvp_control_admission(w, guess_sol=guess)
            controls[G] = adm
            prev_guess = adm['res']['sol']
        except Exception as e:  # noqa: BLE001
            controls[G] = dict(error=f'{type(e).__name__}: {e}')
            need_fd.append(G)
    if need_fd:
        seed80 = solve_profile(FD_SEED_W, 20.0)
        bvp_refs = {FD_SEED_W: seed80}
        try:
            bvp_refs[0.78] = solve_profile(0.78, 20.0)
        except Exception:  # noqa: BLE001
            bvp_refs[0.78] = solve_profile(0.78, 20.0,
                                           guess_sol=seed80['sol'])
        targets = sorted((omegas[G] for G in need_fd), reverse=True)
        snaps10, _ = fd_chain(targets, 0.10, seed80)
        snaps05, _ = fd_chain(targets, 0.05, seed80)
        val = fd_validate(snaps10, bvp_refs)
        out['fd_validation'] = val
        if val['passed']:
            for G in need_fd:
                try:
                    controls[G] = fd_control_admission(omegas[G],
                                                       snaps05, snaps10)
                except Exception as e:  # noqa: BLE001
                    controls[G] = dict(
                        error=f'FD: {type(e).__name__}: {e}')
    out['controls'] = {f'{G:.7f}': (dict(omega=omegas[G],
                                         route=c['route'],
                                         A=c['read']['A'],
                                         gamma=c['read']['gamma'])
                                    if 'read' in c else c)
                       for G, c in controls.items()}

    for G in FINE_RUNGS:
        row = dict(G=G, omega_phys=omegas[G],
                   gate1=bool(g1[G]['passed']))
        if not g1[G]['passed']:
            row['status'] = 'GATE FAIL'
            out['rows'].append(row)
            _checkpoint(out)
            continue
        z, _s = load_rung(G)
        read, prec = read_with_precision(z['r'], z['f'], z['fp'],
                                         omegas[G])
        row.update(read)
        row['prec'] = prec
        if not prec['extracted']:
            row['status'] = 'NOT EXTRACTED'
            out['rows'].append(row)
            _checkpoint(out)
            continue
        if G in JUDGED_ENDPOINT_A:
            dA_ep = abs(read['A'] - JUDGED_ENDPOINT_A[G])
            row['endpoint_identity'] = dict(
                A_judged=JUDGED_ENDPOINT_A[G], dA=float(dA_ep),
                passed=bool(dA_ep <= MOVE_BAND))
            if dA_ep > MOVE_BAND:
                row['status'] = 'GATE FAIL'
                out['rows'].append(row)
                _checkpoint(out)
                continue
        row['status'] = 'PRICED'
        row['labels'] = score(read['A'])
        c = controls.get(G)
        if c is not None and 'read' in c:
            row['A_flat_matched'] = c['read']['A']
            row['delta_shape'] = read['A'] - c['read']['A']
            row['control_route'] = c['route']
        else:
            row['delta_shape'] = None
        out['rows'].append(row)
        _checkpoint(out)

    # ---- s.4 branch-identity certification ----
    cert = {'a_seed_discipline': True,
            'a_note': 'every scored profile from the s.2 '
                      'continuation-chained generation'}
    # (b) profile continuity over consecutive window pairs
    cont = {}
    cont_ok = True
    profdir = os.path.join(HERE, 'profiles')
    for Ga, Gb in zip(WINDOW_GS, WINDOW_GS[1:]):
        za, _ = load_rung_from(profdir, Ga)
        zb, _ = load_rung_from(profdir, Gb)
        D = float(np.linalg.norm(zb['f'] - za['f'])
                  / np.linalg.norm(za['f']))
        ok = bool(D <= 0.05)
        cont[f'{Ga:.7f}->{Gb:.7f}'] = dict(D_step=D, passed=ok)
        cont_ok = cont_ok and ok
    cert['b_continuity'] = dict(passed=bool(cont_ok), pairs=cont,
                                bar=0.05)
    # (c) independent second generation at the headline rung
    star_row = next((r for r in out['rows'] if r['G'] == GSTAR), None)
    try:
        gen2dir = regenerate_into('gen2')
        z2, s2 = load_rung_from(os.path.join(gen2dir, 'profiles'),
                                GSTAR)
        read2, _p2 = read_with_precision(z2['r'], z2['f'],
                                         z2['fp'], s2['w_phys'])
        z1, _s1 = load_rung_from(profdir, GSTAR)
        D_star = float(np.linalg.norm(z2['f'] - z1['f'])
                       / np.linalg.norm(z1['f']))
        dA_star = (abs(read2['A'] - star_row['A'])
                   if star_row is not None
                   and star_row.get('status') == 'PRICED' else None)
        cert['c_reproduction'] = dict(
            A_gen2=read2['A'], dA=dA_star,
            passed_dA=bool(dA_star is not None
                           and dA_star <= MOVE_BAND),
            D_profile=float(D_star),
            passed_D=bool(D_star <= 0.02), bar_D=0.02,
            bar_dA=MOVE_BAND)
    except Exception as e:  # noqa: BLE001
        cert['c_reproduction'] = dict(
            error=f'{type(e).__name__}: {e}', passed_dA=False,
            passed_D=False)
    # (d) anchor identity (from the rows' Gate-1 additional)
    anchors = {f'{G:.7f}': r.get('endpoint_identity')
               for G, r in ((r['G'], r) for r in out['rows'])
               if G in JUDGED_ENDPOINT_A}
    cert['d_anchor_identity'] = dict(
        passed=bool(anchors) and all(
            a and a['passed'] for a in anchors.values()),
        anchors=anchors)
    cert['passed'] = bool(
        cert['a_seed_discipline'] and cert['b_continuity']['passed']
        and cert['c_reproduction'].get('passed_dA')
        and cert['c_reproduction'].get('passed_D')
        and cert['d_anchor_identity']['passed'])
    out['certification'] = cert

    # ---- s.5 grammar (headline = the G* rung) ----
    priced = {r['G']: r for r in out['rows']
              if r.get('status') == 'PRICED'}
    if not cert['passed']:
        failed = [k for k in ('b_continuity', 'c_reproduction',
                              'd_anchor_identity')
                  if not (cert[k].get('passed')
                          or (cert[k].get('passed_dA')
                              and cert[k].get('passed_D')))]
        out['verdict'] = (f'BRANCH NOT CERTIFIED AT '
                          f'{failed if failed else "s.4"}')
    elif GSTAR not in priced:
        out['verdict'] = 'NOT EXTRACTED \u2014 headline rung'
    else:
        A_star = priced[GSTAR]['A']
        ds = priced[GSTAR].get('delta_shape')
        a_lo = priced.get(0.0056, {}).get('A')
        a_hi = priced.get(0.0057, {}).get('A')
        bracket = (a_lo is not None and a_hi is not None
                   and a_lo * a_hi < 0)
        out['anchors_bracket'] = bool(bracket)
        if not bracket:
            out['verdict'] = 'NO CROSSING AT THE ANCHORS'
        elif abs(A_star) <= AT_EINSTEIN:
            if ds is not None and abs(ds) > MOVE_BAND:
                out['verdict'] = 'AT EINSTEIN'
            else:
                out['verdict'] = ('CROSSES BETWEEN THE ANCHORS '
                                  '\u2014 AT-EINSTEIN word withheld '
                                  '(frequency-slide cap)')
        else:
            out['verdict'] = 'CROSSES BETWEEN THE ANCHORS'
        # descriptive: tightest bracket + interpolated zero
        trip = [(0.0056, a_lo), (GSTAR, A_star), (0.0057, a_hi)]
        for (Ga, Aa), (Gb, Ab) in zip(trip, trip[1:]):
            if Aa is not None and Ab is not None and Aa * Ab < 0:
                out['crossing'] = dict(
                    bracket=[Ga, Gb],
                    G_star=float(Ga + (Gb - Ga) * Aa / (Aa - Ab)))
                break
    _dump_full(out)
    return out


def _checkpoint(out):
    """Per-rung checkpoint: atomic temp + rename of the numbers
    file plus a checkpoint.json naming completed rungs."""
    tmp = os.path.join(HERE, 'fl294_numbers.json.tmp')
    with open(tmp, 'w') as fh:
        json.dump(out, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(HERE, 'fl294_numbers.json'))
    ck = dict(completed_rungs=[r.get('G') for r in out.get('rows', [])],
              verdict_so_far=out.get('verdict'))
    tmp = os.path.join(HERE, 'checkpoint.json.tmp')
    with open(tmp, 'w') as fh:
        json.dump(ck, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(HERE, 'checkpoint.json'))


def _dump_full(out):
    tmp = os.path.join(HERE, 'fl294_numbers.json.tmp')
    with open(tmp, 'w') as fh:
        json.dump(out, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(HERE, 'fl294_numbers.json'))
    for row in out.get('rows', []):
        print(row, flush=True)
    print(f"VERDICT: {out.get('verdict')}", flush=True)


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'smoke'
    if mode == 'smoke':
        run_smoke()
    elif mode == 'full':
        run_full()
    else:
        raise SystemExit(f'unknown mode {mode!r} (smoke|full)')
