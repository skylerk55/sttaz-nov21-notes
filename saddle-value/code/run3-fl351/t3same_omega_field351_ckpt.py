# FL-351 VARIANT of the FL-337 driver (lane B build, Nov 20, 2026). Asserted transforms only; validated modules unmodified. See BUILD-FL351.md.
"""FL-337 VARIANT (Nov 12, 2026) of the FL-299 variant driver
(t3same_omega_field299_ckpt.py, UNMODIFIED in this package).
DESIGN-fl337-leg-e-asymmetric-perturbation-2026-11-12.md:
the SAME build as FL-323 / FL-299 / FL-270 / FL-066
(identical IC, box, driver lineage; registered config
G=0 d=7 dx=0.30 T=150, coarse cadence 10, fine cadence 2
from win_start=70), with the FL-323 prints/scheduling
changes (docstring; t3sameof351 checkpoint prefix; target
scheduler -- exact labels 0,10,...,60,70,72,...,150) PLUS
the one physics change of this registration: an optional
argv[10] DELTA337 (radians, default 0.0). In build_state,
the second ball's (z0=+d/2) matter contribution
(p1, p2, dp1, dp2), after its anti sign-flip, is rotated
by DELTA337 as an exact phase rotation of the complex
field and its time derivative. Amplitudes, positions,
charges, widths and the metric sector (profile factor fc
only) are untouched. DELTA337 = 0.0 is an exact
floating-point identity (cos=1, sin=0): the parent
freezes reproduce exactly. The registered run passes
DELTA337 = 0.50. Every print line format is byte-identical
to FL-299; evolution, gauge, boundary, RK4 and all
integrands inherited UNCHANGED. Validated modules NOT
modified.
Usage: python3 t3same_omega_field337_ckpt.py G d dx T
[diag_coarse] [L] [F0] [diag_fine] [win_start] [delta]
---
FL-299 VARIANT (Nov 11, 2026) of the FL-270 variant driver
(t3same_omega_field270_ckpt.py, UNMODIFIED in this package).
DESIGN-fl299-leg-e-pitch-read-2026-11-11.md s2: the SAME
build as FL-270 / FL-066 (identical IC, box, driver lineage;
print cadence dt=2 at t >= 70, dt=10 outside; T=150), with
exactly ONE further prints-only change, recorded here:
(1) this docstring block; (2) a new C2CSLICE line at EVERY
diagnostic print (after the C2SLICE print block; also on
T=0 gate prints, like C2PSHARE): the
complex axial slice phi(z) = _phi[0] + i*_phi[1] along the
z axis through the box centre (the same components whose
modulus C2SLICE prints), re and im parts printed to 6
decimals as "C2CSLICE t=.. axis=z x=0 y=0 re=.. im=..";
(3) checkpoint filenames carry a t3sameof299 prefix (this
variant can never resume an FL-270 / FL-066 or Arm E
checkpoint, nor the reverse). Every pre-existing print line
is byte-identical; evolution, gauge, boundary, RK4 and all
integrands inherited UNCHANGED. Validated modules NOT
modified. The C2CSLICE print is a data-product addition at
build level (DESIGN-fl299 s2a): FL-296 certified the
frequency-decomposition read on complex slices only, and
the amplitude-only C2SLICE product starves it.
Usage: python3 t3same_omega_field299_ckpt.py G d dx T
[diag_coarse] [L] [F0] [diag_fine] [win_start]
---
FL-270 VARIANT (Nov 10, 2026) of the FL-066 variant driver
(t3same_omega_field66_ckpt.py, UNMODIFIED in this package).
DESIGN-fl270-per-peak-eshare-leg-e-2026-11-10.md: the SAME
build as FL-066 (identical IC, box, driver lineage; finer
print cadence dt=2 at t >= 70, dt=10 outside; T=150), with
exactly ONE further prints-only change, recorded here:
(1) this docstring block; (2) an import of the frozen peak
finder (p16field_classifier.find_slice_maxima, UNMODIFIED);
(3) a new C2PSHARE line at EVERY diagnostic print, after the
C2ESHARE line (design s3): genuine peaks from the frozen
finder on the axial |phi| slice (PEAK_AMP=0.30); mask = union
of radius-6 spheres centred on EVERY genuine peak (centre
(0,0,z_k)); every voxel of the union mask assigned to its
nearest peak centre (Euclidean; ties to the lower peak index
in the amp-sorted order); per-peak masked energies E_k and
charges Q_k from the SAME _eden/_qden integrands; printed as
C2PSHARE t=.. n=.. E_m=.. E_1=.. z_1=.. share_1=.. Q_1=.. ..
with share_k = E_k / E_m, E_m = sum_k E_k, shares printed to
6 decimals; n=0 prints E_m=0.000000 with no shares; (4)
checkpoint filenames carry a t3sameof270 prefix (this variant
can never resume an FL-066 or Arm E checkpoint, nor the
reverse). Every pre-existing print line is byte-identical;
evolution, gauge, boundary, RK4 and all integrands inherited
UNCHANGED. Validated modules NOT modified.
Usage: python3 t3same_omega_field270_ckpt.py G d dx T
[diag_coarse] [L] [F0] [diag_fine] [win_start]
---
FL-066 VARIANT (Nov 9, 2026) of the P-16-FIELD ARM E driver
(t3same_omega_field_ckpt.py, UNMODIFIED in this package).
DESIGN-fl066-leg-e-why-diagnostic-2026-11-07.md: same build as
P-16-FIELD leg E, exactly two design changes -- finer print
cadence and longer T -- plus the prints-only instrumentation
those reads require. Changes vs the Arm E copy, recorded here:
(1) this docstring block; (2) CLI gains [diag_fine] [win_start]:
argv[5] is now the COARSE cadence (design: dt=10 outside the
fragmentation window), argv[8]=diag_fine (dt=2) applies at
prints with t >= win_start, argv[9]=win_start (default 70.0 --
build-level operationalization recorded in BUILD-FL066.md:
the parent brackets fragmentation at t=81.7-100, so the fine
cadence is live from t=70 through T); (3) C2SLICE prints at
EVERY diagnostic print (parent: final third only) so the
peak-count trajectory exists across the window; (4) a new
C2ESHARE line at every print carrying per-half masked energies
E_Lm/E_Rm from the SAME _eden integrand and radius-6 peak mask
the parent already computes (Q_Lm/Q_Rm are the parent's own
values) -- the per-fragment E/Q shares of design s3; (5)
checkpoint filenames carry a t3sameof66 prefix (this variant
can never resume an Arm E checkpoint, nor the reverse).
Every pre-existing print line is byte-identical; evolution,
gauge, boundary, RK4 and all integrands inherited UNCHANGED.
Usage: python3 t3same_omega_field66_ckpt.py G d dx T
[diag_coarse] [L] [F0] [diag_fine] [win_start]
---
P-16-FIELD ARM E VARIANT (Nov 3, 2026) of the P-16-WHY omega
variant (t3same_omega_ckpt.py, sha256 97a21e259aaa..., UNMODIFIED
in this package). Changes vs the WHY omega copy, byte-diffed and
recorded here: (1) this docstring block; (2) checkpoint filenames
carry a t3sameof prefix (this variant can never resume a WHY
omega checkpoint, nor the reverse); (3) DIAGNOSTICS ONLY, no
dynamics changes: diagnostics() additionally prints, after the
unchanged diag line, a C2CEN line at every print (half-space
charge centroids zbar_L, zbar_R from the same charge-density
integrand the driver already sums for Q_L / Q_R) and -- only at
prints in the final third (t >= T - T/3) -- a C2SLICE line
carrying |phi| along the z axis through the box centre,
byte-for-byte the P-16-WHY C2 instrumentation block. Every
pre-existing print line is byte-identical to the WHY omega
variant; the t = 0 gate output matches it exactly (verified at
build). Evolution, gauge, boundary, RK4 and all integrands are
inherited UNCHANGED. Validated modules NOT modified.
Usage: python3 t3same_omega_field_ckpt.py G d dx T [diag_every] [L] [F0]
---
P-16-WHY ARM E VARIANT (Nov 2, 2026, amendment addendum to
DESIGN-p16-why-capture.md) of the OPP-1 recorded same-sign driver
(t3same_opp1_ckpt.py, sha256 c96e2b47af50..., UNMODIFIED in this
package). Changes vs the production copy, byte-diffed and recorded
here: (1) this docstring block; (2) CLI gains [F0]: G d dx T
[diag_every] [L] [F0], F0 default 1.0633 (the omega=0.85 build --
the production driver's hard-coded value); (3) solve_chain passes
F0 to static_solution instead of the literal 1.0633, seeding the
BVP initial guess with a flat profile solved at the target omega
when F0 implies omega != 0.85 (the t3dip_omega_ckpt.py lineage's
_flat_guess construction, copied verbatim -- initial guess only;
static_solution's own BVP produces the profile used); F0 table:
1.0564 -> omega 0.80, 1.0118 -> omega 0.90, 1.0633 -> omega 0.85;
(4) checkpoint filenames carry a t3sameo prefix and the F0 value
(so this variant can never resume a production checkpoint, nor
the reverse); (5) the header line gains an F0= token (print
identity only -- every other print line, including BUILD-ONLY /
FINAL / diag formats, is byte-identical to production, so the
P-16 analyser parses this variant unchanged). ANTI_B stays False
(same-sign sector). Evolution, gauge, boundary, RK4 and all
integrands are inherited UNCHANGED. Validated modules NOT
modified.
Usage: python3 t3same_omega_ckpt.py G d dx T [diag_every] [L] [F0]
---
OPP-1 RECORDED COPY (Oct 30, 2026) of phaseB2nbopt_t3dip_ckpt.py —
at-rest SAME-SIGN pair statics for DESIGN-lump-identity.md §10.2
(test OPP-1, charge sign as the binding ingredient). Changes vs the
production original, byte-diffed and recorded here: (1) this
docstring block; (2) ANTI_B = True -> False (the second ball is
built NOT conjugated: same-sign / in-phase pair). Everything else
— evolution, integrands, diagnostics, checkpoint naming — is
byte-identical to the production driver. Checkpoint files land in
this directory (opp1-builds/), keyed identically; T=0 is
build-only, so no checkpoint is written by these runs.
---
Tier 3 binding-dip driver — at-rest anti pair energetics, measurements only.

Design: phaseB2nbopt_tier3_design.md section 4 (written BEFORE this
driver, approved through to execution by Skyler Oct 27, 2026).
Confirmation criteria live in the design (section 4.4); this driver
prints measurements only and NO verdict.

Base file: phaseB2nbopt_t3flip_ckpt.py (itself a recorded copy of
the validated v4lscan lineage). Changes vs t3flip (byte-diffed at
build time; recorded here):
(1) this docstring;
(2) CLI: G d dx T [diag_every] [L] — the pair is the AT-REST ANTI
    pair at separation d (centres z = -/+ d/2), the Phase 3 / Tier 1
    binding configuration; v is identically 0 (no boost, no phase
    gradient). d = 0 selects the SINGLE-BALL reference build (one
    ball at the origin, anti flag off) for the same-code threshold;
(3) checkpoint filenames carry a t3dip prefix and the (G, d, T, L)
    key;
(4) T = 0 is build-only: print the t=0 diagnostics and exit (the
    design's E0 set);
(5) REVISION Oct 27, 2026 (diagnostics only, BEFORE any production
    run; basis in phaseB2nbopt_tier3_design.md "Revision R1"):
    diagnostics additionally print peak-following masked integrals
    E_m, Q_Lm, Q_Rm (same integrands, union of two radius-6 spheres
    on the current peaks) — see the t3flip docstring for the
    whole-box drain the smokes found in this geometry. Drift and
    the design's evolution-set dip judgement use the masked
    quantities; whole-box values are still printed;
(4) BUILD replaced: two-ball superposition initial data (design
    section 2.2). Matter: the Tier 1/2 prescription
    (map_tier1_sweep.py run_anti boosted()) — Lorentz-contracted
    static profile, phase gradient Theta = -w_phys * Lg * vv * (z-z0),
    per-ball (phi, dphi/dt) built from the profile and its spline
    derivative, ANTI ball = conjugate (phi2, dphi2 sign-flipped).
    Metric (G>0): superposition of the validated single-ball build's
    deviations from flat (physical metric components and lapse),
    chi from the exact determinant, GamT rebuilt by the base build's
    own loop verbatim. Pi = (dphi/dt) / alpha_superposed pointwise
    (the base build's convention Pi2 = w f / alpha, applied locally).
    At G=0 this degenerates exactly to flat metric + matter
    superposition (the V4 route). Single-ball limit is NOT claimed;
    the t=0 gates in the design (section 2.5) are the check.
(5) DIAGNOSTICS replaced: whole-box Q/E by the unmodified
    charge_energy; half-space charges Q_L/Q_R from the SAME charge
    integrand (L-scan replication, self-checked at t=0); per-half
    |phi| peaks + z (Tier 1 peak convention); separation; energy
    centroid z; CUTOFF flag when a peak first passes |z|=10; the
    V6 constraint quantities (H_L2, M_L2, GamC, H/maxrho, M/maxrho)
    and min(1-2m/r) axis diagnostic retained from the base prints.
(6) final block prints measurements + drift percentages only.
Evolution, gauge, boundary, RK4, and all integrands are inherited
UNCHANGED. Validated modules phaseB2nbopt_bssn.py / phaseB2_bssn.py
NOT modified.
Usage: python3 phaseB2nbopt_t3flip_ckpt.py case G v dx T [diag_every] [L]
"""
import numpy as np, sys, time, os
from scipy.interpolate import CubicSpline
from phaseB2_bssn import State, constraints, gamma_constraint, apply_boundaries, charge_energy, d, matter, unpack
from phaseB2nbopt_bssn import NB
from p16field_classifier import find_slice_maxima  # FL-270: frozen finder (prints only)

