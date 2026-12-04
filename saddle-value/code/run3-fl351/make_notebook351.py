"""Generate fl351-kaggle.ipynb (FL-337 pattern)."""
import base64, hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
PAYLOADS = ['phaseB2_bssn.py', 'phaseB2nbopt_bssn.py', 'phaseB2_matter_reduction.py', 'p16field_classifier.py', 'fl323_analyze.py', 'fl335_analyze.py', 'fl335_bars.json', 'grid_contract.py', 'dryrun_gate.py', 't3same_omega_field351_ckpt.py', 'fl337_dphi.py', 'fl335_analyze.py', 'fl351_bars.json']
cells = []
def md(t): cells.append({"cell_type": "markdown", "metadata": {}, "source": [t]})
def code(lines): cells.append({"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": lines})
md("# FL-351 -- detuning scan / Arnold tongue, control rung (dOmega=0)")
stage = ["import base64, glob, hashlib, os, shutil, subprocess, sys\n", "PKG = os.path.join(os.getcwd(), 'fl351')\n", "os.makedirs(PKG, exist_ok=True)\n", "# numba via the wheels dataset (offline route) -- FL-337 pattern\n", "try:\n", "    import numba\n", "    print('numba already present:', numba.__version__)\n", "except Exception:\n", "    whls = sorted(glob.glob('/kaggle/input/**/numba-0.68.0-cp313-*.whl', recursive=True))\n", "    llv = sorted(glob.glob('/kaggle/input/**/llvmlite-0.50.0-cp313-*.whl', recursive=True))\n", "    assert whls and llv, 'numba wheels not found under /kaggle/input'\n", "    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--no-index', llv[0], whls[0]])\n", "    import numba\n", "    print('numba installed from wheels dataset:', numba.__version__)\n", "PAYLOADS = {\n"]
for rel in PAYLOADS:
    raw = open(os.path.join(HERE, rel), "rb").read()
    stage.append(f"    {rel!r}: ({hashlib.sha256(raw).hexdigest()!r}, {base64.b64encode(raw).decode()!r}),\n")
stage += ["}\n", "for rel, (sha, enc) in PAYLOADS.items():\n", "    raw = base64.b64decode(enc)\n", "    assert hashlib.sha256(raw).hexdigest() == sha, rel\n", "    open(os.path.join(PKG, rel), 'wb').write(raw)\n", "print('STAGING OK:', len(PAYLOADS), 'payloads sha-verified')\n", "# shim: the driver reads phaseB2_matter_reduction.py via a hard-coded home-VM path (validated copy, NOT modified) -- FL-337 pattern, restored Nov 20, 2026 (V1/V2 gate failures)\n", "_SHIM_DIR = '/home/hatch/workspace/research/sttaz-v2'\n", "try:\n", "    os.makedirs(_SHIM_DIR, exist_ok=True)\n", "    _dst = os.path.join(_SHIM_DIR, 'phaseB2_matter_reduction.py')\n", "    if os.path.exists(_dst): os.remove(_dst)\n", "    shutil.copyfile(os.path.join(PKG, 'phaseB2_matter_reduction.py'), _dst)\n", "    print('shim: staged phaseB2_matter_reduction.py at', _dst)\n", "except Exception as e:\n", "    print('shim FAILED:', repr(e), '-- GATE will fail closed')\n"]
code(stage)
code(["import subprocess, sys, os\n", "PKG = os.path.join(os.getcwd(), 'fl351')\n", "r = subprocess.run([sys.executable, 'grid_contract.py'], cwd=PKG, capture_output=True, text=True)\n", "print(r.stdout[-2000:]); print(r.stderr[-500:])\n", "assert 'CONTRACT: PASS' in r.stdout or r.returncode == 0, 'GRID CONTRACT FAILED'\n", "print('FL351 CONTRACT DONE')\n"])
code(["import subprocess, sys, os\n", "PKG = os.path.join(os.getcwd(), 'fl351')\n", "r = subprocess.run([sys.executable, 't3same_omega_field351_ckpt.py'] + '0 7 0.30 0 10 15 1.0564 2 70 0.0 1.0564'.split(), cwd=PKG, capture_output=True, text=True)\n", "print(r.stdout[-3000:]); print(r.stderr[-500:])\n", "assert 'DONE' in r.stdout, 'FL351 GATE FAILED -- run does not start'\n", "print('FL351 GATE: PASS')\n"])
code(["import subprocess, sys, os\n", "PKG = os.path.join(os.getcwd(), 'fl351')\n", "out = open(os.path.join(PKG, 'fl351_output.txt'), 'w')\n", "r = subprocess.run([sys.executable, 't3same_omega_field351_ckpt.py'] + '0 7 0.30 150 10 15 1.0564 2 70 0.0 1.0564'.split(), cwd=PKG, stdout=out, stderr=subprocess.STDOUT)\n", "out.close()\n", "assert r.returncode == 0, 'FL351 driver failed'\n", "print('RUN DONE (FL351)')\n"])
tail = ["import subprocess, sys, os\n", "PKG = os.path.join(os.getcwd(), 'fl351')\n", "for tool in ['fl337_dphi.py', 'fl335_analyze.py']:\n", "    r = subprocess.run([sys.executable, tool, 'fl351_output.txt'], cwd=PKG, capture_output=True, text=True)\n", "    print(tool, r.stdout[-1500:], r.stderr[-300:])\n"]
code(tail)
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3.12"}}, "nbformat": 4, "nbformat_minor": 4}
out = os.path.join(HERE, "fl351-kaggle.ipynb")
json.dump(nb, open(out, "w"), indent=1)
req = {"id": "skykerkrieger/fl351-kaggle", "title": "fl351-kaggle", "code_file": out, "language": "python", "kernel_type": "notebook", "is_private": True, "enable_gpu": False, "enable_tpu": False, "enable_internet": False, "dataset_sources": ["skykerkrieger/run9conv-wheels-cp313"], "competition_sources": [], "kernel_sources": []}
json.dump(req, open(os.path.join(HERE, "fl351_push.req.json"), "w"), indent=1)
print("wrote", out)
