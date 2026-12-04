"""
FL-319 DESIGN-STAGE DESK — computations frozen into the design BEFORE
any FL-319 read exists. Every number here derives from prior record
only: (a) FL-306's certified delta-omega table (fl306_numbers.json),
(b) the gated profiles via branch_scan.solve_profile (unmodified),
(c) the FL-207 deficit construction (deficit_geometry_compute.
deficit_chain, imported unmodified — the FL-295 stage-1 route).

It computes no FL-319 read, no verdict. Outputs fl319_desk_numbers.json
beside this script and prints every table the DESIGN carries.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid, simpson

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "branch_scan"))

from branch_scan import solve_profile          # validated, unmodified
from deficit_geometry_compute import deficit_chain, IDENTITY

rng = np.random.default_rng(319)

MAIN_STATIONS = [8.0, 10.0, 12.0, 14.0, 20.0]
FAR_NULL = 40.0


def profile_and_A(w, n=1200):
    res = solve_profile(w, 40, n=n)
    r = np.linspace(0, 40, 20001)
    f, fp = res["sol"].sol(r)
    M = 1.0
    V = M * M * f**2 - 1.0 * f**4 + 0.5 * f**6
    E = 4 * np.pi * simpson((w * w * f**2 + fp**2 + V) * r**2, r)
    delta, D, I_D, A_inf = deficit_chain(r, f, fp, E)
    integrand = np.where(r > 1e-12, D / (M * E * r**2), 0.0)
    A_r = cumulative_trapezoid(integrand, r, initial=0.0)
    r_peak = float(r[int(np.argmax(D))])
    return dict(res=res, r=r, A_r=A_r, A_inf=float(A_inf), E=float(E),
                Q=float(res["Q"]), f0=float(res["f0"]),
                Rrms=float(res["Rrms"]), r_peak=r_peak)


def at(A_r, r, rr):
    return float(np.interp(rr, r, A_r))


def shape_stats(dw, floors, s):
    """Through-origin slope of y=|dw|/|dw_1| on x=s/s_1, residuals,
    ratio-propagated floor_y, and Monte-Carlo sigma_beta (seed 319)."""
    dw = np.asarray(dw, float)
    floors = np.asarray(floors, float)
    s = np.asarray(s, float)
    y = np.abs(dw) / abs(dw[0])
    x = s / s[0]
    beta = float(np.sum(x * y) / np.sum(x * x))
    resid = y - beta * x
    floor_y = y * np.sqrt((floors / np.abs(dw))**2
                          + (floors[0] / abs(dw[0]))**2)
    # Monte Carlo: signed draws at the floor scale, full renormalisation.
    draws = dw[None, :] + rng.normal(0.0, floors[None, :],
                                     size=(20000, len(dw)))
    yb = np.abs(draws) / np.abs(draws[:, [0]])
    betas = np.sum(x[None, :] * yb, axis=1) / np.sum(x * x)
    return dict(x=x.tolist(), y=y.tolist(), beta=beta,
                resid=resid.tolist(), floor_y=floor_y.tolist(),
                sigma_beta=float(np.std(betas)),
                beta_mc_mean=float(np.mean(betas)))


def main():
    out = {}

    # ---- Source 1: omega = 0.85 (the FL-207 deficit-record knot) ----
    p85 = profile_and_A(0.85)
    got = dict(f0=p85["f0"], E=p85["E"], Q=p85["Q"], Rrms=p85["Rrms"])
    gate = (abs(got["f0"] - 1.0633) < 5e-4 and abs(got["E"] - 337.6412) < 5e-3
            and abs(got["Q"] - 365.4534) < 5e-3
            and abs(got["Rrms"] - 3.5344) < 5e-4)
    print(f"=== omega=0.85 profile gate: {'PASS' if gate else 'FAIL'} "
          f"(f0={got['f0']:.4f} E={got['E']:.4f} Q={got['Q']:.4f} "
          f"Rrms={got['Rrms']:.4f}) ===")
    if not gate:
        sys.exit(1)
    A85 = {d: at(p85["A_r"], p85["r"], d) for d in MAIN_STATIONS + [FAR_NULL]}
    s85 = {d: 1.0 - A85[d] / p85["A_inf"] for d in A85}
    print(f"  A_inf(0.85) = {p85['A_inf']:.6f}; r_peak = {p85['r_peak']:.3f}")
    for d in MAIN_STATIONS + [FAR_NULL]:
        print(f"    d={d:5.1f}  A={A85[d]:.6f}  A/Ainf={A85[d]/p85['A_inf']:.4f}"
              f"  s=1-A/Ainf={s85[d]:.6f}")
    out["source_main"] = dict(omega=0.85, E=p85["E"], Q=p85["Q"],
                              f0=p85["f0"], Rrms=p85["Rrms"],
                              r_peak=p85["r_peak"], A_inf=p85["A_inf"],
                              kappa=float(np.sqrt(1 - 0.85**2)),
                              A={str(d): A85[d] for d in A85},
                              s={str(d): s85[d] for d in s85})

    # ---- Source 2: omega = 0.80 (the scaling arm's larger source) ----
    p80 = profile_and_A(0.80)
    print(f"=== omega=0.80 profile: f0={p80['f0']:.4f} E={p80['E']:.4f} "
          f"Q={p80['Q']:.4f} Rrms={p80['Rrms']:.4f} "
          f"r_peak={p80['r_peak']:.3f} A_inf={p80['A_inf']:.6f} ===")
    ratio = p80["r_peak"] / p85["r_peak"]
    scaled = [round(d * ratio, 1) for d in MAIN_STATIONS]
    print(f"  r_peak ratio 0.80/0.85 = {ratio:.4f}; scaled ladder = {scaled}")
    A80 = {d: at(p80["A_r"], p80["r"], d) for d in scaled}
    s80 = {d: 1.0 - A80[d] / p80["A_inf"] for d in scaled}
    for d in scaled:
        print(f"    d={d:5.1f}  A={A80[d]:.6f}  A/Ainf={A80[d]/p80['A_inf']:.4f}"
              f"  s={s80[d]:.6f}")
    out["source_scaling"] = dict(omega=0.80, E=p80["E"], Q=p80["Q"],
                                 f0=p80["f0"], Rrms=p80["Rrms"],
                                 r_peak=p80["r_peak"], A_inf=p80["A_inf"],
                                 kappa=float(np.sqrt(1 - 0.80**2)),
                                 r_peak_ratio=float(ratio),
                                 stations=scaled,
                                 A={str(d): A80[d] for d in scaled},
                                 s={str(d): s80[d] for d in scaled})

    # ---- FL-306 certified table: desk shape statistics ----
    n306 = json.loads((ROOT / "fl306-build" / "fl306_numbers.json")
                      .read_text())
    s_main = [s85[d] for d in MAIN_STATIONS]
    desk = {}
    for arm in ["+", "-"]:
        dw, fl, cr, de = [], [], [], []
        for d in MAIN_STATIONS:
            a = n306["perturb"][str(d)]["arms"][arm]
            dw.append(a["domega"]); fl.append(a["floor"])
            cr.append(a["domega_cross_only"]); de.append(a["domega_dens_only"])
        st = shape_stats(dw, fl, s_main)
        st_cross = shape_stats(cr, fl, s_main)
        st_dens = shape_stats(de, fl, s_main)
        desk[arm] = dict(domega=dw, floors=fl, total=st,
                         cross_only_beta=st_cross["beta"],
                         dens_only_beta=st_dens["beta"])
        print(f"=== FL-306 desk shape, Arm {arm}: beta_total = "
              f"{st['beta']:.4f} +- {st['sigma_beta']:.4f} (MC) ===")
        for i, d in enumerate(MAIN_STATIONS):
            print(f"    d={d:5.1f}  x={st['x'][i]:.4f}  y={st['y'][i]:.6f}  "
                  f"resid={st['resid'][i]:+.6f}  "
                  f"floor_y={st['floor_y'][i]:.2e}  "
                  f"3*floor_y={3*st['floor_y'][i]:.2e}")
        print(f"    pure-cross beta = {st_cross['beta']:.4f}; "
              f"pure-density beta = {st_dens['beta']:.4f}")
    out["fl306_desk_shape"] = desk

    (HERE / "fl319_desk_numbers.json").write_text(json.dumps(out, indent=2))
    print("wrote fl319_desk_numbers.json")


if __name__ == "__main__":
    main()
