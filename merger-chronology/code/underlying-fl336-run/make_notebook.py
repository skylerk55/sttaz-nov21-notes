#!/usr/bin/env python3
"""Build fl336-kaggle.ipynb -- FL-336 (leg-E longer-T run:
FL-323 configuration to T=180, FL-335's licensed windowed
read on the post-merger window). Pattern per
fl323-build/make_notebook.py: payloads base64-embedded,
sha256-asserted at staging. Numba comes from the attached
run9conv-wheels-cp313 dataset (cp313 wheels, installed in
the staging cell -- the wheels route). Kernel source < 1 MB;
Internet OFF. Launch config: attach dataset
skykerkrieger/run9conv-wheels-cp313.
"""
import base64, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PAYLOADS = ["t3same_omega_field336_ckpt.py", "phaseB2_bssn.py",
            "phaseB2nbopt_bssn.py", "phaseB2_matter_reduction.py",
            "p16field_classifier.py", "fl336_analyze.py",
            "fl323_analyze.py", "grid_contract.py"]


def b64(rel):
    with open(os.path.join(HERE, rel), "rb") as fh:
        raw = fh.read()
    return hashlib.sha256(raw).hexdigest(), base64.b64encode(raw).decode()


setup_lines = [
    "import base64, glob, hashlib, os, shutil, subprocess, sys",
    "PKG = os.path.join(os.getcwd(), 'fl336')",
    "os.makedirs(PKG, exist_ok=True)",
    "# numba via the wheels dataset (offline route)",
    "try:",
    "    import numba",
    "    print('numba already present:', numba.__version__)",
    "except Exception:",
    "    whls = sorted(glob.glob('/kaggle/input/**/numba-0.68.0-cp313-*.whl', recursive=True))",
    "    llv = sorted(glob.glob('/kaggle/input/**/llvmlite-0.50.0-cp313-*.whl', recursive=True))",
    "    assert whls and llv, 'numba wheels not found under /kaggle/input'",
    "    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--no-index', llv[0], whls[0]])",
    "    import numba",
    "    print('numba installed from wheels dataset:', numba.__version__)",
    "PAYLOADS = {",
]
for rel in PAYLOADS:
    sha, enc = b64(rel)
    setup_lines.append(f"    {rel!r}: ({sha!r}, {enc!r}),")
setup_lines += [
    "}",
    "for rel, (sha, enc) in PAYLOADS.items():",
    "    raw = base64.b64decode(enc)",
    "    assert hashlib.sha256(raw).hexdigest() == sha, rel",
    "    with open(os.path.join(PKG, rel), 'wb') as fh:",
    "        fh.write(raw)",
    "print('STAGING OK:', len(PAYLOADS), 'payloads sha-verified in', PKG)",
    "# shim: the driver reads phaseB2_matter_reduction.py via a",
    "# hard-coded home-VM path (validated copy, NOT modified).",
    "_SHIM_DIR = '/home/hatch/workspace/research/sttaz-v2'",
    "try:",
    "    os.makedirs(_SHIM_DIR, exist_ok=True)",
    "    _dst = os.path.join(_SHIM_DIR, 'phaseB2_matter_reduction.py')",
    "    if os.path.exists(_dst): os.remove(_dst)",
    "    shutil.copyfile(os.path.join(PKG, 'phaseB2_matter_reduction.py'), _dst)",
    "    print('shim: staged phaseB2_matter_reduction.py at', _dst)",
    "except Exception as e:",
    "    print('shim FAILED:', repr(e), '-- GATE will fail closed')",
]
setup_src = "\n".join(setup_lines) + "\n"

contract_src = (
    "import subprocess, sys, os\n"
    "PKG = os.path.join(os.getcwd(), 'fl336')\n"
    "# GRID CONTRACT (DESIGN-fl336 s4.4, FL-140 build gate):\n"
    "# the driver's own target function vs the analyser's\n"
    "# expected_times at T=180 (63 labels) + firing simulation\n"
    "# + driver-format parse smoke. Fail-closed: no\n"
    "# FL336 CONTRACT: PASS, no run.\n"
    "r = subprocess.run([sys.executable, 'grid_contract.py'], cwd=PKG,\n"
    "                   capture_output=True, text=True)\n"
    "print(r.stdout)\n"
    "print(r.stderr[-2000:] if r.stderr else '', file=sys.stderr)\n"
    "assert r.returncode == 0 and 'FL336 CONTRACT: PASS' in r.stdout, 'GRID CONTRACT FAILED -- run does not start'\n"
)