from scipy.integrate import solve_bvp, cumulative_trapezoid
src = open('/home/hatch/workspace/research/sttaz-v2/phaseB2_matter_reduction.py').read()
exec(src[src.index('def V_of'):src.index('def solve_chain')])

G = float(sys.argv[1]); dsep = float(sys.argv[2]); v = 0.0; dx = float(sys.argv[3]); T = float(sys.argv[4])
diag_every = float(sys.argv[5]) if len(sys.argv) > 5 else 2.5
L = float(sys.argv[6]) if len(sys.argv) > 6 else 15.0
ANTI_B = False
F0 = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0633
diag_fine = float(sys.argv[8]) if len(sys.argv) > 8 else 2.0
win_start = float(sys.argv[9]) if len(sys.argv) > 9 else 70.0
# FL-337 (DESIGN-fl337 s3.1): optional injected phase offset
# on the second ball, radians; absent/0.0 = parent config.
DELTA337 = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0
# FL-351: right ball's own F0 (its own tone); default = F0
F0R = float(sys.argv[11]) if len(sys.argv) > 11 else F0
_WTARG_R = {1.0564: 0.80, 1.0118: 0.90, 1.0633: 0.85,
            1.046: 0.78, 1.0635: 0.82, 1.065: 0.84,
            1.059: 0.86, 1.0425: 0.88}.get(round(F0R, 4))  # FL-351 build fix, Dec 2, 2026: cleared ladder rungs added from fl351_f0cal.json results (status OK rows only; 0.95 NOT cleared, 0.76/1.0 no F0 — excluded). Note: rung 0.82's calibrated F0R 1.0635 sits 2e-4 from rung 0.85's 1.0633 key — distinct at this map's 4-decimal rounding; recorded on BUILD-FL351.md's face.
