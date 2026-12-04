#!/usr/bin/env python3
"""Build fl261-shell-convergence.ipynb (FL-261 — P-32F shell-
convergence diagnostic).

V2 (Nov 16, 2026): identical to V1 except the source build-gate
sep bars are re-priced per the frozen multi-path amendment Arm A
(sep = 2*dx +- 0.01: 0.60/0.40/0.30 at dx 0.30/0.20/0.15; V1 had
no sep bar at dx=0.20 and the unsatisfiable 0.60 at dx=0.15).
No other bar, gate, leg or grammar element changes.

Parent pattern: kaggle-p32-followup/make_notebook.py (payload
base64-embedded, sha256-asserted staging, fail-closed GATE cell,
one checkpointed run cell per leg, analyzer cell).

FL-261 differences (all recorded in GATE.md):
- Payload adds fl261_analyze.py (frozen grammar) and
  p32f_analyze.py (identical copy of the parent's, for the
  analyzer's spectral functions).
- Resume predicate is a t3shed CHECKPOINT file, not a series
  file: the three already-finished legs arrive as the
  fl261-inputs dataset (series files), and the NEW legs' build
  gates must still run on the first FL-261 session. On a true
  resume session (checkpoint present) gates skip per the
  parent pattern.
- GATE cell carries the parent's three gates verbatim plus
  three new build gates for the new legs, and the dx=0.15
  memory-feasibility computation from the build's preflight
  (fl261-build/preflight/PREFLIGHT-RESULTS.txt): with the
  validated driver, dx=0.15 evolution peaks at ~33-42 GB >
  Kaggle-class RAM, so the dx=0.15 run cells execute only if
  the in-kernel computation says the actual kernel RAM admits
  them; otherwise they print the preflight determination and
  skip (fail-closed; the frozen design delegates the feasible
  rung set to this preflight).
- New run legs: ctrl20 (d=0, dx=0.20), src15/ctrl15 (dx=0.15,
  feasibility-gated). Existing legs arrive via the dataset and
  their run cells are absent (skip-as-complete by staging).
"""
import base64
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fl261-shell-convergence.ipynb")
PARENT = os.path.join(HERE, "..", "kaggle-p32-followup")

PAYLOAD = {}
for fn, src_dir in (
        ("phaseB2nbopt_t3shed_ckpt.py", PARENT),
        ("fl261_analyze.py", HERE),
        ("p32f_analyze.py", HERE),
        ("phaseB2_bssn.py", PARENT),
        ("phaseB2nbopt_bssn.py", PARENT),
        ("phaseB2_matter_reduction.py", PARENT)):
    data = open(os.path.join(src_dir, fn), "rb").read()
    PAYLOAD[fn] = (base64.b64encode(data).decode(),
                   hashlib.sha256(data).hexdigest(), len(data))

staging = '''import base64, glob, hashlib, os, shutil, sys

PAYLOAD = {
'''
for fn, (b64, h, n) in PAYLOAD.items():
    staging += f'    "{fn}": ("{b64}", "{h}"),\n'
staging += '''}

for fn, (b64, want) in PAYLOAD.items():
    raw = base64.b64decode(b64)
    got = hashlib.sha256(raw).hexdigest()
    assert got == want, f"sha256 mismatch staging {fn}: {got} != {want}"
    with open(fn, "wb") as f:
        f.write(raw)
    print(f"staged {fn}: {len(raw)} bytes, sha256 OK")

# dataset inputs: the finished FL-012 legs (fl261-inputs dataset)
# and, on resume sessions, a previous session's checkpoint /
# series files, are copied into the working directory.
for pat in ("/kaggle/input/**/*.npz",):
    for src in glob.glob(pat, recursive=True):
        dst = os.path.basename(src)
        if not os.path.exists(dst):
            shutil.copy(src, dst)
            print(f"dataset input copied: {src} -> {dst}")

try:
    with open("/proc/meminfo") as f:
        for line in f:
            if line.startswith("MemTotal"):
                print("kernel RAM:", line.strip())
except Exception as e:
    print("meminfo read failed:", repr(e))

# numba fallback guard (family pattern).
try:
    import numba  # noqa: F401
    print("numba import OK:", numba.__version__)
except Exception as e:  # pragma: no cover
    print("NUMBA IMPORT FAILED:", repr(e), "- installing pure-numpy shim")
    shim = (
        "def njit(*a, **k):\\n"
        "    if a and callable(a[0]):\\n"
        "        return a[0]\\n"
        "    def deco(f):\\n"
        "        return f\\n"
        "    return deco\\n"
        "def prange(*a, **k):\\n"
        "    return range(*a)\\n"
    )
    with open("numba.py", "w") as f:
        f.write(shim)
    print("numba shim written (pure numpy; slower but correct)")
'''

