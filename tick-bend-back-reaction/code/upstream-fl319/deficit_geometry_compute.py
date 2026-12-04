"""
Deficit -> geometry computation (Nov 5, 2026).
Design: DESIGN-deficit-geometry-2026-11-05.md (frozen before this ran).

Steps, in the design's frozen order:
  1. Profile gate: validated statics solver (branch_scan.solve_profile,
     official-solver method) at omega=0.85 must reproduce the identity
     row of DESIGN-lump-identity.md to the recorded digits.
  2. Deficit density delta(r) = 2*m*w*f^2 - eps(r); enclosed deficit
     D(r); check D(inf) against m*Q - E.
  3. Accumulated resistance A(r) = (1/(mE)) int_0^r D(s)/s^2 ds;
     gamma_eff = 1/(1+A(inf)); sensitivity readings S1, S2.
  4. Legs A/B scored with M-3's frozen anchors and windows.
Cross-check: the on-disk FD profile (kaggle-strand3/profile_fd.csv)
integrated the same way (reported only).
"""
import sys
import numpy as np
from scipy.integrate import simpson, cumulative_trapezoid

sys.path.insert(0, 'branch_scan')
from branch_scan import solve_profile  # validated solver, unmodified

M, LAM, GAM6, W = 1.0, 1.0, 0.5, 0.85
IDENTITY = dict(f0=1.0633, E=337.6412, Q=365.4534, EQ=0.9239, Rrms=3.5344)

# M-3 frozen anchors (RESULTS-m3-2026-11-01.md)
DELTA_GR = 1.751256        # arcsec, coefficient-2 quadrature control
DT_GR = 123.624675         # us, coefficient-2 quadrature anchor
LEG_A_WINDOW = (1.58, 1.93)
LEG_B_FRAC = 0.10


def integrals(r, f, fp):
    V = M * M * f**2 - LAM * f**4 + GAM6 * f**6
    Q = 8 * np.pi * W * simpson(f**2 * r**2, r)
    E = 4 * np.pi * simpson((W * W * f**2 + fp**2 + V) * r**2, r)
    Rrms = np.sqrt(simpson(f**2 * r**4, r) / simpson(f**2 * r**2, r))
    return E, Q, Rrms


def deficit_chain(r, f, fp, E_ref):
    """Return delta(r), D(r), A(inf) per the design's Step 1-2."""
    V = M * M * f**2 - LAM * f**4 + GAM6 * f**6
    eps = W * W * f**2 + fp**2 + V
    delta = 2 * M * W * f**2 - eps
    D = 4 * np.pi * cumulative_trapezoid(delta * r**2, r, initial=0.0)
    # A'(r) = D(r)/(m E r^2); at r=0, D ~ r^3 so the ratio -> 0.
    integrand = np.where(r > 1e-12, D / (M * E_ref * r**2), 0.0)
    A_inf = simpson(integrand, r)
    I_D = A_inf * M * E_ref  # = int_0^inf D(s)/s^2 ds
    return delta, D, I_D, A_inf


def legs(gamma):
    delta = (1 + gamma) / 2 * DELTA_GR
    dt = (1 + gamma) / 2 * DT_GR
    a_pass = LEG_A_WINDOW[0] <= delta <= LEG_A_WINDOW[1]
    b_pass = abs(dt - DT_GR) <= LEG_B_FRAC * DT_GR
    return delta, a_pass, dt, b_pass


def main():
    print('=== STEP 1: profile gate (validated solver, omega=0.85, R=40) ===')
    res = solve_profile(W, 40, n=1200)
    got = dict(f0=res['f0'], E=res['E'], Q=res['Q'], EQ=res['EQ'], Rrms=res['Rrms'])
    for k in IDENTITY:
        print(f"  {k}: solver {got[k]:.4f}  identity {IDENTITY[k]:.4f}  "
              f"diff {abs(got[k]-IDENTITY[k]):.2e}")
    gate = (abs(got['f0'] - 1.0633) < 5e-4 and abs(got['E'] - 337.6412) < 5e-3
            and abs(got['Q'] - 365.4534) < 5e-3 and abs(got['EQ'] - 0.9239) < 5e-4
            and abs(got['Rrms'] - 3.5344) < 5e-4)
    print('  GATE:', 'PASS' if gate else 'FAIL')
    if not gate:
        print('STOP: profile does not reproduce the identity row.')
        return

    r = np.linspace(0, 40, 20001)
    f, fp = res['sol'].sol(r)
    E, Q, Rrms = integrals(r, f, fp)
    print(f'  dense-grid integrals: E={E:.4f} Q={Q:.4f} E/Q={E/Q:.4f} Rrms={Rrms:.4f}')

    print('=== STEP 2: deficit profile ===')
    delta, D, I_D, A_inf = deficit_chain(r, f, fp, E)
    D_inf = D[-1]
    print(f'  D(inf) from profile integral : {D_inf:.4f}')
    print(f'  mQ - E from identity numbers : {M*Q - E:.4f}')
    i_max = int(np.argmax(D))
    print(f'  D(r) maximum                 : {D[i_max]:.4f} at r = {r[i_max]:.3f}')
    print(f'  delta(r) sign change (tail surplus begins near): '
          f'r = {r[np.where(delta < 0)[0][0]]:.2f}')
    print(f'  int D(s)/s^2 ds              : {I_D:.4f}')

    print('=== STEP 3: gamma_eff and light legs ===')
    gamma_primary = 1.0 / (1.0 + A_inf)
    gamma_s1 = float(np.exp(-A_inf))
    A2_inf = I_D / (M * D_inf)
    gamma_s2 = 1.0 / (1.0 + A2_inf)
    print(f'  A(inf)  (primary, E-normalised)   : {A_inf:.6f}')
    print(f'  gamma_eff primary = 1/(1+A)       : {gamma_primary:.6f}')
    print(f'  S1 gamma = exp(-A)                : {gamma_s1:.6f}')
    print(f'  S2 A2(inf) (deficit-normalised)   : {A2_inf:.6f}')
    print(f'  S2 gamma = 1/(1+A2)               : {gamma_s2:.6f}')
    for name, g in [('PRIMARY', gamma_primary), ('S1', gamma_s1), ('S2', gamma_s2)]:
        d, ap, dt, bp = legs(g)
        print(f'  {name}: gamma={g:.6f}  LegA delta={d:.4f} arcsec '
              f'({"PASS" if ap else "FAIL"} vs [1.58, 1.93])  '
              f'LegB dt={dt:.3f} us ({"PASS" if bp else "FAIL"} vs '
              f'[{DT_GR*0.9:.3f}, {DT_GR*1.1:.3f}])')

    print('=== CROSS-CHECK: on-disk FD profile (kaggle-strand3/profile_fd.csv) ===')
    p = np.loadtxt('kaggle-strand3/profile_fd.csv', delimiter=',', skiprows=1)
    rf, ff = p[:, 0], p[:, 1]
    fpf = np.gradient(ff, rf, edge_order=2)
    Ef, Qf, Rf = integrals(rf, ff, fpf)
    _, Df, I_Df, A_f = deficit_chain(rf, ff, fpf, Ef)
    print(f'  FD profile: E={Ef:.4f} Q={Qf:.4f} E/Q={Ef/Qf:.4f} Rrms={Rf:.4f}')
    print(f'  FD D(inf)={Df[-1]:.4f}  int D/s^2={I_Df:.4f}  A(inf)={A_f:.6f}  '
          f'gamma={1/(1+A_f):.6f}')


if __name__ == '__main__':
    main()
