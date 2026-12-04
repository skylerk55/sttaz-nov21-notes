"""
STTAZ v2 — Step 9: self-gravitating static Q-ball (boson star), spherical symmetry.
Metric: ds^2 = -exp(2 nu) dt^2 + exp(2 lam) dr^2 + r^2 dOmega^2,
exp(-2 lam) = 1 - 2 m(r)/r, phi = f(r) exp(i w t).
Equations (units m_scalar=1, G = scan parameter):
  m'  = 4 pi G r^2 rho,   rho = w^2 exp(-2 nu) f^2 + exp(-2 lam) fp^2 + V
  nu' = (m/r^2 + 4 pi G r p_r) / (1 - 2 m/r),
        p_r = w^2 exp(-2 nu) f^2 + exp(-2 lam) fp^2 - V
  f'' + (2/r + nu' - lam') fp + exp(2 lam) (w^2 exp(-2 nu) - V') f = 0
  V(s) = s - s^2 + 0.5 s^3, s = f^2, V' = 1 - 2 s + 1.5 s^2
Boundary: f(0)=f0 (fixed at the flat-space value 1.0633), fp(0)=0,
m(0)=0, nu(0)=0, f(Rmax)=0. Unknown parameter: w.
After solving, rescale to asymptotic flatness: nu_phys = nu - nu_inf,
w_phys = w * exp(-nu_inf), so nu_phys(inf)=0 and w exp(-nu) is unchanged.
Diagnostics: ADM mass M = m(inf), E_GR = M/G (G>0; flat E at G=0),
Q_GR = 8 pi int w_phys exp(-nu_phys) a f^2 r^2 dr, a = exp(lam),
compactness C = M / r99 (r99 = radius enclosing 99% of M),
Rrms (f^2-weighted, flat weighting, comparable to 3.53).
G=0 must reproduce the flat result (w=0.85, E/Q=0.9239) — that is the
code validation. Larger G is a continuation sequence, not a fit.
A solver failure at large G is reported as "no solution found with
this method", not as a proof of nonexistence.
"""
import os
import numpy as np
from scipy.integrate import solve_bvp, simpson, cumulative_trapezoid

m_s, lam, gam = 1.0, 1.0, 0.5
RMAX = 40.0
F0 = 1.0633

# ---- flat profile, for the initial guess ----
def flat_profile():
    x = np.linspace(0, RMAX, 800)
    def fun(x, y):
        f, fp = y
        base = (m_s*m_s - 0.85**2)*f - 2*lam*f**3 + 3*gam*f**5
        d2 = np.where(x > 1e-10, base - 2*fp/np.maximum(x, 1e-10), base/3.0)
        return np.vstack((fp, d2))
    sol = solve_bvp(fun, lambda a, b: np.array([a[1], b[0]]), x,
                    np.vstack((0.95*np.exp(-(x/4)**2)+0.05, np.zeros_like(x))),
                    tol=1e-9, max_nodes=20000)
    xs = np.linspace(0, RMAX, 8001)
    return xs, sol.sol(xs)[0]

xs_flat, f_flat = flat_profile()
print(f"flat profile: f(0)={f_flat[0]:.4f}", flush=True)

def solve_gravity(G, guess):
    xg, yg, wg = guess
    def fun(x, y, p):
        w = p[0]
        f, fp, mm, nu = y
        s = f*f
        V = s - s**2 + 0.5*s**3
        Vp = 1.0 - 2.0*s + 1.5*s**2
        safe_r = np.maximum(x, 1e-12)
        den = np.clip(1.0 - 2.0*mm/safe_r, 0.05, None)
        den = np.where(x > 1e-9, den, 1.0)
        e2nu = np.exp(-2.0*nu)
        rho = w*w*e2nu*f*f + den*fp*fp + V
        pr = w*w*e2nu*f*f + den*fp*fp - V
        mp = 4*np.pi*G*x*x*rho
        nup = np.where(x > 1e-9, (mm/safe_r**2 + 4*np.pi*G*x*pr)/den, 0.0)
        lamp = np.where(x > 1e-9, (mp/safe_r - mm/safe_r**2)/den, 0.0)
        fpp_inner = np.where(x > 1e-9,
                             -(2.0/safe_r + nup - lamp)*fp - (1.0/den)*(w*w*e2nu - Vp)*f,
                             -(w*w - Vp)*f/3.0)
        return np.vstack((fp, fpp_inner, mp, nup))
    def bc(ya, yb, p):
        return np.array([ya[0]-F0, ya[1], ya[2], ya[3], yb[0]])
    sol = solve_bvp(fun, bc, xg, yg, p=[wg], tol=1e-6, max_nodes=20000, verbose=0)
    return sol