gate = r'''import os, re, subprocess, sys

DRIVER = "phaseB2nbopt_t3shed_ckpt.py"
GATE_OK = [False]
DX15_EVOLVE_OK = [False]

def _tail(txt, n=30):
    return "\n".join(txt.splitlines()[-n:])

def build_gate(tag, args, e_lo, e_hi, sep=None, sep_tol=None,
               amp=None, amp_tol=None):
    r = subprocess.run([sys.executable, DRIVER] + args + ["0"],
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    print(f"--- GATE {tag}: driver exit code {r.returncode}")
    print(_tail(out, 12))
    if r.returncode != 0:
        print(f"GATE FAIL ({tag}): driver exit {r.returncode}; "
              f"stdout/stderr tail above")
        return False
    mE = re.search(r"BUILD-ONLY t=0: Q=[\-0-9.]+ E=([\-0-9.]+)", out)
    _line = re.search(r"t=0\.0 .*", out)
    mP = re.search(r"Phi_bnd=([\-0-9.]+)", _line.group(0)) if _line else None
    mS = re.search(r"sep=([\-0-9.]+)", _line.group(0)) if _line else None
    mA = re.search(r"BUILD-ONLY t=0: .*?max\|phi\|=([\-0-9.]+)", out)
    if not (mE and mP and mS):
        print(f"GATE FAIL ({tag}): build lines not parseable")
        return False
    E, phib, sepv = float(mE.group(1)), float(mP.group(1)), float(mS.group(1))
    ok = (e_lo <= E <= e_hi) and phib == 0.0
    print(f"GATE {tag}: E={E} (bar [{e_lo}, {e_hi}]) Phi_bnd={phib} "
          f"(bar 0) sep={sepv}")
    if sep is not None:
        ok = ok and abs(sepv - sep) <= sep_tol
        print(f"GATE {tag}: sep bar {sep} +- {sep_tol}: "
              f"{'OK' if abs(sepv - sep) <= sep_tol else 'FAIL'}")
    if amp is not None:
        ampv = float(mA.group(1)) if mA else float("nan")
        ok = ok and abs(ampv - amp) <= amp_tol
        print(f"GATE {tag}: max|phi|={ampv} (bar {amp} +- {amp_tol}): "
              f"{'OK' if abs(ampv - amp) <= amp_tol else 'FAIL'}")
    print(f"GATE {tag}: {'PASS' if ok else 'FAIL'}")
    return ok

# --- dx=0.15 evolution memory feasibility (build preflight) ---
# Validated-driver array counts (code-counted at n=151 and
# verified against the local preflight, fl261-build/preflight):
# NB integrator workspace = 425 full grids (D 51 + D1b 33 +
# D2 117 + k1..k4 112 + s2/s3/s4/out 112), state = 28 grids,
# per-step copies ~56 grids, diagnostics temporaries >= 9.5 GB
# at n=201 (scaled x2.36 from the n=151 measurement). At
# dx=0.15, L=15: n = 201, one float64 grid = 64,964,808 B.
_n = int(round(2 * 15 / 0.15)) + 1
_grid = _n ** 3 * 8
_peak = 425 * _grid + 28 * _grid + 56 * _grid + int(9.5e9)
try:
    _mem = 0
    with open("/proc/meminfo") as _f:
        for _line in _f:
            if _line.startswith("MemTotal"):
                _mem = int(_line.split()[1]) * 1024
except Exception:
    _mem = 0
DX15_EVOLVE_OK[0] = bool(_mem and _peak < 0.95 * _mem)
print(f"DX15 FEASIBILITY: n={_n} grid={_grid/2**20:.1f} MiB "
      f"estimated evolution peak={_peak/2**30:.1f} GiB vs kernel "
      f"RAM={_mem/2**30:.1f} GiB -> "
      f"{'FEASIBLE' if DX15_EVOLVE_OK[0] else 'INFEASIBLE'}")
if not DX15_EVOLVE_OK[0]:
    print("DX15: dx=0.15 evolution legs will NOT run in this "
          "kernel (build preflight determination, recorded in "
          "fl261-build/GATE.md): the validated driver's peak "
          "memory exceeds Kaggle-class RAM. The dx=0.15 t=0 "
          "build gates below still run (build peak ~8-11 GB). "
          "Fail-closed: no driver modification, no grid change.")

_resume = any(f.startswith("phaseB2nbopt_t3shed_ckpt_")
              for f in os.listdir("."))
if _resume:
    GATE_OK[0] = True
    print("GATE: resume session (a t3shed checkpoint is present) "
          "- build gates were passed in the original session; "
          "skipped here per the registered pattern.")
else:
    # Parent's three gates verbatim (DESIGN-p32-followup-floor
    # s2; Amendment 1 s6), then the new legs' build gates.
    # ctrl20 band: the parent's cross-resolution construction
    # (measured E = 336.7931 locally at preflight, inside).
    # dx=0.15 source band: the parent's dx=0.20 cross-resolution
    # band construction.
    # V2 (Nov 16, 2026): the source sep bars are re-priced ONLY,
    # per the frozen multi-path amendment Arm A
    # (DESIGN-fl261-multipath-amendment-2026-11-10.md, QC PASS;
    # Arm A RE-PRICED GATE PASS Nov 10): sep_bar(dx) = 2*dx
    # +- 0.01 -> 0.60 / 0.40 / 0.30 at dx 0.30 / 0.20 / 0.15.
    # V1 carried the dx=0.30 value 0.60 at dx=0.15, where the
    # t=0 tracker reads 2*dx = 0.30 — mechanically unsatisfiable
    # (V1 GATE FAIL, GATE.md harvest). Every other bar, the
    # anchor gate and the grammar are verbatim from V1.
    ok1 = build_gate("source dx=0.30", ["0", "6", "0.30"],
                     678.270, 678.470, sep=0.60, sep_tol=0.01,
                     amp=1.5753, amp_tol=0.01)
    ok2 = build_gate("source dx=0.20", ["0", "6", "0.20"],
                     677.77, 678.97, sep=0.40, sep_tol=0.01,
                     amp=1.5753, amp_tol=0.02)
    ok3 = build_gate("control dx=0.30", ["0", "0", "0.30"],
                     336.19, 337.39)
    ok4 = build_gate("control dx=0.20", ["0", "0", "0.20"],
                     336.19, 337.39)
    ok5 = build_gate("source dx=0.15 (build only)", ["0", "6", "0.15"],
                     677.77, 678.97, sep=0.30, sep_tol=0.01,
                     amp=1.5753, amp_tol=0.02)
    ok6 = build_gate("control dx=0.15 (build only)", ["0", "0", "0.15"],
                     336.19, 337.39)
    GATE_OK[0] = bool(ok1 and ok2 and ok3 and ok4 and ok5 and ok6)
    print("GATE:", "PASS - all six build gates" if GATE_OK[0]
          else "FAIL - main run cells will not execute")
'''

