"""FL-376 — profile-construction agreement (DESIGN-fl376-construction-
agreement-2026-11-20.md, frozen-proposed). Constructions A4reg
(extended solve on [0,45]) and B4 (frozen spline, zero for r>20),
both from the judged Amendment-4 machinery (kaggle-14131-check/
validate14131_amd4.py), UNMODIFIED solvers. Grid: omega in
{0.85,0.90,0.95} x L=15 x dx in {0.30,0.15}. Reads per cell: E per
construction (isolated centred lump, production densities), core
(rr<=20) / tail (rr>20) split. NO pair ratio is computed here —
this is the construction-spread companion only.

Energy is summed slab-by-slab in z with a 2-row halo, replicating
phaseB2_bssn.d() exactly (np.gradient edge_order=2 base, 4th-order
centred overwrite on [2:-2]); for a flat state production rho is
Pi2 + |grad phi1|^2 + V(phi1^2), eden = rho*dx^3 (chi=1). The
dx=0.30 cells are cross-checked against validate14131_amd4's own
total_energy (full production path) before any dx=0.15 cell runs;
a mismatch > 1e-9 relative fails the build closed.

Checkpointing: fl376_numbers.json via temp file + rename after
every cell; recorded cells are skipped on re-run.
Usage: ../venv/bin/python fl376_compute.py [validate|run|all]
"""
import gc
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
AMD4_DIR = os.path.join(HERE, "..", "kaggle-14131-check")
sys.path.insert(0, AMD4_DIR)

# Environment compat shim (harness only; judged files untouched):
# venv scipy 1.14 removed simpson(y, x) positional-x, which the
# frozen branch_scan solver uses. Wrap it back before the judged
# machinery imports it. Numerically identical (same function).
import scipy.integrate as _si  # noqa: E402
_orig_simpson = _si.simpson
def _simpson_compat(y, x=None, *a, **k):  # noqa: E402
    return _orig_simpson(y, x=x, *a, **k)
_si.simpson = _simpson_compat

import validate14131_amd4 as A4  # noqa: E402  (judged machinery, read-only)

L = 15.0
OMEGAS = (0.85, 0.90, 0.95)
DXS = (0.30, 0.15)
MODES = ("A4reg", "B4")
BAR = 5e-5
OUT = os.path.join(HERE, "fl376_numbers.json")
SLAB = 16  # z-rows per chunk (kept rows)


def load():
    if os.path.exists(OUT):
        with open(OUT) as fh:
            return json.load(fh)
    return {"design": "DESIGN-fl376-construction-agreement-2026-11-20.md",
            "cells": {}}


def save(res):
    tmp = OUT + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(res, fh, indent=1)
    os.replace(tmp, OUT)


def d_axis(arr, axis, dx):
    """phaseB2_bssn.d() non-periodic branch, verbatim."""
    out = np.gradient(arr, dx, axis=axis, edge_order=2)
    sl = [slice(None)] * 3
    sl[axis] = slice(2, -2)
    def take(k):
        s = [slice(None)] * 3
        s[axis] = slice(2 + k, arr.shape[axis] - 2 + k)
        return arr[tuple(s)]
    out[tuple(sl)] = (-take(2) + 8 * take(1) - 8 * take(-1)
                      + take(-2)) / (12 * dx)
    return out


def profile_spline(omega, mode):
    if mode == "A4reg":
        return A4.lump_profile_ext(omega)
    return A4.lump_profile(omega)


def cell_energy(omega, dx, mode):
    """E, E_core (rr<=20), E_tail (rr>20) for one centred lump."""
    fs, w = profile_spline(omega, mode)
    N = int(round(2 * L / dx)) + 1
    ax = np.linspace(-L, L, N)
    X2 = ax ** 2
    E = E_core = E_tail = 0.0
    for z0 in range(0, N, SLAB):
        z1 = min(N, z0 + SLAB)
        h0 = max(0, z0 - 2)
        h1 = min(N, z1 + 2)
        zz = ax[h0:h1]
        rr = np.sqrt(X2[None, None, :] + X2[None, :, None]
                     + (zz ** 2)[:, None, None])
        fb = fs(np.clip(rr, 0, 40))
        if mode == "B4":
            fb = np.where(rr <= 20.0, fb, 0.0)
        grad2 = np.zeros_like(fb)
        for axis in range(3):
            g = d_axis(fb, axis, dx)
            grad2 += g * g
            del g
        s = fb * fb
        rho = (w * fb) ** 2 + grad2 + (s - s ** 2 + 0.5 * s ** 3)
        eden = rho * dx ** 3
        keep = slice(z0 - h0, z1 - h0)
        ek = eden[keep]
        rk = rr[keep]
        E += float(ek.sum())
        E_core += float(ek[rk <= 20.0].sum())
        E_tail += float(ek[rk > 20.0].sum())
        del rr, fb, grad2, s, rho, eden, ek, rk
        gc.collect()
    return E, E_core, E_tail


def validate(res):
    """dx=0.30 slab sums vs the Amendment-4 full production path."""
    checks = []
    for w in OMEGAS:
        for mode in MODES:
            E_slab, _, _ = cell_energy(w, 0.30, mode)
            E_prod = A4.total_energy([(w, 0.0)], L, mode)
            rel = abs(E_slab - E_prod) / E_prod
            checks.append({"omega": w, "mode": mode, "E_slab": E_slab,
                           "E_production": E_prod, "rel_diff": rel,
                           "pass": bool(rel <= 1e-9)})
            print(f"validate w={w} {mode}: slab={E_slab:.10f} "
                  f"prod={E_prod:.10f} rel={rel:.3e}", flush=True)
    res["validation_vs_amd4_production"] = checks
    save(res)
    if not all(c["pass"] for c in checks):
        raise SystemExit("VALIDATION FAILED — build fails closed")
    print("validation PASS", flush=True)


def run(res):
    for dx in DXS:
        for w in OMEGAS:
            vals = {}
            for mode in MODES:
                key = f"dx={dx} w={w} {mode}"
                if key in res["cells"]:
                    vals[mode] = res["cells"][key]
                    continue
                t = time.time()
                E, Ec, Et = cell_energy(w, dx, mode)
                vals[mode] = {"E": E, "E_core_rr_le_20": Ec,
                              "E_tail_rr_gt_20": Et,
                              "seconds": round(time.time() - t, 2)}
                res["cells"][key] = vals[mode]
                save(res)
                print(f"{key}: E={E:.10f} core={Ec:.10f} "
                      f"tail={Et:.6e}", flush=True)
            a, b = vals["A4reg"]["E"], vals["B4"]["E"]
            spread = abs(a - b) / (0.5 * (a + b))
            skey = f"dx={dx} w={w} spread"
            res["cells"][skey] = {
                "spread_rel_A4reg_vs_B4": spread, "bar": BAR,
                "agreement_within_bar": bool(spread <= BAR)}
            save(res)
            print(f"{skey}: {spread:.6e} agree={spread <= BAR}",
                  flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    res = load()
    if mode in ("validate", "all"):
        if "validation_vs_amd4_production" not in res:
            validate(res)
        else:
            print("validation already recorded, skipped", flush=True)
    if mode in ("run", "all"):
        run(res)
    print("done", flush=True)
