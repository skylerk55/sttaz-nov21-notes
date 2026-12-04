#!/usr/bin/env python3
"""
FL-316 — ANALOGUE-GRAVITY EXCITATION-METRIC READOUT (PHYSICS).

Design: ~/workspace/research/sttaz-v2/DESIGN-fl316-analogue-metric-
readout-2026-11-11.md (FROZEN + QC PASS Nov 11, 2026; FL-312
cross-physics lane). Build record: fl316-build/GATE.md (frozen
bars + A1-class construction facts C-NORM-1, C-SYMBOL-1, C-FIT-1,
C-GRID-1, C-IMPORT-1, C-CTRL-1, C-STATION-1 — all recorded before
any read; bars identical to the design).

Modes (design s.7): gate | linearise | controls | read | judge.
Fail-closed sequencing: linearise requires gate PASS; controls
require gate PASS; read requires gate + linearise + controls
PASS; judge requires the read checkpoint. Checkpoint JSON per
stage under ckpt/ (atomic tmp+rename).

The linearisation algebra is printed at the head of EVERY mode,
before any read (print-before-read discipline).
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import simpson, cumulative_trapezoid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CKPT = os.path.join(HERE, 'ckpt')
PROF_DIR = os.path.join(ROOT, 'fl294-build', 'profiles')
FL294_NUMBERS = os.path.join(ROOT, 'fl294-build', 'fl294_numbers.json')
FL295_STATIONS = os.path.join(ROOT, 'fl295-build', 'array_stations.json')

GSTAR = 0.0056214
GAMMA_REF = 0.99999931          # FL-294's certified value (VB-R73)
A_REF_PRINTED = 6.95e-7         # FL-294 RESULTS headline A(G*)
BAR_DA_A0 = 0.002               # FL-294 s.4(c)/(d) tolerance, consumed
BAR_DGAM_A0 = 0.002
IMPORTED_REGEN_FLOOR = 4.6e-6   # FL-294 Gate-2 |dA| (C-IMPORT-1)
MAIN_WINDOW = (15.0, 25.0)      # design s.3 frozen fit window
PARTNER_WINDOWS = ((14.0, 24.0), (16.0, 26.0))
SYMBOL_TOL = 0.05               # C-SYMBOL-1 machinery tolerance
CTRL_TOL = 1e-9                 # C-CTRL-1 C-a float floor

ALGEBRA = r"""
====================================================================
FL-316 — LINEARISATION ALGEBRA (printed before any read, design s.3)
====================================================================
Model (frozen): complex scalar phi, s = |phi|^2,
V(s) = s - s^2 + (1/2) s^3   (m = lambda = 1, gamma(field) = 0.5).
Background (FL-294's archived certified rung, physical frame):
    ds^2 = -e^{2 nu(r)} dt^2 + e^{2 lam(r)} dr^2 + r^2 dOmega^2,
    e^{-2 lam(r)} = 1 - 2 m(r)/r,   phi_bg = f(r) e^{i w t},
with (f, m, nu) the archived arrays (nu = nu_phys), w = w_phys.
Field equation (the model's, as implemented by the production
solver; its static reduction is step9's f-equation):
    Box phi - V'(s) phi = 0,
    Box phi = (1/sqrt(-g)) d_mu( sqrt(-g) g^{mu nu} d_nu phi ),
    sqrt(-g) = e^{nu+lam} r^2 sin(theta).
Static-reduction identity: for phi = f e^{i w t},
    Box phi = e^{i w t}[ w^2 e^{-2 nu} f + f''
                         + (2/r + nu' - lam') f' ],
and Box phi - V' phi = 0 times e^{2 lam} is step9's f-equation.
Linearise phi = phi_bg + dphi:
  * d(Box phi) = Box_bg dphi + (dBox) phi_bg; the (dBox) phi_bg
    term carries the metric perturbations only against derivatives
    of phi_bg -- LOWER ORDER in the symbol counting. (In the
    production solver's static system the metric is slaved by the
    m', nu' constraints; the only propagating perturbation is dphi.)
  * d(V'(s) phi) = V'(s) dphi + V''(s)(phi_bg* dphi
    + phi_bg dphi*) phi_bg -- algebraic in dphi: LOWER ORDER,
    printed separately; it does NOT enter the metric.
  * PRINCIPAL SYMBOL (second-derivative coefficient matrix):
        sigma(x,k) = g^{mu nu}_bg k_mu k_nu * I
          = [ -e^{-2 nu(r)} k_t^2 + (1 - 2 m(r)/r) k_r^2
              + r^{-2} k_Omega^2 ] * I
    I = identity on the complex perturbation (= I_2 on
    (Re dphi, Im dphi)): ONE Lorentzian cone, both sectors, no
    birefringence -- a single effective metric, unless the numeric
    extraction contradicts this (then NO SINGLE METRIC, s.5).
Covariant excitation metric (Unruh/Gordon form):
    A_exc(r) = e^{2 nu(r)} (before normalisation),
    B_exc(r) = (1 - 2 m(r)/r)^{-1}.
NORMALISATION (frozen, design s.3): rescale t so the asymptotic
(r -> infinity) metric is Minkowski:
    A_exc(r) = exp(2 (nu(r) - nu_inf)),  nu_inf := lim_{r->inf} nu(r);
    nu_clock(r) := sqrt(A_exc(r)) = exp(nu(r) - nu_inf);
    D(r) := 1 - nu_clock(r).
    (C-NORM-1: the archive's nu_phys is normalised at the working
    radius RMAX = 40, NOT at infinity; nu_inf is estimated from
    the archived tail by least squares, variants priced into
    floor_gamma. B_exc carries no normalisation freedom.)
Read (i): over the frozen window r in [15, 25], least squares
    A_exc ~= 1 - 2 M_exc / r,   B_exc ~= 1 + 2 gamma_exc M_exc / r,
    gamma_exc := (fitted B coefficient) / (2 M_exc)   (C-FIT-1).
Lower-order terms (printed in the linearise stage; NOT in the
metric): with dphi = (u + i v) e^{i w t}, the algebraic mass
matrix on (u, v) is diag(V'(s) + 2 s V''(s), V'(s)) with
s = f^2, plus the friction coefficient (2/r + nu' - lam') and
the w-gyroscopic first-time-derivative couplings.
====================================================================
"""


# ------------------------------------------------------------ ckpt io
def ckpt_dump(name, obj):
    os.makedirs(CKPT, exist_ok=True)
    tmp = os.path.join(CKPT, name + '.tmp')
    with open(tmp, 'w') as fh:
        json.dump(obj, fh, indent=2, default=float)
    os.replace(tmp, os.path.join(CKPT, name))


def ckpt_load(name):
    path = os.path.join(CKPT, name)
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        return json.load(fh)


def require(name, stage):
    rec = ckpt_load(name)
    if rec is None or not rec.get('passed'):
        raise SystemExit(
            f'FAIL-CLOSED: stage {stage!r} requires checkpoint '
            f'{name} with passed=true; found: {rec!r}')


# ------------------------------------------------- FL-294's own read
def deficit_read(r, f, fp, w):
    """VERBATIM copy from fl294-build/fl294_driver.py (sha256
    c8a08ecac677c2d9005fa9adda28bb36b62874c129aef02365398d194bd2ce7c),
    the FL-211 s.1 chain (FL-253's function); its module constant
    M = 1.0 inlined. No coefficient changed."""
    M = 1.0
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


def load_profile(G):
    path = os.path.join(PROF_DIR, f'step9_G{G:.7f}.npz')
    d = np.load(path)
    return dict(r=d['r'], f=d['f'], fp=d['fp'], m=d['m'],
                nu=d['nu_phys'], scalars=d['scalars'])


# ------------------------------------------------------- extraction
def lam_of(r, m):
    """lam(r) from e^{-2 lam} = 1 - 2 m/r (lam(0) = 0 by limit)."""
    with np.errstate(divide='ignore', invalid='ignore'):
        arg = 1.0 - 2.0 * m / np.maximum(r, 1e-12)
    lam = -0.5 * np.log(np.where(r > 1e-12, arg, 1.0))
    lam = np.where(r > 1e-12, lam, 0.0)
    return lam


def nu_inf_estimate(r, nu, window=(30.0, 40.0), order=2):
    """C-NORM-1: LSQ fit nu ~ nu_inf + c1/r (+ c2/r^2) on the tail."""
    mask = (r >= window[0]) & (r <= window[1])
    x = 1.0 / r[mask]
    cols = [np.ones_like(x), x]
    if order >= 2:
        cols.append(x**2)
    Dm = np.vstack(cols).T
    coef, *_ = np.linalg.lstsq(Dm, nu[mask], rcond=None)
    return float(coef[0])


NUINF_MAIN = dict(window=(30.0, 40.0), order=2)
NUINF_VARIANTS = [dict(window=(28.0, 40.0), order=2),
                  dict(window=(32.0, 40.0), order=2),
                  dict(window=(35.0, 40.0), order=2),
                  dict(window=(30.0, 40.0), order=1)]


def exc_arrays(r, m, nu, nu_inf):
    A = np.exp(2.0 * (nu - nu_inf))
    with np.errstate(divide='ignore', invalid='ignore'):
        B = 1.0 / (1.0 - 2.0 * m / np.maximum(r, 1e-12))
    B = np.where(r > 1e-12, B, 1.0)
    return A, B


def fit_gamma(r, A, B, window, step=1):
    """C-FIT-1: LSQ through the frozen forms in x = 1/r."""
    mask = (r >= window[0]) & (r <= window[1])
    rr, AA, BB = r[mask][::step], A[mask][::step], B[mask][::step]
    x = 1.0 / rr
    sxx = float(np.sum(x * x))
    M_exc = -float(np.sum(x * (AA - 1.0))) / (2.0 * sxx)
    c_B = float(np.sum(x * (BB - 1.0))) / sxx
    gamma = c_B / (2.0 * M_exc) if M_exc != 0.0 else float('nan')
    resA = (AA - 1.0) + 2.0 * M_exc * x
    resB = (BB - 1.0) - c_B * x
    return dict(M_exc=M_exc, c_B=c_B, gamma=float(gamma),
                rms_A=float(np.sqrt(np.mean(resA**2))),
                rms_B=float(np.sqrt(np.mean(resB**2))),
                n=int(len(rr)))


# ------------------------------------------------------------- gate
def mode_gate():
    prof = load_profile(GSTAR)
    r, f, fp = prof['r'], prof['f'], prof['fp']
    sc = prof['scalars']
    G_file, w_sol, w_phys = float(sc[0]), float(sc[1]), float(sc[2])
    read = deficit_read(r, f, fp, w_phys)
    # FL-294's printed values for the same rung (numbers record)
    printed = {}
    try:
        nums = json.load(open(FL294_NUMBERS))
        printed['omega_record'] = float(nums['omegas']['0.0056214'])
        printed['A_gen2'] = float(
            nums['certification']['c_reproduction']['A_gen2'])
    except Exception as e:  # record printed; gate uses printed A
        printed['error'] = f'{type(e).__name__}: {e}'
    dA = abs(read['A'] - A_REF_PRINTED)
    dgam = abs(read['gamma'] - GAMMA_REF)
    checks = dict(
        G_identity=bool(abs(G_file - GSTAR) < 1e-12),
        omega_identity=bool(abs(w_phys - printed.get('omega_record',
                                                     w_phys)) < 1e-9),
        dA=float(dA), dA_pass=bool(dA <= BAR_DA_A0),
        dgamma=float(dgam), dgamma_pass=bool(dgam <= BAR_DGAM_A0))
    passed = all([checks['G_identity'], checks['omega_identity'],
                  checks['dA_pass'], checks['dgamma_pass']])
    out = dict(stage='gate', passed=bool(passed),
               A_read=read['A'], gamma_read=read['gamma'],
               A_ref_printed=A_REF_PRINTED, gamma_ref=GAMMA_REF,
               w_phys=w_phys, w_sol=w_sol, checks=checks,
               printed_record=printed, read_full=read)
    ckpt_dump('gate.json', out)
    print(f"Gate A0: A_read = {read['A']:+.10e} vs printed "
          f"{A_REF_PRINTED:+.3e} -> |dA| = {dA:.3e} (bar {BAR_DA_A0})")
    print(f"Gate A0: gamma_read = {read['gamma']:.10f} vs "
          f"{GAMMA_REF} -> |dgam| = {dgam:.3e} (bar {BAR_DGAM_A0})")
    msg = 'PASS' if passed else 'FAIL -> NOT EXTRACTED (background)'
    print(f"Gate A0: {msg}")
    return out


# -------------------------------------------------------- linearise
def _F_nonlinear(phi, tt, rr, nu_r, lam_r):
    """The model's field equation F[phi] = Box phi - V'(|phi|^2) phi
    on a (t, r) patch, background metric functions (nu_r, lam_r) on
    the patch r-grid (physical frame). Box in the form:
      Box phi = -e^{-2 nu} d_t^2 phi
                + (1/(e^{nu+lam} r^2)) d_r( e^{nu-lam} r^2 d_r phi )
    (radial sector; angular part carries no r/t symbol)."""
    ht = tt[1] - tt[0]
    d2t = np.empty_like(phi)
    d2t[1:-1] = (phi[2:] - 2.0 * phi[1:-1] + phi[:-2]) / ht**2
    d2t[0] = d2t[1]
    d2t[-1] = d2t[-2]
    g1 = np.exp(nu_r - lam_r) * rr**2            # (Nr,)
    g0 = np.exp(nu_r + lam_r) * rr**2            # (Nr,)
    dr_phi = np.gradient(phi, rr, axis=1, edge_order=2)
    dr_flux = np.gradient(g1[None, :] * dr_phi, rr, axis=1,
                          edge_order=2)
    box = -np.exp(-2.0 * nu_r)[None, :] * d2t + dr_flux / g0[None, :]
    s = np.abs(phi)**2
    Vp = 1.0 - 2.0 * s + 1.5 * s**2
    return box - Vp * phi


def _symbol_extract(prof, rc, omega, eps=1e-5, half=0.06, n=25):
    """C-SYMBOL-1: FD-linearise F about phi_bg on a local patch at
    r = rc; extract a_tt and a_rr for both sectors (u: phase 1,
    v: phase i) with quadratic test perturbations that vanish,
    with their first derivatives, at the patch centre."""
    r, f, m, nu = prof['r'], prof['f'], prof['m'], prof['nu']
    lam = lam_of(r, m)
    rr = np.linspace(rc - half, rc + half, n)
    tt = np.linspace(-half, half, n)
    f_r = np.interp(rr, r, f)
    nu_r = np.interp(rr, r, nu)
    lam_r = np.interp(rr, r, lam)
    carrier = np.exp(1j * omega * tt)[:, None]
    phi_bg = f_r[None, :] * carrier
    ci = n // 2
    out = {}
    for sector, phase in (('u', 1.0 + 0.0j), ('v', 0.0 + 1.0j)):
        # radial quadratic: dphi = ((r-rc)^2 / 2) e^{i w t} * phase
        dq_r = (0.5 * (rr - rc)**2)[None, :] * carrier * phase
        # time quadratic: dphi = (t^2 / 2) h(r) e^{i w t} * phase,
        # h flat to second order at rc: h = exp(-((r-rc)/0.5)^4)
        h = np.exp(-((rr - rc) / 0.5)**4)
        dq_t = (0.5 * tt**2)[:, None] * h[None, :] * carrier * phase
        for kind, dq in (('rr', dq_r), ('tt', dq_t)):
            Fp = _F_nonlinear(phi_bg + eps * dq, tt, rr, nu_r, lam_r)
            Fm = _F_nonlinear(phi_bg - eps * dq, tt, rr, nu_r, lam_r)
            L = (Fp - Fm) / (2.0 * eps)
            # at the centre the test function's 2nd derivative = phase
            out[(sector, kind)] = complex(L[ci, ci] / phase)
    a_tt_an = -float(np.exp(-2.0 * np.interp(rc, r, nu)))
    a_rr_an = 1.0 - 2.0 * float(np.interp(rc, r, m)) / rc
    rows = {}
    for sector in ('u', 'v'):
        for kind, an in (('tt', a_tt_an), ('rr', a_rr_an)):
            num = out[(sector, kind)]
            rows[f'{sector}_{kind}'] = dict(
                numeric_real=float(num.real), numeric_imag=float(num.imag),
                analytic=float(an),
                rel_dev=float(abs(num.real - an) / abs(an)))
    return rows, a_tt_an, a_rr_an


def mode_linearise():
    require('gate.json', 'linearise')
    prof = load_profile(GSTAR)
    r, f, nu = prof['r'], prof['f'], prof['nu']
    omega = float(prof['scalars'][2])
    lam = lam_of(r, prof['m'])
    sample_radii = [2.0, 5.0, 10.0, 18.0, 22.0]
    table = {}
    max_dev = 0.0
    sector_spread = 0.0
    for rc in sample_radii:
        rows, a_tt_an, a_rr_an = _symbol_extract(prof, rc, omega)
        table[str(rc)] = rows
        for key, row in rows.items():
            max_dev = max(max_dev, row['rel_dev'])
        for kind in ('tt', 'rr'):
            u = rows[f'u_{kind}']['numeric_real']
            v = rows[f'v_{kind}']['numeric_real']
            an = rows[f'u_{kind}']['analytic']
            sector_spread = max(sector_spread, abs(u - v) / abs(an))
    single_metric = bool(sector_spread <= SYMBOL_TOL)
    passed = bool(max_dev <= SYMBOL_TOL and single_metric)
    # lower-order print (NOT in the metric): mass-matrix entries,
    # friction coefficient, at the sample radii
    lower = {}
    nup = np.gradient(nu, r)
    lamp = np.gradient(lam, r)
    for rc in sample_radii:
        s = float(np.interp(rc, r, f))**2
        Vp = 1.0 - 2.0 * s + 1.5 * s**2
        Vpp = -2.0 + 3.0 * s
        fric = 2.0 / rc + float(np.interp(rc, r, nup)) \
            - float(np.interp(rc, r, lamp))
        lower[str(rc)] = dict(
            s=s, Vp=Vp, Vpp=Vpp, mass_u=Vp + 2.0 * s * Vpp, mass_v=Vp,
            friction=fric)
    out = dict(stage='linearise', passed=passed,
               single_metric=single_metric, max_rel_dev=float(max_dev),
               sector_spread=float(sector_spread), tol=SYMBOL_TOL,
               sample_radii=sample_radii, symbol_table=table,
               lower_order_print=lower,
               note=('symbol extracted in the archive time frame; '
                     'the constant lapse offset vs the r->inf frame '
                     'is the frozen normalisation freedom, applied '
                     'in the read stage (C-NORM-1)'))
    ckpt_dump('linearise.json', out)
    print(f"linearise: max |a_num/a_an - 1| = {max_dev:.3e} "
          f"(tol {SYMBOL_TOL}); sector spread = {sector_spread:.3e}")
    print(f"linearise: single metric = {single_metric}; "
          f"{'PASS' if passed else 'FAIL (machinery / sectors)'}")
    return out


# --------------------------------------------------------- controls
def _stations_from_record():
    st = json.load(open(FL295_STATIONS))
    return {k: float(v['r']) for k, v in st['reads'].items()}


def _D_at(r, A, radii):
    D = 1.0 - np.sqrt(A)
    return {str(x): float(np.interp(x, r, D)) for x in radii}


def mode_controls():
    require('gate.json', 'controls')
    prof0 = load_profile(0.0)
    r = prof0['r']
    stations = _stations_from_record()
    station_radii = sorted(set(stations.values()) | {25.0})

    # ---- C-a: vanishing background, same grid, same pipeline
    zero = np.zeros_like(r)
    nu_inf_ca = nu_inf_estimate(r, zero, **NUINF_MAIN)
    A_ca, B_ca = exc_arrays(r, zero, zero, nu_inf_ca)
    dev_ca = dict(max_A=float(np.max(np.abs(A_ca - 1.0))),
                  max_B=float(np.max(np.abs(B_ca - 1.0))),
                  max_D=float(np.max(np.abs(1.0 - np.sqrt(A_ca)))))
    fit_ca = fit_gamma(r, A_ca, B_ca, MAIN_WINDOW)
    ca_pass = bool(max(dev_ca.values()) <= CTRL_TOL)

    # ---- C-b: gravity-OFF lump (archive G = 0 rung, omega = 0.85)
    nu_inf_cb = nu_inf_estimate(r, prof0['nu'], **NUINF_MAIN)
    A_cb, B_cb = exc_arrays(r, prof0['m'], prof0['nu'], nu_inf_cb)
    dev_cb = dict(max_A=float(np.max(np.abs(A_cb - 1.0))),
                  max_B=float(np.max(np.abs(B_cb - 1.0))))
    fit_cb = fit_gamma(r, A_cb, B_cb, MAIN_WINDOW)
    m_floors = [abs(fit_ca['M_exc']), abs(fit_cb['M_exc'])]
    for w in PARTNER_WINDOWS:
        m_floors.append(abs(fit_gamma(r, A_cb, B_cb, w)['M_exc']))
    for stp in (2, 4):
        m_floors.append(abs(fit_gamma(r, A_cb, B_cb, MAIN_WINDOW,
                                      step=stp)['M_exc']))
    floor_M = max(m_floors)
    priceable = bool(abs(fit_cb['M_exc']) > max(floor_M, CTRL_TOL)
                     and floor_M > 0.0)
    # note: if all M_exc values are ~0 the max IS |M_exc| itself;
    # priceability requires EXCEEDING the spread of the others
    others = m_floors[1:]
    priceable = bool(abs(fit_cb['M_exc']) >
                     max(max(others), abs(fit_ca['M_exc']), CTRL_TOL))
    cb_pass = bool(not priceable)
    branch = ('fit fails its own floor test — no gamma priceable '
              'from G = 0' if cb_pass else
              'gamma PRICED from G = 0 — control FAILS')
    passed = bool(ca_pass and cb_pass)
    out = dict(stage='controls', passed=passed,
               Ca=dict(passed=ca_pass, deviations=dev_ca,
                       nu_inf=nu_inf_ca, fit=fit_ca, tol=CTRL_TOL),
               Cb=dict(passed=cb_pass, deviations=dev_cb,
                       nu_inf=nu_inf_cb, fit=fit_cb,
                       floor_M=float(floor_M), priceable=priceable,
                       branch=branch,
                       omega=float(prof0['scalars'][2])),
               stations=stations)
    ckpt_dump('controls.json', out)
    print(f"C-a (Minkowski return): max dev A/B/D = "
          f"{dev_ca['max_A']:.2e} / {dev_ca['max_B']:.2e} / "
          f"{dev_ca['max_D']:.2e} -> {'PASS' if ca_pass else 'FAIL'}")
    print(f"C-b (gravity-off lump): |M_exc| = "
          f"{abs(fit_cb['M_exc']):.3e} vs floor {floor_M:.3e}; "
          f"{branch} -> {'PASS' if cb_pass else 'FAIL'}")
    msg = 'PASS' if passed else 'FAIL -> NOT ADOPTED (control)'
    print(f"Gate A1: {msg}")
    return out


# ------------------------------------------------------------- read
def mode_read():
    require('gate.json', 'read')
    require('linearise.json', 'read')
    require('controls.json', 'read')
    prof = load_profile(GSTAR)
    r, m, nu = prof['r'], prof['m'], prof['nu']
    stations = _stations_from_record()
    station_radii = sorted(set(stations.values()) | {25.0})

    nu_inf_main = nu_inf_estimate(r, nu, **NUINF_MAIN)
    A, B = exc_arrays(r, m, nu, nu_inf_main)
    main = fit_gamma(r, A, B, MAIN_WINDOW)
    partners = {str(w): fit_gamma(r, A, B, w) for w in PARTNER_WINDOWS}
    decims = {str(s): fit_gamma(r, A, B, MAIN_WINDOW, step=s)
              for s in (2, 4)}
    variants = {}
    for i, var in enumerate(NUINF_VARIANTS):
        ni = nu_inf_estimate(r, nu, **var)
        Av, Bv = exc_arrays(r, m, nu, ni)
        variants[f'v{i}'] = dict(spec=var, nu_inf=ni,
                                 fit=fit_gamma(r, Av, Bv, MAIN_WINDOW))
    g = main['gamma']
    spread_window = max(abs(p['gamma'] - g) for p in partners.values())
    spread_grid = max(abs(d['gamma'] - g) for d in decims.values())
    spread_norm = max(abs(v['fit']['gamma'] - g)
                      for v in variants.values())
    floor_gamma = max(spread_window, spread_grid, spread_norm,
                      IMPORTED_REGEN_FLOOR)
    band = max(5.0 * floor_gamma, 0.01)
    D_stations = _D_at(r, A, station_radii)
    np.savez_compressed(
        os.path.join(HERE, 'profiles_exc.npz'),
        r=r, A_exc=A, B_exc=B, D=1.0 - np.sqrt(A),
        nu_inf=np.array([nu_inf_main]))
    out = dict(stage='read', passed=True, gamma_exc=g,
               M_exc=main['M_exc'], c_B=main['c_B'], main_fit=main,
               partner_fits=partners, decimation_fits=decims,
               nu_inf_main=nu_inf_main, nuinf_variants=variants,
               floor_components=dict(window=float(spread_window),
                                     grid=float(spread_grid),
                                     norm=float(spread_norm),
                                     imported=IMPORTED_REGEN_FLOOR),
               floor_gamma=float(floor_gamma), band_A2=float(band),
               stations=stations, D_stations=D_stations,
               ADM_M=float(prof['scalars'][4]),
               omega=float(prof['scalars'][2]))
    ckpt_dump('read.json', out)
    print(f"read: nu_inf (main) = {nu_inf_main:+.8f}; "
          f"M_exc = {main['M_exc']:.6f} (ADM M = "
          f"{float(prof['scalars'][4]):.6f}); c_B = {main['c_B']:.6f}")
    print(f"read: gamma_exc = {g:.8f}; floors: window "
          f"{spread_window:.2e}, grid {spread_grid:.2e}, norm "
          f"{spread_norm:.2e}, imported {IMPORTED_REGEN_FLOOR:.1e} "
          f"-> floor_gamma = {floor_gamma:.2e}; Bar A2 band = {band:.4f}")
    print(f"read: D stations = {D_stations}")
    return out


# ------------------------------------------------------------ judge
def mode_judge():
    read = ckpt_load('read.json')
    if read is None:
        raise SystemExit('FAIL-CLOSED: judge requires ckpt/read.json')
    g = read['gamma_exc']
    band = read['band_A2']
    d_gam = abs(g - GAMMA_REF)
    a2_pass = bool(d_gam <= band)
    D = read['D_stations']
    stations = read['stations']
    ridge_r = str(stations['ridge'])
    centre = D[str(stations['centre'])]
    ridge = D[ridge_r]
    far25 = D['25.0']
    ordered = sorted(read['D_stations'].items(),
                     key=lambda kv: float(kv[0]))
    tail = [(float(k), v) for k, v in ordered
            if float(k) >= stations['ridge']]
    mono_ok = True
    run_min = tail[0][1]
    max_rise = 0.0
    for _, v in tail[1:]:
        max_rise = max(max_rise, v - run_min)
        run_min = min(run_min, v)
    mono_ok = bool(max_rise <= 0.02)
    a3 = dict(centre=dict(D=centre, target=0.15,
                          passed=bool(abs(centre - 0.15) <= 0.05)),
              ridge=dict(D=ridge, target=0.17,
                         passed=bool(abs(ridge - 0.17) <= 0.05)),
              far25=dict(D=far25, bar=0.01,
                         passed=bool(far25 <= 0.01)),
              monotone=dict(max_rise=float(max_rise), bar=0.02,
                            passed=mono_ok))
    a3_pass = bool(all(c['passed'] for c in a3.values()))
    if a2_pass and a3_pass:
        verdict = ('METRIC READ AGREES — CLOCK CANDIDATE PRICED '
                   '(KINEMATIC CROSS-CHECK ONLY)')
    elif a2_pass:
        verdict = 'METRIC READ AGREES — NO CLOCK CANDIDATE'
    else:
        verdict = 'READOUT NOT ADOPTED (γ mismatch)'
    out = dict(stage='judge', passed=True, verdict=verdict,
               A2=dict(gamma_exc=g, gamma_ref=GAMMA_REF,
                       abs_diff=float(d_gam), band=band,
                       floor_gamma=read['floor_gamma'],
                       passed=a2_pass),
               A3=a3, A3_passed=a3_pass)
    ckpt_dump('judge.json', out)
    print(f"Bar A2: |gamma_exc - {GAMMA_REF}| = {d_gam:.3e} vs band "
          f"{band:.4f} -> {'PASS' if a2_pass else 'FAIL'}")
    print(f"Bar A3: centre {a3['centre']}; ridge {a3['ridge']}; "
          f"far25 {a3['far25']}; monotone {a3['monotone']} -> "
          f"{'PASS' if a3_pass else 'FAIL'}")
    print(f"VERDICT (FL-316, kinematic cross-check only): {verdict}")
    return out


MODES = dict(gate=mode_gate, linearise=mode_linearise,
             controls=mode_controls, read=mode_read, judge=mode_judge)

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'gate'
    if mode not in MODES:
        raise SystemExit(f'unknown mode {mode!r} '
                         f'(gate|linearise|controls|read|judge)')
    print(ALGEBRA)
    MODES[mode]()
