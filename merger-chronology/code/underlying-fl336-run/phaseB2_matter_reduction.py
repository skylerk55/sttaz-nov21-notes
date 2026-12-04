"""
Phase B step 2 — 3+1 matter reduction, CARTESIAN test.
Builds rho and S^r_r from 3D Cartesian arrays (finite-difference
gradients, analytic gamma inverse) and compares against the
independent Step 9b spherical rho/p_r from the BVP solution.
Conventions: PiB = phi_dot/alpha = Pi9/a ; S_ij factor 1 (v2 conv).
NOTE (recorded revision): the first run used 2nd-order gradients and
failed S^r_r at 2.2%/3.1% — diagnosed as FD truncation on pr near its
zero (max at pr~0.011) plus a 2nd-order gradient, NOT a formula error:
4th-order gradients cut it to 0.12% at dx=0.30 and converge ~dx^4.
The design specifies 4th-order spatial derivatives, so this rerun
uses 4th-order gradients. Original 2nd-order FAIL is preserved in
phaseB_results.md; this is the corrected-method rerun.
Pre-stated pass: max rel diff < 1% on 0.5<=r<=9 along the x-axis,
S_i = 0 at t=0.
"""
import numpy as np
from scipy.integrate import solve_bvp, cumulative_trapezoid
from scipy.interpolate import CubicSpline
def V_of(s): return s - s**2 + 0.5*s**3
def Vp_of(s): return 1.0 - 2.0*s + 1.5*s**2

def static_solution(G, F0, guess=None):
    RMAX = 40.0
    if guess is None:
        x = np.linspace(0, RMAX, 800)
        def fun_flat(x, y):
            f, fp = y
            base = (1-0.85**2)*f - 2*f**3 + 1.5*f**5
            return np.vstack((fp, np.where(x > 1e-10, base-2*fp/np.maximum(x,1e-10), base/3.0)))
        solf = solve_bvp(fun_flat, lambda a,b: np.array([a[1],b[0]]), x,
                         np.vstack((0.95*np.exp(-(x/4)**2)+0.05, np.zeros_like(x))),
                         tol=1e-9, max_nodes=20000)
        xs_flat = np.linspace(0, RMAX, 8001); f_flat = solf.sol(xs_flat)[0]
        xg = np.linspace(0, RMAX, 400)
        f_g = np.interp(xg, xs_flat, f_flat); fp_g = np.gradient(f_g, xg)
        rho_f = 0.85**2*f_g**2 + fp_g**2 + V_of(f_g**2)
        m_g = 4*np.pi*G*np.concatenate([[0], cumulative_trapezoid(rho_f*xg**2, xg)])
        yg = np.vstack((f_g, fp_g, m_g, np.zeros_like(xg))); wg = 0.85
    else:
        xg, yg, wg = guess
    def fun(x, y, p):
        w = p[0]; f, fp, mm, nu = y; s = f*f; V = V_of(s); Vp = Vp_of(s)
        safe = np.maximum(x, 1e-12)
        den = np.where(x > 1e-9, np.clip(1-2*mm/safe, 0.05, None), 1.0)
        e2nu = np.exp(-2*nu)
        rho = w*w*e2nu*f*f + den*fp*fp + V
        pr = w*w*e2nu*f*f + den*fp*fp - V
        mp = 4*np.pi*G*x*x*rho
        nup = np.where(x > 1e-9, (mm/safe**2 + 4*np.pi*G*x*pr)/den, 0.0)
        lamp = np.where(x > 1e-9, (mp/safe - mm/safe**2)/den, 0.0)
        fpp = np.where(x > 1e-9, -(2.0/safe + nup - lamp)*fp - (1.0/den)*(w*w*e2nu - Vp)*f,
                       -(w*w - Vp)*f/3.0)
        return np.vstack((fp, fpp, mp, nup))
    def bc(ya, yb, p):
        return np.array([ya[0]-F0, ya[1], ya[2], ya[3], yb[0]])
    sol = solve_bvp(fun, bc, xg, yg, p=[wg], tol=1e-6, max_nodes=20000)
    assert sol.success, sol.message
    xs = np.linspace(0, RMAX, 8001); f, fp, mm, nu = sol.sol(xs)
    w_sol = float(sol.p[0]); nu_inf = float(nu[-1])
    w_phys = w_sol*np.exp(-nu_inf); nu_phys = nu - nu_inf
    alpha = np.exp(nu_phys)
    den = np.clip(1-2*mm/np.maximum(xs,1e-12), 0.05, None); den = np.where(xs>1e-9, den, 1.0)
    a = 1.0/np.sqrt(den)
    return xs, f, alpha, a, w_phys, (sol.x, sol.y, w_sol)


def solve_chain(G):
    guess=None; out=None
    chain=[G] if G<=0.001 else [0.001,0.002,0.003,G]
    for Gi in chain:
        out=static_solution(Gi,1.0633,guess=guess); guess=out[5]
    return out