RUN_TMPL = r'''import os, subprocess, sys, time

DRIVER = "phaseB2nbopt_t3shed_ckpt.py"
ARGS = __ARGS__
LOG = "__LOG__"
TAG = "__TAG__"
SERIES = "__SERIES__"
NEED_FEAS = __FEAS__

_done = False
if os.path.exists(SERIES):
    try:
        import numpy as _np
        _done = bool(_np.load(SERIES)["complete"])
    except Exception:
        _done = False
if not GATE_OK[0]:
    print(f"{TAG}: SKIPPED - GATE did not pass in this session.")
elif _done:
    print(f"{TAG}: SKIPPED - {SERIES} already complete.")
elif NEED_FEAS and not DX15_EVOLVE_OK[0]:
    print(f"{TAG}: SKIPPED - dx=0.15 evolution infeasible on "
          f"this kernel's RAM (preflight determination; see "
          f"GATE cell). Leg recorded as not run, not failed.")
else:
    t0 = time.time()
    last = [-1]
    with open(LOG, "w") as lf:
        p = subprocess.Popen([sys.executable, DRIVER] + ARGS,
                             stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True,
                             bufsize=1)
        for line in p.stdout:
            lf.write(line); lf.flush()
            s = line.strip()
            if s.startswith(("T3Dopt", "T3D BUILD", "GATE", "P32")) \
               or "FINAL" in s or "FAILED" in s or s == "DONE":
                print(s, flush=True)
            if s.startswith("t=") and "E=" in s:
                try:
                    tt = float(s.split()[0][2:])
                except Exception:
                    tt = -1
                if int(tt) // 5 > last[0]:
                    last[0] = int(tt) // 5
                    print(f"PROGRESS fl261 {TAG} t={tt:.1f}/120 "
                          f"elapsed={(time.time()-t0)/60:.1f} min",
                          flush=True)
        rc = p.wait()
    print(f"{TAG}: driver exit code {rc}; log {LOG}")
    if rc != 0:
        print(f"--- {TAG} log tail (failure diagnostics) ---")
        print("\n".join(open(LOG).read().splitlines()[-40:]))
'''