_WTARG = {1.0564: 0.80, 1.0118: 0.90, 1.0633: 0.85}.get(round(F0, 4))

# ---- checkpoint config (cell-keyed; base pattern from v4lscan) ----
CKPT_EVERY = 50
_HERE = os.path.dirname(os.path.abspath(__file__))
_gstr = f"{int(round(G * 1000)):04d}"
_dstr = f"{dsep:g}"
_tstr = f"{int(T)}" if T == int(T) else f"{T}"
_lstr = f"{L:g}"
_fstr = f"{F0:.4f}"
CKPT = os.path.join(_HERE, f"phaseB2nbopt_t3sameof337_ckpt_G{_gstr}_d{_dstr}_L{_lstr}_T{_tstr}_F{_fstr}.npz")
CKPT_TMP = CKPT.replace('.npz', '.tmp.npz')
_dt_pre = 0.25 * dx
resume_step = 0
_resume = False
if os.path.exists(CKPT):
    _cfg = np.load(CKPT)
    _ok = (float(_cfg['G']) == G and float(_cfg['dsep']) == dsep
           and float(_cfg['dx']) == dx and float(_cfg['T']) == T and float(_cfg['L']) == L)
    if _ok:
        resume_step = int(_cfg['step'])
        _resume = True
        print(f"RESUMED from checkpoint step {resume_step} (t={resume_step * _dt_pre:.2f})", flush=True)
    else:
        print("FRESH START (checkpoint config mismatch)", flush=True)