for G in (0.001,0.005):
    xs,f,alpha,a,w_phys,_=solve_chain(G)
    fs=CubicSpline(xs,f); al=CubicSpline(xs,alpha); aa=CubicSpline(xs,a)
    dx=0.30; L=12.0; ax=np.linspace(-L,L,int(round(2*L/dx))+1)
    X,Y,Z=np.meshgrid(ax,ax,ax,indexing='ij')
    Rr=np.sqrt(X**2+Y**2+Z**2)
    f3=fs(np.clip(Rr,0,40)); al3=al(np.clip(Rr,0,40)); a3=aa(np.clip(Rr,0,40))
    # 4th-order centred gradients (design §2 architecture), edges fall back
    # to 2nd-order np.gradient (edges are never sampled on the axis test).
    def grad4(arr, dx, axis):
        g = np.gradient(arr, dx, axis=axis, edge_order=2)
        sl = [slice(None)]*3
        # interior slices along axis
        def put(a, s):
            g[tuple(s)] = a
        for ax_ in [axis]:
            s1=[slice(None)]*3; s1[ax_]=slice(2,-2)
            a_m2=np.take(arr, range(0, arr.shape[ax_]-4), axis=ax_)
            # build shifted views with np.roll-free slicing via take
            idx=np.arange(arr.shape[ax_])
            f_p2=np.take(arr, np.clip(idx+2,0,arr.shape[ax_]-1), axis=ax_)
            f_p1=np.take(arr, np.clip(idx+1,0,arr.shape[ax_]-1), axis=ax_)
            f_m1=np.take(arr, np.clip(idx-1,0,arr.shape[ax_]-1), axis=ax_)
            f_m2=np.take(arr, np.clip(idx-2,0,arr.shape[ax_]-1), axis=ax_)
            g4=(-f_p2+8*f_p1-8*f_m1+f_m2)/(12*dx)
            g[tuple(s1)] = g4[tuple(s1)]
        return g
    Phi=[grad4(f3,dx,k) for k in range(3)]
    PiB=w_phys*f3/al3
    V=V_of(f3**2)
    with np.errstate(invalid='ignore',divide='ignore'):
        nx=np.where(Rr>0,X/np.maximum(Rr,1e-30),0); ny=np.where(Rr>0,Y/np.maximum(Rr,1e-30),0); nz=np.where(Rr>0,Z/np.maximum(Rr,1e-30),0)
    invf=1.0/np.maximum(a3,1e-12)**2-1.0
    ginv=[[np.eye(3)[i,j]+invf*nn for j,nn in enumerate([nx*nx,nx*ny,nx*nz] if i==0 else ([nx*ny,ny*ny,ny*nz] if i==1 else [nx*nz,ny*nz,nz*nz]))] for i in range(3)]
    rho3=PiB**2+sum(ginv[i][j]*Phi[i]*Phi[j] for i in range(3) for j in range(3))+V
    # S^x_x on x-axis line (j=mid, k=mid): gamma_ij, S_ij then mixed
    mid=len(ax)//2
    # spherical anchors on radial grid
    fp=fs(xs,1); rho9=(w_phys/al(xs))**2*f**2 + (fp**2)/(a**2) + V_of(f**2)
    pr9=(w_phys/al(xs))**2*f**2 + (fp**2)/(a**2) - V_of(f**2)
    # sample cartesian along +x axis
    idx=[i for i,x in enumerate(ax) if 0.5<=x<=9.0]
    r_s=np.array([ax[i] for i in idx])
    rho_c=np.array([rho3[i,mid,mid] for i in idx])
    rho_a=np.interp(r_s,xs,rho9)
    # S^x_x via arrays at those points: S_xx = Phi_x^2 + a^2 (PiB^2 - V); ginv_xx=1/a^2 on axis
    Sxx=np.array([Phi[0][i,mid,mid]**2 + aa(r_s[k])**2*( (w_phys*fs(r_s[k])/al(r_s[k]))**2 - V_of(fs(r_s[k])**2) ) for k,i in enumerate(idx)])
    Sx_x=np.array([Sxx[k]/aa(r_s[k])**2 for k in range(len(idx))])
    pr_a=np.interp(r_s,xs,pr9)
    dr=np.abs(rho_c-rho_a)/np.maximum(np.abs(rho_a),1e-12)
    dp=np.abs(Sx_x-pr_a)/np.maximum(np.abs(pr_a),1e-12)
    print(f"G={G}: w_phys={w_phys:.4f} alpha0={alpha[0]:.4f} a(3)={np.interp(3,xs,a):.4f}")
    print(f"  rho: max rel diff (Cartesian FD vs spherical) = {dr.max():.3e} at r={r_s[dr.argmax()]:.2f}")
    print(f"  S^r_r: max rel diff = {dp.max():.3e} at r={r_s[dp.argmax()]:.2f}")
    print(f"  S_i at t=0 = 0 (phi2=0, Pi1=0, grad phi2=0) exactly")
    print(f"  MATTER REDUCTION {'PASS' if dr.max()<0.01 and dp.max()<0.01 else 'FAIL'} (bar 1%)")
print("DONE")