gate_src = (
    "import re, subprocess, sys, os\n"
    "import numpy as np\n"
    "PKG = os.path.join(os.getcwd(), 'fl336')\n"
    "DRV = 't3same_omega_field336_ckpt.py'\n"
    "# GATE (DESIGN-fl336 s7, fail-closed): build-only T=0\n"
    "# reproduction of the four freeze builds, parent bar 0.5:\n"
    "# single E=336.7905; same-sign d=7 pair E=798.9913;\n"
    "# omega=0.80 single E=997.7828; omega=0.80 pair E=3907.2811.\n"
    "# Plus C2CSLICE validation on the gate prints: (a) exactly\n"
    "# 101 re + 101 im values; (b) modulus faithfulness vs the\n"
    "# driver's own |phi| (BUILD-ONLY max|phi| within 5e-4; full-\n"
    "# slice vs C2SLICE where printed).\n"
    "BUILDS = [\n"
    "    (['0','0','0.30','0'], 336.7905, 'single default'),\n"
    "    (['0','7','0.30','0'], 798.9913, 'pair default'),\n"
    "    (['0','0','0.30','0','2.5','15','1.0564'], 997.7828, 'single omega=0.80'),\n"
    "    (['0','7','0.30','0','2.5','15','1.0564'], 3907.2811, 'pair omega=0.80'),\n"
    "]\n"
    "for args, want, name in BUILDS:\n"
    "    r = subprocess.run([sys.executable, DRV] + args, cwd=PKG,\n"
    "                       capture_output=True, text=True)\n"
    "    print(r.stdout)\n"
    "    assert r.returncode == 0, f'gate build {name} failed'\n"
    "    m = re.search(r'T3D BUILD-ONLY t=0: Q=[0-9.]+ E=([0-9.]+)', r.stdout)\n"
    "    assert m, f'BUILD-ONLY line missing for {name}'\n"
    "    got = float(m.group(1))\n"
    "    assert abs(got - want) <= 0.5, f'GATE FAIL {name}: E {got} vs {want}'\n"
    "    print(f'GATE BUILD PASS {name}: E={got:.4f} vs {want} (bar 0.5)')\n"
    "    cs = re.findall(r'C2CSLICE t=[0-9.]+ axis=z x=0 y=0 re=(.*?) im=(.*)', r.stdout)\n"
    "    assert cs, f'C2CSLICE missing for {name} -- DIAGNOSTIC VOID'\n"
    "    mm = re.search(r'T3D BUILD-ONLY t=0: .* max\\|phi\\|=([0-9.]+)', r.stdout)\n"
    "    for re_s, im_s in cs:\n"
    "        rev = np.array([float(x) for x in re_s.split()])\n"
    "        imv = np.array([float(x) for x in im_s.split()])\n"
    "        assert len(rev) == 101 and len(imv) == 101, f'C2CSLICE length != 101 for {name} -- DIAGNOSTIC VOID'\n"
    "        if mm:\n"
    "            dev = abs(float(np.max(np.hypot(rev, imv))) - float(mm.group(1)))\n"
    "            assert dev <= 5e-4 + 5e-5, f'C2CSLICE max-modulus deviation {dev} for {name} -- DIAGNOSTIC VOID'\n"
    "    sl = re.findall(r'C2SLICE t=[0-9.]+ axis=z x=0 y=0 vals=(.*)', r.stdout)\n"
    "    for sline, (re_s, im_s) in zip(sl, cs):\n"
    "        amp = np.array([float(x) for x in sline.split()])\n"
    "        rev = np.array([float(x) for x in re_s.split()])\n"
    "        imv = np.array([float(x) for x in im_s.split()])\n"
    "        dev = float(np.max(np.abs(np.hypot(rev, imv) - amp))) if len(amp) == 101 else 9.9\n"
    "        assert dev <= 5e-4, f'C2CSLICE faithfulness deviation {dev} for {name} -- DIAGNOSTIC VOID'\n"
    "    print(f'C2CSLICE VALIDATION PASS {name}: 101+101 values, modulus faithful <= 5e-4')\n"
    "print('FL336 GATE: PASS')\n"
)

run_src = (
    "import subprocess, sys, os\n"
    "PKG = os.path.join(os.getcwd(), 'fl336')\n"
    "out = open(os.path.join(PKG, 'fl336_output.txt'), 'w')\n"
    "# Registered run (DESIGN-fl336 s3, FL-323 config with T\n"
    "# extended 150 -> 180 and nothing else changed): G=0 d=7\n"
    "# dx=0.30 T=180, coarse cadence 10, L=15, F0=1.0564\n"
    "# (omega=0.80), fine cadence 2 from win_start=70. Prints\n"
    "# fire on the exact target schedule (driver s3).\n"
    "# Checkpointed (step 50). Judged on completion under\n"
    "# FL-335's frozen grammar on SEG-F' [150,180] by\n"
    "# fl336_analyze.py (licensed pre-launch, GATE-FL336.md).\n"
    "r = subprocess.run([sys.executable, 't3same_omega_field336_ckpt.py',\n"
    "                    '0', '7', '0.30', '180', '10', '15', '1.0564', '2', '70'],\n"
    "                   cwd=PKG, stdout=out, stderr=subprocess.STDOUT)\n"
    "out.close()\n"
    "print('driver exit', r.returncode)\n"
    "assert r.returncode == 0, 'FL336 driver failed - see fl336_output.txt'\n"
    "print('RUN DONE (FL336) - fl336_output.txt retained')\n"
)