else:
    print("FRESH START (no checkpoint)", flush=True)

def save_ckpt(Sarr, step):
    np.savez(CKPT_TMP, S=Sarr, step=np.int64(step), dsep=np.float64(dsep),
             G=np.float64(G), v=np.float64(0.0), dx=np.float64(dx),
             T=np.float64(T), L=np.float64(L))
    os.replace(CKPT_TMP, CKPT)


def _flat_guess(wt):
    # step8 get_profile construction at fixed omega=wt (initial guess only;
    # static_solution's own BVP produces the profile that is used) --
    # copied verbatim from t3dip_omega_ckpt.py (P-25 lineage).
    x = np.linspace(0, 40.0, 800)
    def fun(x, y):
        f, fp = y
        base = (1.0 - wt**2) * f - 2.0 * f**3 + 1.5 * f**5
        d2 = np.where(x > 1e-10, base - 2 * fp / np.maximum(x, 1e-10), base / 3.0)
        return np.vstack((fp, d2))
    solf = solve_bvp(fun, lambda a, b: np.array([a[1], b[0]]), x,
                     np.vstack((0.95 * np.exp(-(x / 4)**2) + 0.05, np.zeros_like(x))),
                     tol=1e-9, max_nodes=20000)
    xg = np.linspace(0, 40.0, 400)
    f_g = solf.sol(xg)[0]; fp_g = np.gradient(f_g, xg)
    yg = np.vstack((f_g, fp_g, np.zeros_like(xg), np.zeros_like(xg)))
    return (xg, yg, wt)

def solve_chain(Gv):
    guess = None; out = None
    if _WTARG is not None and abs(_WTARG - 0.85) > 1e-9:
        guess = _flat_guess(_WTARG)
    chain = [Gv] if Gv <= 0.001 else [0.001, 0.002, 0.003, Gv]
    for Gi in chain:
        out = static_solution(Gi, F0, guess=guess); guess = out[5]
    return out

