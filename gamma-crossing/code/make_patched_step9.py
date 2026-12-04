"""
FL-294 build step: generate step9_gravity_arch.py from the validated
../step9_gravity.py. The parent solver is never edited. Patches
(FL-267's generator pattern, plus the sequence extension the
FL-294 design section 2 freezes):

  1. `import os` is added (archiving needs it).
  2. After the per-G print inside the sequence loop, a block
     evaluates sol.sol on a dense grid (spacing 0.002, the FL-211
     read density) and saves (r, f, fp, m, nu_phys) + the rung's
     scalars to profiles/step9_G{G:.7f}.npz. The 7-decimal name is
     REQUIRED here (FL-267 used .4f): the headline rung
     G* = 0.0056214 would collide with G = 0.0056 at 4 decimals.
  3. The continuation sequence tuple is FL-267's full tuple with
     the headline rung 0.0056214 inserted in ascending order
     between 0.0056 and 0.0057 (design section 2). No equation,
     tolerance, mesh cap, box, boundary condition, or diagnostic
     is altered; the original's own scalar diagnostics are
     computed on its original 8001-point grid, before and
     independently of the archive evaluation, so the
     regeneration's printed table is the original solver's table.

Assertions pin every anchor so a silent source drift fails the
build.
"""
import pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / 'step9_gravity.py'
DST = pathlib.Path(__file__).resolve().parent / 'step9_gravity_arch.py'

text = SRC.read_text()

# --- patch 1: import os ---
anchor_imp = 'import numpy as np\n'
assert text.count(anchor_imp) == 1
text = text.replace(anchor_imp, 'import os\nimport numpy as np\n', 1)

# --- patch 2: archive block after the per-G print (FL-253 verbatim,
#     filename precision .7f per the FL-294 driver) ---
anchor_print = 'f"f(0)={f[0]:.4f} residual~{sol.rms_residuals.max():.1e}", flush=True)\n'
assert text.count(anchor_print) == 1
archive = anchor_print + '''    # --- FL-294 archiving (added; no solver content changed) ---
    xs_d = np.linspace(0, RMAX, 20001)
    f_d, fp_d, mm_d, nu_d = sol.sol(xs_d)
    os.makedirs('profiles', exist_ok=True)
    np.savez_compressed(
        f'profiles/step9_G{G:.7f}.npz',
        r=xs_d, f=f_d, fp=fp_d, m=mm_d, nu_phys=nu_d - float(nu_d[-1]),
        scalars=np.array([G, w_sol, w_phys, nu_inf, M, E, Q,
                          E / Q, Rrms, r99, C, float(f[0]),
                          float(sol.rms_residuals.max())]))
'''
text = text.replace(anchor_print, archive, 1)

# --- patch 3: extend the continuation sequence (design section 2:
#     FL-267's full tuple + headline rung inserted ascending) ---
anchor_seq = 'for G in (0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.0075, 0.01):\n'
assert text.count(anchor_seq) == 1
new_seq = ('for G in (0.0, 0.0005, 0.001, 0.002, 0.003, 0.005, 0.0055, '
           '0.0056, 0.0056214, 0.0057, 0.0058, 0.0059, 0.006, 0.0065, '
           '0.007, 0.0075, 0.01):\n')
text = text.replace(anchor_seq, new_seq, 1)

DST.write_text(text)
print(f'wrote {DST} ({len(text)} bytes) from {SRC} ({len(SRC.read_text())} bytes)')