# initial guess on a 400-point mesh
xg = np.linspace(0, RMAX, 400)
f_g = np.interp(xg, xs_flat, f_flat)
fp_g = np.gradient(f_g, xg)
rho_flat = 0.85**2*f_g**2 + fp_g**2 + (f_g**2 - f_g**4 + 0.5*f_g**6)
m_g = 4*np.pi*0.001*np.concatenate([[0], cumulative_trapezoid(rho_flat*xg**2, xg)])
guess = (xg, np.vstack((f_g, fp_g, m_g, np.zeros_like(xg))), 0.85)

for G in (0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.0055, 0.0056, 0.0056214, 0.0057, 0.0058, 0.0059, 0.006, 0.0065, 0.007, 0.0075, 0.01):
    try:
        sol = solve_gravity(G, guess)
    except Exception as e:
        print(f"G={G}: SOLVER EXCEPTION {e}", flush=True)
        break
    if not sol.success:
        print(f"G={G}: SOLVER FAILED: {sol.message} (status {sol.status})", flush=True)
        break
    xs = np.linspace(0, RMAX, 8001)
    f, fp, mm, nu = sol.sol(xs)
    w_sol = float(sol.p[0])
    nu_inf = float(nu[-1])
    w_phys = w_sol * np.exp(-nu_inf)
    nu_phys = nu - nu_inf
    den = np.clip(1.0 - 2.0*mm/np.maximum(xs, 1e-12), 0.05, None)
    a = 1.0/np.sqrt(np.where(xs > 1e-9, den, 1.0))
    M = float(mm[-1])
    # r99
    idx99 = np.searchsorted(mm, 0.99*M) if M > 0 else 0
    r99 = float(xs[min(idx99, len(xs)-1)])
    Q = 8*np.pi*simpson(w_phys*np.exp(-nu_phys)*a*f*f*xs**2, xs) if M > 0 or G == 0 else float('nan')
    if G == 0:
        E = 4*np.pi*simpson((w_phys**2*f*f + fp*fp + (f*f - f**4 + 0.5*f**6))*xs**2, xs)
        Q = 8*np.pi*w_phys*simpson(f*f*xs**2, xs)
    else:
        E = M / G
    Rrms = np.sqrt(simpson(f*f*xs**4, xs) / simpson(f*f*xs**2, xs))
    C = M / r99 if r99 > 0 else float('nan')
    print(f"G={G:.4f}: w_sol={w_sol:.4f} w_phys={w_phys:.4f} nu_inf={nu_inf:.4f} "
          f"M={M:.3f} E_GR={E:.2f} Q={Q:.2f} E/Q={E/Q:.4f} Rrms={Rrms:.2f} r99={r99:.2f} C={C:.3f} "
          f"f(0)={f[0]:.4f} residual~{sol.rms_residuals.max():.1e}", flush=True)
    # --- FL-294 archiving (added; no solver content changed) ---
    xs_d = np.linspace(0, RMAX, 20001)
    f_d, fp_d, mm_d, nu_d = sol.sol(xs_d)
    os.makedirs('profiles', exist_ok=True)
    np.savez_compressed(
        f'profiles/step9_G{G:.7f}.npz',
        r=xs_d, f=f_d, fp=fp_d, m=mm_d, nu_phys=nu_d - float(nu_d[-1]),
        scalars=np.array([G, w_sol, w_phys, nu_inf, M, E, Q,
                          E / Q, Rrms, r99, C, float(f[0]),
                          float(sol.rms_residuals.max())]))
    # continuation guess: solver mesh and solution
    guess = (sol.x, sol.y, w_sol)
print("\nDONE")