t_start = time.time()
xs, f, alpha_s, a_s, w_phys, _ = solve_chain(G)
fs = CubicSpline(xs, f); al = CubicSpline(xs, alpha_s); aa = CubicSpline(xs, a_s)
# FL-351: second chain for the right ball at F0R
def _solve_for(F0v, wtarg):
    guess = None
    if wtarg is not None and abs(wtarg - 0.85) > 1e-9:
        guess = _flat_guess(wtarg)
    chain = [G] if G <= 0.001 else [0.001, 0.002, 0.003, G]
    out = None
    for Gi in chain:
        out = static_solution(Gi, F0v, guess=guess); guess = out[5]
    return out
_o2 = _solve_for(F0R, _WTARG_R)
xs2, f2, al2_s, a2_s, w_phys_R, _ = _o2
fs2 = CubicSpline(xs2, f2); al2 = CubicSpline(xs2, al2_s); aa2 = CubicSpline(xs2, a2_s)
fsd = fs.derivative()
SPL_L = (fs, al, aa, fsd); SPL_R = (fs2, al2, aa2, fs2.derivative())
n = int(round(2 * L / dx)) + 1
ax = np.linspace(-L, L, n)
X, Y, Z = np.meshgrid(ax, ax, ax, indexing='ij')

if dsep == 0.0:
    CENTERS = [(0.0, 0.0, False)]
else:
    CENTERS = [(-dsep / 2, 0.0, False), (+dsep / 2, 0.0, ANTI_B)]

def ball_profiles(z0, spl=None):
    """Radial profiles of the static solution centred at (0,0,z0):
    returns f_c, al_c, a_c, and unit-vector components (arrays)."""
    Xr = X; Yr = Y; Zr = Z - z0
    Rr = np.sqrt(Xr**2 + Yr**2 + Zr**2)
    Rc = np.clip(Rr, 0, 40)
    with np.errstate(invalid='ignore', divide='ignore'):
        nx_ = np.where(Rr > 0, Xr / np.maximum(Rr, 1e-30), 0.0)
        ny_ = np.where(Rr > 0, Yr / np.maximum(Rr, 1e-30), 0.0)
        nz_ = np.where(Rr > 0, Zr / np.maximum(Rr, 1e-30), 0.0)
    _fs, _al, _aa = (spl[0], spl[1], spl[2]) if spl else (fs, al, aa)
    return _fs(Rc), _al(Rc), _aa(Rc), nx_, ny_, nz_

# ---- superposed metric (deviations from flat) ----
gphys = None; al_sup = None
per_ball = []
for (z0, vv, anti) in CENTERS:
    fc, alc, aac, nxc, nyc, nzc = ball_profiles(z0, SPL_L if z0 < 0 else SPL_R)
    am1 = aac**2 - 1.0
    gc = [1 + am1 * nxc**2, am1 * nxc * nyc, am1 * nxc * nzc,
          1 + am1 * nyc**2, am1 * nyc * nzc, 1 + am1 * nzc**2]
    if gphys is None:
        gphys = [gc[0], gc[1], gc[2], gc[3], gc[4], gc[5]]
        al_sup = alc.copy()
    else:
        gphys = [gphys[0] + gc[0] - 1.0, gphys[1] + gc[1], gphys[2] + gc[2],
                 gphys[3] + gc[3] - 1.0, gphys[4] + gc[4], gphys[5] + gc[5] - 1.0]
        al_sup = al_sup + alc - 1.0
    per_ball.append((z0, vv, anti, fc, SPL_L if z0 < 0 else SPL_R, w_phys if z0 < 0 else w_phys_R))
det = (gphys[0] * (gphys[3] * gphys[5] - gphys[4]**2)
       - gphys[1] * (gphys[1] * gphys[5] - gphys[4] * gphys[2])
       + gphys[2] * (gphys[1] * gphys[4] - gphys[3] * gphys[2]))
chi = det ** (-1.0 / 3.0)
gt = [chi * g for g in gphys]
dgt = [[d(gt[k], q, dx, False) for q in range(3)] for k in range(6)]
from phaseB2_bssn import inv3, PAIR_IDX
ginv, _ = inv3(gt)
Gam = []
for i in range(3):
    acc = np.zeros_like(chi)
    for ll in range(3):
        for m in range(3):
            for k in range(3):
                gik = ginv[PAIR_IDX[(min(i, k), max(i, k))]]
                dl = dgt[PAIR_IDX[(min(m, k), max(m, k))]][ll]
                dm = dgt[PAIR_IDX[(min(ll, k), max(ll, k))]][m]
                dk = dgt[PAIR_IDX[(min(ll, m), max(ll, m))]][k]
                acc = acc + ginv[PAIR_IDX[(min(ll, m), max(ll, m))]] * 0.5 * gik * (dl + dm - dk)
    Gam.append(acc)
z = np.zeros_like(chi)

