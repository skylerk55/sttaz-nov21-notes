"""Local validation for the 1.4131 check package — G-14131-2
synthetic known-answer census tests (DESIGN-14131-check.md s6.2,
as amended by DESIGN-14131-check-AMENDMENT-1.md Provisions 1-2:
basin-energy pricing, Provision 2 gate pairs; and by
DESIGN-14131-check-AMENDMENT-2.md: the (b) superposition
separation is d*=18, selected by the registered overlap scan
of Amendment 2 s4 — see overlap_scan_results.json).
(G-14131-1, the production-driver E=336.7905 build, is run
separately through t3same_opp1_ckpt.py build-only, the production
driver path itself.)

(a) one relaxed lump alone -> exactly one survivor, no ratio;
(b) two relaxed lumps superposed at d*=18 (Amendment 2),
    energies from the frozen statics family record
    (branch_scan/branch_scan_data.csv, the record behind
    DESIGN-lump-identity.md s4). Gate pairs per Amendment 1
    Provision 2: omega=0.85 + omega=0.90
    (R_record=1.9735539466284515) and omega=0.90 + omega=0.95
    (R_record=1.4650479676359276). Bar UNCHANGED: recovered R
    within 0.1% of R_record for BOTH pairs, under Amendment 1
    Provision 1 basin pricing. The omega=0.80 + omega=0.90 pair
    is excluded by name (Amendment 1 s4: at d=10 it forms one
    connected core, so it tests core resolution, not ratio
    pricing); it is still evaluated once, at d=10 as in both
    prior records, and recorded descriptively, outside the gate.
(c) the P-33 recorded condensate endpoint -> no survivor. The
    endpoint field on disk is p33-build/relax_out/
    conj_d7_path1_fields.npz (A, B on the n=101, dx=0.30, L=15
    grid); the production state is rebuilt with P-33's own
    recorded construction (p33-build/relax_free.py build_state:
    conj pair, phi1=A+B, phi2=0, Pi1=0, Pi2=w*(A-B),
    w=0.8501494096539819, flat metric).

Writes validation_results.json beside this file. Exit code 0 only
if every sub-test that ran passed; sub-test (c) records OWED with
the exact missing input if its field file is absent.
"""
import json
import os
import sys

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_bvp
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from census14131 import endpoint_census  # noqa: E402

_src = open(os.path.join(HERE, "phaseB2_matter_reduction.py")).read()
exec(_src[_src.index("def V_of"): _src.index("def solve_chain")])

DX = 0.30
L = 15.0
N = int(round(2 * L / DX)) + 1
ax = np.linspace(-L, L, N)
X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij")
R = np.sqrt(X ** 2 + Y ** 2 + Z ** 2)

# Frozen statics family record: read from the record itself
# (../branch_scan/branch_scan_data.csv, the file behind
# DESIGN-lump-identity.md s4). The gate pairs used in (b) are
# named in the module docstring (Amendment 1 Provision 2):
# omega=0.85 + omega=0.90 and omega=0.90 + omega=0.95.
import csv as _csv

FAMILY = {}
with open(os.path.join(HERE, "..", "branch_scan",
                       "branch_scan_data.csv")) as _fh:
    for _row in _csv.DictReader(_fh):
        if _row["status"] == "ok":
            FAMILY[round(float(_row["omega"]), 2)] = dict(
                f0=float(_row["f0"]), E=float(_row["E"]),
                Q=float(_row["Q"]))
P33_FIELDS = os.path.join(
    HERE, "..", "p33-build", "relax_out", "conj_d7_path1_fields.npz")
P33_W = 0.8501494096539819

# Amendment 2 (DESIGN-14131-check-AMENDMENT-2.md s3-s4): the
# (b) gate pairs are superposed at d*=18 — the smallest scanned
# separation (grid 10/14/18/22/26/30) whose overlap excess vs
# the frozen statics record was <= 0.02% for BOTH pairs
# (qualifying: 18, 22, 26, 30). Scan record:
# overlap_scan_results.json (scan14131_overlap.py). The gate is
# run once at this separation; a miss fails Amendment 2 closed.
D_GATE = 18


_SOLVED = {}


