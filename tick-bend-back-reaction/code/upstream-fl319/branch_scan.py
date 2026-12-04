"""
STTAZ v2 — DENSITY / BRANCH SCAN (Oct 25, 2026)
Approved by Skyler, Oct 25, 2026 ("Do everything you suggested", strand 2).

QUESTION (pre-stated): map the frozen model's lump family across the whole
existence window and settle, from (a)-(d) only, whether a second, stable,
dense (particle-like) branch exists in this freeze.

MODEL FREEZE (do not change): complex scalar, L = |dphi|^2 - V(|phi|),
  V(s) = m^2 s - lam s^2 + gam s^3, s = |phi|^2, m=1, lam=1, gam=0.5, xi=0,
  no gravity. Existence window omega in (0.7071, 1.0).
  phi = f(r) e^{i w t} -> f'' + 2/r f' = (m^2 - w^2) f - 2 lam f^3 + 3 gam f^5
  Q = 8 pi w Int f^2 r^2 dr ;  E = 4 pi Int (w^2 f^2 + f'^2 + V(f)) r^2 dr
  Central energy density: rho(0) = w^2 f(0)^2 + V(f(0)^2)   [f'(0)=0]

METHOD: copied from the verified Step 1 official solver
  (sttaz_v2_official_solver.py, solve_bvp collocation, tol=1e-8,
  max_nodes=20000, official box R=20, same fresh-guess form, same guards).
  This script does NOT import or modify that file.

SCAN DESIGN: continuation in steps of 0.01 in omega, starting at the
  sanity-gate point w=0.85, descending to 0.71, then ascending to 0.99.
  Every converged step is recorded (denser than the requested grid near
  structure, as instructed). Each solution seeds the next omega.

GUARDS (official solver's, enforced; a violation = recorded FAIL):
  * f(0) > 0.3 for w < 0.96 (official GUARD 1). For w >= 0.96 the cut is
    relaxed to f(0) > 0.05 AND E > 1 AND Q > 1: in the small-charge end
    the physical amplitude falls toward 0, and the E/Q > 1 guards are
    what actually exclude the trivial f = 0 solution there (the trivial
    solution has E, Q ~ 1e-100 and is rejected by E > 1).
  * |f(R)| < 1e-3 (localization, GUARD 3). If it fails at R=20, retry
    R=40 then R=60 and RECORD the R used.
  * E/Q > w (identity, GUARD 2).

FAILED FIRST PASS (disclosed, superseded by this version): the first
  version of this scan clamped the continuation guess's derivative row
  at zero, which wrecked the guess below w=0.80 and let solve_bvp fall
  onto the trivial f=0 solution at w=0.71-0.78, and the trivial rows
  were not caught because GUARD 1 had been dropped instead of relaxed.
  Those rows are discarded in full; this version fixes both defects.

SANITY GATE (mandatory, first): w=0.85 at R=20 must reproduce
  f(0)=1.0633 (+-0.01), E=337.63, Q=365.45, E/Q=0.9239, R_rms=3.53 (~1%).
  If it fails, the scan aborts and only the discrepancy is written.
"""
import csv
import json
import numpy as np
from scipy.integrate import solve_bvp, simpson

m, lam, gam = 1.0, 1.0, 0.5
OMEGA_MIN = np.sqrt(m * m - lam**2 / (4 * gam))  # 0.7071

REF = dict(f0=1.0633, E=337.63, Q=365.45, EQ=0.9239, Rrms=3.53)


def solve_profile(w, R, n=600, guess_sol=None):
    """One profile solve, official-solver method. Returns dict or raises."""
    x = np.linspace(0, R, n)

    def fun(x, y):
        f, fp = y
        base = (m * m - w * w) * f - 2 * lam * f**3 + 3 * gam * f**5
        d2 = np.where(x > 1e-10, base - 2 * fp / np.maximum(x, 1e-10), base / 3.0)
        return np.vstack((fp, d2))

    def bc(ya, yb):
        return np.array([ya[1], yb[0]])

    if guess_sol is not None:
        yg = guess_sol.sol(x)  # [f, f'] interpolated, signs preserved
    else:
        yg = np.zeros((2, x.size))
        yg[0] = 0.95 * np.exp(-(x / 4.0) ** 2) + 0.05
    sol = solve_bvp(fun, bc, x, yg, tol=1e-8, max_nodes=20000)
    if not sol.success:
        raise RuntimeError(f"solve_bvp failed: {sol.message}")
    xx = np.linspace(0, R, 8000)
    f, fp = sol.sol(xx)
    f0 = float(f[0])
    # --- guards (see header) ---
    if abs(f[-1]) >= 1e-3:
        raise RuntimeError(f"not localized: f(R)={f[-1]:.2e}")
    V = m * m * f**2 - lam * f**4 + gam * f**6
    Q = 8 * np.pi * w * simpson(f**2 * xx**2, xx)
    E = 4 * np.pi * simpson((w * w * f**2 + fp**2 + V) * xx**2, xx)
    if w < 0.96:
        if not (f0 > 0.3):
            raise RuntimeError(f"GUARD 1: f(0)={f0:.4f} <= 0.3 (trivial?)")
    else:
        if not (f0 > 0.05 and E > 1.0 and Q > 1.0):
            raise RuntimeError(f"GUARD 1 (small-Q form): f0={f0:.4f} E={E:.3g} Q={Q:.3g}")
    if not (E / Q > w):
        raise RuntimeError(f"GUARD 2: E/Q={E/Q:.4f} <= omega={w}")
    Rrms = np.sqrt(simpson(f**2 * xx**4, xx) / simpson(f**2 * xx**2, xx))
    s0 = f0**2
    rho0 = w * w * s0 + (m * m * s0 - lam * s0**2 + gam * s0**3)
    return dict(omega=w, f0=f0, E=float(E), Q=float(Q), EQ=float(E / Q),
                Rrms=float(Rrms), rho0=float(rho0), R=R, sol=sol)