# ---- superposed matter (Tier 1/2 boosted prescription) ----
Lg = 1.0 / np.sqrt(1.0 - v * v) if v > 0 else 1.0
phi1 = np.zeros_like(chi); phi2 = np.zeros_like(chi)
dphi1 = np.zeros_like(chi); dphi2 = np.zeros_like(chi)
for (z0, vv, anti, fc, _spl, _wb) in per_ball:
    DZ = Z - z0
    R = np.sqrt(X**2 + Y**2 + (Lg * DZ)**2)
    Rc = np.clip(R, 0, 40)
    fb = _spl[0](Rc); fpb = _spl[3](Rc)
    Theta = -_wb * Lg * vv * DZ
    re, im = np.cos(Theta), np.sin(Theta)
    dRdt = np.where(R > 1e-9, -Lg * Lg * vv * DZ / np.maximum(R, 1e-9), 0.0)
    A = fpb * dRdt
    B = _wb * Lg * fb
    p1 = fb * re; p2 = fb * im
    dp1 = A * re - B * im
    dp2 = A * im + B * re
    if anti:
        p2 = -p2; dp2 = -dp2
    if DELTA337 != 0.0 and z0 > 0.0:
        # FL-337 perturbation (DESIGN-fl337 s3.2): exact phase
        # rotation of this (second) ball's matter contribution,
        # applied after its anti flip, before accumulation.
        _c337 = float(np.cos(DELTA337)); _s337 = float(np.sin(DELTA337))
        p1, p2 = _c337 * p1 - _s337 * p2, _s337 * p1 + _c337 * p2
        dp1, dp2 = _c337 * dp1 - _s337 * dp2, _s337 * dp1 + _c337 * dp2
    phi1 = phi1 + p1; phi2 = phi2 + p2
    dphi1 = dphi1 + dp1; dphi2 = dphi2 + dp2
Pi1 = dphi1 / al_sup; Pi2 = dphi2 / al_sup
arr = [chi] + gt + [z.copy()] + [z.copy()] * 6 + Gam + [al_sup] + [z.copy()] * 3 + [z.copy()] * 3 + [phi1, phi2] + [Pi1, Pi2]
st0 = State(arr)
S = np.stack(arr)
nb = NB(n)
mid = n // 2
print(f"FL351 F0R={F0R} w_phys_R={w_phys_R:.4f}", flush=True)
print(f"T3Dopt G={G} d={dsep} dx={dx} L={L} n={n} F0={F0} w_phys={w_phys:.4f} "
      f"alpha_min={float(np.min(al_sup)):.4f} build={time.time()-t_start:.0f}s", flush=True)

if _resume:
    _data = np.load(CKPT)
    S = _data['S']
    print(f"checkpoint state loaded: S shape {S.shape}, resuming at step {resume_step}", flush=True)

try:
    del xs, f, alpha_s, a_s, fs, al, aa, fsd, gphys, al_sup, det, gt, dgt, ginv, Gam, per_ball, phi1, phi2, dphi1, dphi2
except NameError:
    pass