def _branch_scan_solver():
    """The frozen statics record's own solver (branch_scan.py
    solve_profile: omega pinned exactly, continuation-seeded) —
    imported read-only; the record's construction, not a new one."""
    import importlib.util
    path = os.path.join(HERE, "..", "branch_scan", "branch_scan.py")
    spec = importlib.util.spec_from_file_location("branch_scan", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_BS = _branch_scan_solver()


def lump_profile(omega):
    """Profile at exactly omega, by the record solver's own
    continuation from the omega=0.85 gate point in 0.01 steps."""
    if omega in _SOLVED:
        return _SOLVED[omega]
    gate = _BS.solve_profile(0.85, 20.0)
    assert abs(gate["E"] - FAMILY[0.85]["E"]) / FAMILY[0.85]["E"] < 0.001
    prev = gate["sol"]
    xx = np.linspace(0, 20.0, 8000)
    _SOLVED[0.85] = (CubicSpline(xx, gate["sol"].sol(xx)[0]), 0.85)
    if omega == 0.85:
        return _SOLVED[omega]
    step = 0.01 if omega > 0.85 else -0.01
    w_cur = 0.85
    while abs(w_cur - omega) > 1e-9:
        w_next = round(w_cur + step, 2)
        if (step > 0 and w_next > omega) or (step < 0 and w_next < omega):
            w_next = omega
        res = _BS.solve_profile(w_next, 20.0, guess_sol=prev)
        prev = res["sol"]
        _SOLVED[w_next] = (CubicSpline(xx, res["sol"].sol(xx)[0]),
                           w_next)
        w_cur = w_next
    return _SOLVED[omega]


def flat_state(phi1, phi2, Pi1, Pi2):
    one = np.ones_like(phi1)
    zer = np.zeros_like(phi1)
    arr = [one] + [one, zer, zer, one, zer, one] + [zer] + [zer] * 6 \
        + [zer] * 3 + [one] + [zer] * 3 + [zer] * 3 \
        + [phi1, phi2] + [Pi1, Pi2]
    return np.stack(arr)


def lump_state(specs):
    """specs: list of (omega, z_centre). Same-sign superposition."""
    phi1 = np.zeros_like(R)
    Pi2 = np.zeros_like(R)
    for omega, z0 in specs:
        fs, w = lump_profile(omega)
        fb = fs(np.clip(np.sqrt(X ** 2 + Y ** 2 + (Z - z0) ** 2), 0, 40))
        phi1 = phi1 + fb
        Pi2 = Pi2 + w * fb
    zer = np.zeros_like(R)
    return flat_state(phi1, zer, zer, Pi2)


def main():
    out = {}
    # (a) single relaxed lump, omega=0.85
    S = lump_state([(0.85, 0.0)])
    c = endpoint_census(S, DX)
    out["a_single_lump"] = {
        "n_survivors": c["n_survivors"], "R": c["R"],
        "survivor_Q": [s["Q_r"] for s in c["survivors"]],
        "survivor_E": [s["E_r"] for s in c["survivors"]],
        "pass": bool(c["n_survivors"] == 1 and c["R"] is None),
    }
    print("G-14131-2(a):", json.dumps(out["a_single_lump"]), flush=True)
    del S
    # (b) two lumps at d*=D_GATE — Amendment 1 Provision 2 gate
    # pairs at the Amendment 2 scan-selected separation.
    # Bar UNCHANGED: recovered R within 0.1% of the record ratio
    # for BOTH pairs, under Provision 1 basin pricing. No pair is
    # tuned; a miss on either pair fails the gate.
    def _pair_attempt(w_lo, w_hi, d):
        z = d / 2.0
        S = lump_state([(w_lo, -z), (w_hi, z)])
        c = endpoint_census(S, DX)
        del S
        R_rec = FAMILY[w_lo]["E"] / FAMILY[w_hi]["E"]
        rel = (abs(c["R"] - R_rec) / R_rec) if c["R"] is not None \
            else None
        return {
            "pair": f"omega={w_lo} (E_record={FAMILY[w_lo]['E']}) + "
                    f"omega={w_hi} (E_record={FAMILY[w_hi]['E']}), "
                    f"d={d}",
            "d": d,
            "R_record": R_rec, "R_recovered": c["R"],
            "rel_err": rel, "bar": 0.001,
            "n_survivors": c["n_survivors"],
            "survivor_Q": [s["Q_r"] for s in c["survivors"]],
            "survivor_E": [s["E_r"] for s in c["survivors"]],
            "pass": bool(c["n_survivors"] == 2 and rel is not None
                         and rel <= 0.001),
        }

    attempts = [_pair_attempt(0.85, 0.90, D_GATE),
                _pair_attempt(0.90, 0.95, D_GATE)]
    # Excluded by name (Amendment 1 s4): omega=0.80 + omega=0.90
    # forms one connected core at d=10 — evaluated once, at
    # d=10 as in both prior records, and recorded descriptively,
    # outside the gate. Its one-core / no-pair outcome is the
    # designed s3 behaviour for a merged pair, not a gate
    # failure. Amendment 2 does not revisit the exclusion.
    excluded = _pair_attempt(0.80, 0.90, 10)
    excluded["gate"] = False
    excluded["note"] = ("Excluded from G-14131-2(b) by Amendment 1 "
                         "Provision 2 / s4: one connected core at "
                         "d=10; recorded descriptively only.")
    out["b_pair_gate"] = {
        "named_pair": "Amendment 1 Provision 2 pairs at the "
                      "Amendment 2 separation d*="
                      + str(D_GATE) + ": "
                      + attempts[0]["pair"] + " ; "
                      + attempts[1]["pair"]
                      + " — BOTH must pass the 0.1% bar",
        "attempts": attempts,
        "excluded_pair_record": excluded,
        "pass": bool(all(a["pass"] for a in attempts)),
    }
    print("G-14131-2(b):", json.dumps(out["b_pair_gate"]), flush=True)
    # (c) P-33 condensate endpoint
    if not os.path.exists(P33_FIELDS):
        out["c_p33_condensate"] = {
            "status": "OWED",
            "missing_input": os.path.abspath(P33_FIELDS),
            "pass": None,
        }
        print("G-14131-2(c): OWED — missing input "
              + os.path.abspath(P33_FIELDS), flush=True)
    else:
        z = np.load(P33_FIELDS)
        A = z["A"].astype(np.float64)
        B = z["B"].astype(np.float64)
        phi1 = A + B
        Pi2 = P33_W * (A - B)
        zer = np.zeros_like(phi1)
        S = flat_state(phi1, zer, zer, Pi2)
        c = endpoint_census(S, DX)
        out["c_p33_condensate"] = {
            "source": os.path.abspath(P33_FIELDS),
            "n_regions": c["n_regions"],
            "n_survivors": c["n_survivors"],
            "region_Q": [r["Q_r"] for r in c["regions"]],
            "region_E": [r["E_r"] for r in c["regions"]],
            "pass": bool(c["n_survivors"] == 0),
        }
        print("G-14131-2(c):", json.dumps(out["c_p33_condensate"]),
              flush=True)
        del S
    out["census_pricing"] = (
        "DESIGN-14131-check-AMENDMENT-1 Provision 1: basin energy "
        "(nearest-centroid partition of the print); Q_r masked and "
        "survivor identification unchanged (P-40 s5 verbatim).")
    out["amendment_2"] = {
        "design": "DESIGN-14131-check-AMENDMENT-2.md",
        "change": "G-14131-2(b) gate pairs superposed at d* "
                  "instead of d=10; pairs and 0.1% bar unchanged",
        "d_star": D_GATE,
        "selection_rule": "smallest scanned d (grid 10/14/18/22/"
                          "26/30) with overlap excess vs the "
                          "frozen statics record <= 0.0002 for "
                          "BOTH pairs",
        "scan_record": "overlap_scan_results.json "
                       "(scan14131_overlap.py)",
    }
    out["g14131_2_pass"] = bool(
        out["a_single_lump"]["pass"] and out["b_pair_gate"]["pass"]
        and out["c_p33_condensate"].get("pass") is True)
    with open(os.path.join(HERE, "validation_results.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("G-14131-2:", "PASS" if out["g14131_2_pass"] else "FAIL")
    return 0 if out["g14131_2_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