analyze = r'''import os, subprocess, sys

PATHS = ["p32_series_d6_dx030.npz", "p32_series_d0_dx030.npz",
         "p32_series_d6_dx020.npz", "p32_series_d0_dx020.npz",
         "p32_series_d6_dx015.npz", "p32_series_d0_dx015.npz"]
args = [p if os.path.exists(p) else "-" for p in PATHS]
print("FL-261 analyzer inputs:", args)
r = subprocess.run([sys.executable, "fl261_analyze.py"] + args,
                   capture_output=True, text=True)
print(r.stdout)
if r.returncode != 0:
    print("analyzer exit", r.returncode)
    print(r.stderr[-2000:])
'''

cells = []


def md(text):
    cells.append({"cell_type": "markdown", "metadata": {},
                  "source": text.splitlines(True)})


def code(text):
    cells.append({"cell_type": "code", "execution_count": None,
                  "metadata": {}, "outputs": [],
                  "source": text.splitlines(True)})


md("# FL-261 — P-32F shell-convergence diagnostic\n"
   "\n"
   "Frozen design (master flush list FL-261, Nov 7, 2026): "
   "repeat FL-012's shell-band read (r = 8/10/12, declared band "
   "omega = 0.85 +- 10%, analysis window t in [20, 120]) across "
   "the resolution ladder. ANCHOR GATE: the dx = 0.30 source "
   "band fractions must reproduce FL-012's printed 0.5636 / "
   "0.4074 within +-0.01, else VOID (BUILD). Grammar (frozen): "
   "CONVERGES (finest-rung spread <= 0.10 and non-increasing "
   "across the ladder) / PERSISTS (finest spread > 0.10) / "
   "MIXED. The design delegates the finest feasible rung set "
   "to the build's memory preflight: dx = 0.15 evolution with "
   "the validated driver peaks at ~33-42 GB (preflight, "
   "fl261-build/preflight) and is INFEASIBLE on Kaggle-class "
   "RAM, so the judged ladder is {0.30, 0.20} with dx = 0.15 "
   "build gates run and its evolution legs feasibility-gated "
   "in-kernel (they run only if the GATE cell's computation "
   "against the kernel's actual RAM admits them). Legs: "
   "source d = 6 + control d = 0 at dx = 0.30 (already run, "
   "arrive via the fl261-inputs dataset), source dx = 0.20 "
   "(dataset), control dx = 0.20 (new, this kernel), dx = 0.15 "
   "pair (feasibility-gated). Between sessions, save the "
   "working directory's .npz files as the checkpoint dataset "
   "and attach on the next version.\n"
   "\n"
   "V2 (Nov 16, 2026): successor to V1 (GATE FAIL Nov 7, 2026 on "
   "a gate-pricing defect only). The source build-gate sep bars "
   "are re-priced per the frozen multi-path amendment Arm A "
   "(sep = 2*dx +- 0.01: 0.60 / 0.40 / 0.30 at dx 0.30 / 0.20 / "
   "0.15); every other bar, the anchor gate and the grammar are "
   "verbatim from V1.\n")
code(staging)
code(gate)
for tag, args, log, series, feas in (
        ("ctrl20", ["0", "0", "0.20", "120", "2.5", "15"],
         "tc_fl261_ctrl20_output.txt", "p32_series_d0_dx020.npz",
         "False"),
        ("src15", ["0", "6", "0.15", "120", "2.5", "15"],
         "tc_fl261_src15_output.txt", "p32_series_d6_dx015.npz",
         "True"),
        ("ctrl15", ["0", "0", "0.15", "120", "2.5", "15"],
         "tc_fl261_ctrl15_output.txt", "p32_series_d0_dx015.npz",
         "True")):
    code(RUN_TMPL.replace("__ARGS__", repr(args)).replace("__LOG__", log)
         .replace("__TAG__", tag).replace("__SERIES__", series)
         .replace("__FEAS__", feas))
code(analyze)

nb = {"cells": cells,
      "metadata": {"kernelspec": {"display_name": "Python 3",
                                  "language": "python",
                                  "name": "python3"},
                   "language_info": {"name": "python",
                                     "version": "3.13"}},
      "nbformat": 4, "nbformat_minor": 5}
with open(OUT, "w") as f:
    json.dump(nb, f, indent=1)
print(f"notebook written: {OUT} ({os.path.getsize(OUT)} bytes)")