_cutoff_seen = [False]
def diagnostics(st, t):
    Q, E, maxamp = charge_energy(st, dx)
    _chi, _gt, _K, _At, _Gam, _alpha, _beta, _B, _phi, _Pi = unpack(st)
    _rho, _Si, _Sij, _Str, _Phi, _ = matter(st, dx, False)
    _sq = _chi ** (-1.5)
    _qden = 2 * _sq * (_phi[0] * _Pi[1] - _phi[1] * _Pi[0]) * dx**3
    _eden = _sq * _rho * dx**3
    Q_L = float(np.sum(_qden[Z < 0])); Q_R = float(np.sum(_qden[Z > 0]))
    Etot = float(np.sum(_eden))
    cen_z = float(np.sum(_eden * Z) / max(Etot, 1e-30))
    amp = np.sqrt(_phi[0]**2 + _phi[1]**2)
    ampL = np.where(Z < 0, amp, -1.0); ampR = np.where(Z > 0, amp, -1.0)
    iL = np.unravel_index(np.argmax(ampL), amp.shape)
    iR = np.unravel_index(np.argmax(ampR), amp.shape)
    zL = float(Z[iL]); zR = float(Z[iR]); aL = float(amp[iL]); aR = float(amp[iR])
    sep = zR - zL
    _mask = ((X**2 + Y**2 + (Z - zL)**2) <= 36.0) | ((X**2 + Y**2 + (Z - zR)**2) <= 36.0)
    E_m = float(np.sum(_eden[_mask]))
    Q_Lm = float(np.sum(_qden[_mask & (Z < 0)])); Q_Rm = float(np.sum(_qden[_mask & (Z > 0)]))
    cut = ""
    if (abs(zL) > 10.0 or abs(zR) > 10.0) and not _cutoff_seen[0]:
        _cutoff_seen[0] = True; cut = " CUTOFF-FIRST"
    elif abs(zL) > 10.0 or abs(zR) > 10.0:
        cut = " POST-CUTOFF"
    if t == 0.0:
        print(f"  half-space self-check t=0: Q_L+Q_R={Q_L + Q_R:.4f} vs charge_energy Q={Q:.4f}; "
              f"E halves sum={Etot:.4f} vs E={E:.4f}", flush=True)
    H, M, mr, _ = constraints(st, dx, G)
    gc, _ = gamma_constraint(st, dx)
    gxx_axis = st.a[1][:, mid, mid] / st.a[0][:, mid, mid]
    inv_gxx = 1.0 / gxx_axis
    sel = (np.abs(ax) >= 0.5) & (np.abs(ax) <= 11.0)
    min_inv = float(np.min(inv_gxx[sel]))
    a0 = float(st.a[17][mid, mid, mid])
    print(f"  t={t:.1f} Q={Q:.2f} E={E:.3f} max|phi|={maxamp:.4f} Q_L={Q_L:.2f} Q_R={Q_R:.2f} "
          f"E_m={E_m:.3f} Q_Lm={Q_Lm:.2f} Q_Rm={Q_Rm:.2f} "
          f"peakL z={zL:.2f} amp={aL:.4f} peakR z={zR:.2f} amp={aR:.4f} sep={sep:.2f} cen_z={cen_z:+.3f} "
          f"alpha0={a0:.4f} min(1-2m/r)~{min_inv:.4f} H_L2={H:.3e} M_L2={M:.3e} "
          f"H/maxrho={H/max(mr,1e-30):.3e} M/maxrho={M/max(mr,1e-30):.3e} GamC={gc:.3e}{cut} "
          f"elapsed={time.time()-t_start:.0f}s", flush=True)
    # --- P-16-FIELD instrumentation (prints only; no dynamics) ---
    _qL = Q_L; _qR = Q_R
    _zbar_L = float(np.sum(_qden[Z < 0] * Z[Z < 0]) / _qL) if _qL != 0.0 else float("nan")
    _zbar_R = float(np.sum(_qden[Z > 0] * Z[Z > 0]) / _qR) if _qR != 0.0 else float("nan")
    print(f"  C2CEN t={t:.1f} zbar_L={_zbar_L:.4f} zbar_R={_zbar_R:.4f} "
          f"sep_CoC={_zbar_R - _zbar_L:.4f} Q_L={Q_L:.4f} Q_R={Q_R:.4f}", flush=True)
    _E_Lm = float(np.sum(_eden[_mask & (Z < 0)]))
    _E_Rm = float(np.sum(_eden[_mask & (Z > 0)]))
    print(f"  C2ESHARE t={t:.1f} E_Lm={_E_Lm:.4f} E_Rm={_E_Rm:.4f} "
          f"Q_Lm={Q_Lm:.4f} Q_Rm={Q_Rm:.4f}", flush=True)
    # --- FL-270 C2PSHARE (prints only; DESIGN-fl270 s3) ---
    _peaks270 = find_slice_maxima(amp[mid, mid, :])
    _dxs270 = float(ax[1] - ax[0])
    _zs270 = [float(ax[0] + _pk["idx"] * _dxs270) for _pk in _peaks270]
    if _zs270:
        _pmask270 = np.zeros(amp.shape, dtype=bool)
        for _zk in _zs270:
            _pmask270 |= (X**2 + Y**2 + (Z - _zk)**2) <= 36.0
        _ev270 = _eden[_pmask270]; _qv270 = _qden[_pmask270]
        _xv270 = X[_pmask270]; _yv270 = Y[_pmask270]; _zv270 = Z[_pmask270]
        _d2_270 = np.stack([_xv270**2 + _yv270**2 + (_zv270 - _zk)**2
                            for _zk in _zs270], axis=1)
        _asg270 = np.argmin(_d2_270, axis=1)
        _Ek270 = [float(np.sum(_ev270[_asg270 == _k]))
                  for _k in range(len(_zs270))]
        _Qk270 = [float(np.sum(_qv270[_asg270 == _k]))
                  for _k in range(len(_zs270))]
        _Em270 = float(sum(_Ek270))
        _toks270 = []
        for _k in range(len(_zs270)):
            _sh270 = (_Ek270[_k] / _Em270) if _Em270 != 0.0 else float("nan")
            _toks270.append(f"E_{_k + 1}={_Ek270[_k]:.6f} "
                            f"z_{_k + 1}={_zs270[_k]:.4f} "
                            f"share_{_k + 1}={_sh270:.6f} "
                            f"Q_{_k + 1}={_Qk270[_k]:.6f}")
        print(f"  C2PSHARE t={t:.1f} n={len(_zs270)} E_m={_Em270:.6f} "
              + " ".join(_toks270), flush=True)
    else:
        print(f"  C2PSHARE t={t:.1f} n=0 E_m=0.000000", flush=True)
    if T > 0.0:  # FL-066: slice at every print (parent: final third)
        _slice = amp[mid, mid, :]
        print(f"  C2SLICE t={t:.1f} axis=z x=0 y=0 vals="
              + " ".join(f"{_v:.4f}" for _v in _slice), flush=True)
    # --- FL-299 C2CSLICE (prints only; DESIGN-fl299 s2a) ---
    _cs_re = _phi[0][mid, mid, :]
    _cs_im = _phi[1][mid, mid, :]
    print(f"  C2CSLICE t={t:.1f} axis=z x=0 y=0 re="
          + " ".join(f"{_v:.6f}" for _v in _cs_re)
          + " im=" + " ".join(f"{_v:.6f}" for _v in _cs_im),
          flush=True)
    return dict(Q=Q, E=E, maxamp=maxamp, Q_L=Q_L, Q_R=Q_R, E_m=E_m, Q_Lm=Q_Lm, Q_Rm=Q_Rm,
                zL=zL, zR=zR, aL=aL, aR=aR, sep=sep, H=H, M=M, mr=mr)