def solve_with_box(w, guess_sol=None):
    """Try R=20, then 40, then 60. Returns (result_dict, note)."""
    last_err = None
    for R in (20.0, 40.0, 60.0):
        try:
            res = solve_profile(w, R, guess_sol=guess_sol)
            return res, ("" if R == 20.0 else f"box enlarged to R={R:.0f}")
        except Exception as e:  # noqa: BLE001 - record, do not force
            last_err = e
    raise RuntimeError(str(last_err))


def run_leg(ws, gate, rows):
    """Continuation along ws (omegas), seeding each step from the last."""
    prev_sol = gate["sol"]
    for w in ws:
        try:
            res, note = solve_with_box(w, guess_sol=prev_sol)
            if w >= 0.96 and res["f0"] <= 0.3:
                note = (note + " " if note else "") + \
                    "f0<0.3: small-charge end, guard-1 relaxed form (see header)"
            rows.append({**{k: res[k] for k in ("omega", "f0", "E", "Q", "EQ", "Rrms", "rho0")},
                         "R": res["R"], "status": "ok", "note": note.strip()})
            prev_sol = res["sol"]
            print(f"w={w:.2f}  f0={res['f0']:.4f}  E={res['E']:.2f}  Q={res['Q']:.2f}  "
                  f"E/Q={res['EQ']:.4f}  Rrms={res['Rrms']:.2f}  rho0={res['rho0']:.4f}  ok",
                  flush=True)
        except Exception as e:  # noqa: BLE001
            rows.append(dict(omega=w, f0="", E="", Q="", EQ="", Rrms="", rho0="",
                             R="", status="FAIL", note=str(e)))
            print(f"w={w:.2f}  FAILED: {e}", flush=True)
            # prev_sol unchanged: next step still seeds from last good point


def main():
    rows = []
    print("=" * 78)
    print("SANITY GATE: omega = 0.85, R = 20, official method, fresh guess")
    gate = solve_profile(0.85, 20.0)
    checks = {
        "f0": abs(gate["f0"] - REF["f0"]) <= 0.01,
        "E": abs(gate["E"] - REF["E"]) / REF["E"] <= 0.01,
        "Q": abs(gate["Q"] - REF["Q"]) / REF["Q"] <= 0.01,
        "EQ": abs(gate["EQ"] - REF["EQ"]) / REF["EQ"] <= 0.01,
        "Rrms": abs(gate["Rrms"] - REF["Rrms"]) / REF["Rrms"] <= 0.01,
    }
    for k, ok in checks.items():
        print(f"  {k:5s} got {gate[k]:.4f}  ref {REF[k]:.4f}  {'OK' if ok else 'FAIL'}")
    gate_pass = all(checks.values())
    print(f"SANITY GATE: {'PASS' if gate_pass else 'FAIL'}")
    if not gate_pass:
        with open("branch_scan_gate_failure.json", "w") as fh:
            json.dump({"gate": {k: gate[k] for k in ("f0", "E", "Q", "EQ", "Rrms")},
                       "ref": REF, "checks": checks}, fh, indent=2)
        raise SystemExit("SANITY GATE FAILED - scan aborted, see "
                         "branch_scan_gate_failure.json")

    rows.append({**{k: gate[k] for k in ("omega", "f0", "E", "Q", "EQ", "Rrms", "rho0")},
                 "R": 20.0, "status": "ok", "note": "sanity-gate point"})

    descend = [round(0.85 - 0.01 * i, 2) for i in range(1, 15)]   # 0.84..0.71
    ascend = [round(0.85 + 0.01 * i, 2) for i in range(1, 15)]    # 0.86..0.99
    run_leg(descend, gate, rows)
    run_leg(ascend, gate, rows)

    rows.sort(key=lambda r: r["omega"])
    with open("branch_scan_data.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["omega", "f0", "E", "Q", "E_over_Q", "R_rms", "rho0", "R_used",
                     "status", "note"])
        for r in rows:
            wr.writerow([r["omega"], r["f0"], r["E"], r["Q"], r["EQ"], r["Rrms"],
                         r["rho0"], r["R"], r["status"], r["note"]])
    print("\nwrote branch_scan_data.csv")


if __name__ == "__main__":
    main()