tail_src = (
    "import subprocess, sys, os\n"
    "PKG = os.path.join(os.getcwd(), 'fl336')\n"
    "lines = open(os.path.join(PKG, 'fl336_output.txt')).read().splitlines()\n"
    "print(f'fl336 output: {len(lines)} lines')\n"
    "for ln in lines:\n"
    "    if ln.startswith('PROGRESS') or 'FINAL' in ln:\n"
    "        print(ln)\n"
    "r = subprocess.run([sys.executable, 'fl336_analyze.py', 'fl336_output.txt'],\n"
    "                   cwd=PKG, capture_output=True, text=True)\n"
    "print(r.stdout)\n"
    "print(r.stderr[-2000:] if r.stderr else '', file=sys.stderr)\n"
)

nb = {
    "nbformat": 4, "nbformat_minor": 5,
    "metadata": {"kernelspec": {"display_name": "Python 3",
                                "language": "python",
                                "name": "python3"},
                 "language_info": {"name": "python"}},
    "cells": [
        {"cell_type": "markdown", "metadata": {},
         "source": ["# FL-336 — leg-E longer-T run: same configuration to T=180, post-merger classification window [150,180]\n",
                    "Design: DESIGN-fl336-leg-e-longer-t-2026-11-12.md (FROZEN incl. Amendment A1, QC PASS; approved by Skyler Nov 12, 2026 ~20:52 CST — \"I would like to do both of those tests\" — follow-up (i) of VB-R90 / FL-335 UNCLEAR; no automatic kill/park condition). ",
                    "Same build as FL-323 / FL-299 / FL-270 / FL-066 / P-16-FIELD leg E (omega=0.80 same-sign pair, d=7, dx=0.30, L=15), ONLY T extended 150 -> 180; driver changes vs FL-299 are prints/scheduling only (target scheduler, exact labels 0,10,...,60,70,72,...,180 — 63 prints). ",
                    "Contract cell machine-checks the runner/analyser grid (DESIGN s4.4) before the gate cell; gate cell reproduces the four parent freeze builds (bar 0.5) and validates C2CSLICE (101+101 values, modulus faithful <= 5e-4) before the run cell. ",
                    "The read is FL-335's licensed windowed machinery with the segment table re-pointed (SEG-W' [120,150), SEG-F' [150,180]); bars carried verbatim from FL-335; the analyser was re-licensed pre-launch on this schedule (X1-X9b + X10 late-merger + X11 still-separated; record in GATE-FL336.md). ",
                    "Build record: fl336-build/BUILD-FL336.md; gate: fl336-build/GATE-FL336.md."]},
        {"cell_type": "code", "metadata": {}, "execution_count": None,
         "outputs": [], "source": setup_src.splitlines(keepends=True)},
        {"cell_type": "code", "metadata": {}, "execution_count": None,
         "outputs": [], "source": contract_src.splitlines(keepends=True)},
        {"cell_type": "code", "metadata": {}, "execution_count": None,
         "outputs": [], "source": gate_src.splitlines(keepends=True)},
        {"cell_type": "code", "metadata": {}, "execution_count": None,
         "outputs": [], "source": run_src.splitlines(keepends=True)},
        {"cell_type": "code", "metadata": {}, "execution_count": None,
         "outputs": [], "source": tail_src.splitlines(keepends=True)},
    ],
}
out = os.path.join(HERE, "fl336-kaggle.ipynb")
with open(out, "w") as fh:
    json.dump(nb, fh)
print("wrote", out, os.path.getsize(out), "bytes")

req = {
    "slug": "skykerkrieger/fl336-kaggle",
    "newTitle": "fl336-kaggle",
    "text": json.dumps(nb),
    "language": "python",
    "kernelType": "notebook",
    "isPrivate": True,
    "enableGpu": False,
    "enableTpu": False,
    "enableInternet": False,
    "datasetDataSources": ["skykerkrieger/run9conv-wheels-cp313"],
    "kernelDataSources": [],
    "competitionDataSources": [],
    "modelDataSources": [],
    "categoryIds": [],
}
req_out = os.path.join(HERE, "fl336_push.req.json")
with open(req_out, "w") as fh:
    json.dump(req, fh)
print("wrote", req_out, os.path.getsize(req_out), "bytes")