diag = diagnostics(st0, 0.0)
diag0 = diag
if T == 0.0:
    print(f"T3D BUILD-ONLY t=0: Q={diag['Q']:.4f} E={diag['E']:.4f} Q_L={diag['Q_L']:.4f} Q_R={diag['Q_R']:.4f} "
          f"max|phi|={diag['maxamp']:.4f} H_L2={diag['H']:.3e} H/maxrho={diag['H']/max(diag['mr'],1e-30):.3e}", flush=True)
    print("DONE", flush=True)
    sys.exit(0)
dt = 0.25 * dx
nsteps = int(round(T / dt))
coarse_steps = max(1, int(round(diag_every / dt)))
fine_steps = max(1, int(round(diag_fine / dt)))
# --- FL-337 target scheduler (prints only; FL-323 s2a pattern) ---
def _targets337():
    ts = []
    t = 0.0
    while t < win_start - 1e-9:
        ts.append(round(t, 10)); t += diag_every
    t = win_start
    while t < T - 1e-9:
        ts.append(round(t, 10)); t += diag_fine
    ts.append(round(T, 10))
    return sorted(set(ts))
_TARGETS337 = _targets337()
# targets <= the resumed state's time were printed by the prior
# process (t=0 prints pre-loop in every process); skip them here.
_next337 = [sum(1 for _t in _TARGETS337 if _t <= resume_step * dt + 1e-9)]
failed = False
for k in range(resume_step, nsteps):
    out = nb.rk4_step(S, dx, dt, G, periodic=False, gauge='1plog', eta=1.5, freeze_shift=False)
    S = out.copy()
    st = State([S[i] for i in range(28)])
    st = apply_boundaries(st, st0, X, Y, Z, dx, dt)
    S = np.stack(st.a)
    if not np.all(np.isfinite(S)):
        print(f"t={(k+1)*dt:.2f} NaN appeared; stopping", flush=True); failed = True; break
    if (k + 1) % CKPT_EVERY == 0:
        save_ckpt(S, k + 1)
        print(f"checkpoint step {k + 1}/{nsteps} saved", flush=True)
    while _next337[0] < len(_TARGETS337) and (k + 1) * dt >= _TARGETS337[_next337[0]] - 1e-9:
        diag = diagnostics(st, _TARGETS337[_next337[0]])
        _next337[0] += 1
if not failed:
    qmag0 = abs(diag0['Q_L']) + abs(diag0['Q_R']); qmag = abs(diag['Q_L']) + abs(diag['Q_R'])
    dE = 100 * (diag['E'] - diag0['E']) / abs(diag0['E'])
    dQm = 100 * (qmag - qmag0) / qmag0
    qmagm0 = abs(diag0['Q_Lm']) + abs(diag0['Q_Rm']); qmagm = abs(diag['Q_Lm']) + abs(diag['Q_Rm'])
    dEm = 100 * (diag['E_m'] - diag0['E_m']) / abs(diag0['E_m'])
    dQmm = 100 * (qmagm - qmagm0) / qmagm0
    print(f"T3D FINAL t={T} Q={diag['Q']:.2f} E={diag['E']:.3f} (dE={dE:+.3f}%) "
          f"E_m={diag['E_m']:.3f} (dE_m={dEm:+.3f}%) |Qm_L|+|Qm_R|={qmagm:.2f} (dQmag_m={dQmm:+.3f}%) "
          f"|Q_L|+|Q_R|={qmag:.2f} (t=0 {qmag0:.2f}, dQmag={dQm:+.3f}%) "
          f"max|phi|={diag['maxamp']:.4f} peakL z={diag['zL']:.2f} amp={diag['aL']:.4f} "
          f"peakR z={diag['zR']:.2f} amp={diag['aR']:.4f} sep={diag['sep']:.2f}", flush=True)
    print("T3D: measurement run — NO driver verdict (confirmation judged in the results/status files)", flush=True)
else:
    print("T3D RUN FAILED (NaN) — recorded per design section 4", flush=True)
print("DONE", flush=True)
if os.path.exists(CKPT):
    os.remove(CKPT)
