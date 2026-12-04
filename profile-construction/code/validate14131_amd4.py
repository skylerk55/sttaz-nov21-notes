"""Amendment 4 dual-route revalidation for the 1.4131 check
(DESIGN-fl218-14131-amendment4-2026-11-06.md, FROZEN Nov 6,
2026) — record artefact; not part of the launch package.

Both routes repair the ONE measured artefact of Amendments
1-3: the lump profiles are the frozen record solver's splines
on r in [0, 20] but the construction evaluates them at
clip(r, 0, 40); in the L=21 box the extrapolated r>20 shell
carried 0.461212 of spurious energy at omega=0.95.

Construction common to both routes (Amendment 4 s2, verbatim):
Amendment 3 Route A construction — box L=21.0, dx=0.30,
N=141, pairs superposed at d=18 (centres z=-9/+9), unmodified
census14131 census, Amendment 1 basin pricing. Gate pairs
(Amendment 1 Provision 2): omega=0.85+0.90,
R_record=1.9735539466284515; omega=0.90+0.95,
R_record=1.4650479676359276. Bar UNCHANGED: rel err <= 0.001
per pair, n_survivors=2 required.

Route A4 (s3): each gate lump's profile produced by the frozen
statics record's own solver by continuation
(branch_scan.solve_profile, same solver, same continuation
path in 0.01 steps from the omega=0.85 point, same
tolerances) on the extended radial domain r in [0, 45].
Spline sampling keeps the frozen record's spacing
(8000 points over [0,20] -> 18000 over [0,45]).

Gate R0 (s3, frozen; failure = VOID (BUILD), stop): before any
pair is built, for each omega in {0.85, 0.90, 0.95} the
extended solve's isolated in-box total in the REGISTERED box
(L=15, centred lump, the Amendment 3 diagnostic's own read:
production_densities sum) must sit within 5e-5 relative of
E_record(omega) from the frozen statics family record.

Route B4 (s4): the frozen record splines (validate14131.
lump_profile, r in [0,20]) evaluated under the frozen
truncation rule: f_B4(r) = f_frozen(r) for r <= 20;
f_B4(r) = 0 for r > 20. Nothing else changes.

Verification by measurement (s3 discipline, applied to BOTH
routes identically): each lump's isolated in-box total at its
gate position in the L=21 box is measured and reported beside
Amendment 3's prediction (pair boundary losses <= 8.4e-06 /
4.8e-05 at h=12).

Cross-verification (s5, carried from Amendment 3 s5): per
pair, routes agree iff |R_A4 - R_B4| / R_record <= 0.001.
Gate (b) PASSES under Amendment 4 iff for BOTH pairs Route A4
passes AND Route B4 passes AND the routes agree. Any other
combination FAILS, recorded as-is. No route's readout adjusts
the other route, the profiles, the box, the separation, or
the bar.

Gates G-14131-1, G-14131-2(a), G-14131-2(c) are untouched and
stand on the Amendment 2/3 record (Amendment 4 s6).

Staged with checkpointing: results written to
validation_results_amd4.json after every measurement (temp
file + rename); a stage whose result is already recorded is
skipped on re-run. Stage order: r0 (repair identity — a
failure stops the build VOID before any pair is built),
routea4, routeb4, verdict.

census14131.py is imported unmodified. validate14131.py is
imported read-only for lump_profile / flat_state / FAMILY and
its branch_scan solver handle (the frozen statics record's
own solver); its module-level grids are the registered box
and are NOT used here — this script builds its own grids per
box so the registered-box files are never touched.
"""
import gc
import json
import os
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from census14131 import endpoint_census, production_densities  # noqa: E402
import validate14131 as V  # noqa: E402
from validate14131 import FAMILY, flat_state, lump_profile  # noqa: E402

DX = 0.30
D_GATE = 18
L_REG = 15.0
L_BIG = 21.0
BAR = 0.001
R0_BAR = 5e-5
PAIRS = [(0.85, 0.90), (0.90, 0.95)]
OMEGAS = (0.85, 0.90, 0.95)
R_EXT = 45.0
OUT = os.path.join(HERE, "validation_results_amd4.json")

# Amendment 3 s3 prediction for the L=21 isolated boundary
# term (pair sums), recorded for the beside-report:
AMD3_PREDICTION = {"0.85+0.9": 8.4e-06, "0.9+0.95": 4.8e-05}


def load_results():
    if os.path.exists(OUT):
        with open(OUT) as fh:
            return json.load(fh)
    return {
        "design": "DESIGN-fl218-14131-amendment4-2026-11-06.md",
        "construction": "Amendment 3 Route A construction "
                        "(L=21.0, dx=0.30, N=141, d=18, "
                        "unmodified census14131, basin pricing); "
                        "Route A4 profiles re-solved by "
                        "continuation on r in [0,45] with the "
                        "frozen record solver; Route B4 frozen "
                        "splines truncated to zero for r>20",
        "d_gate": D_GATE,
        "bar": BAR,
        "r0_bar": R0_BAR,
    }


def save(results):
    tmp = OUT + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(results, fh, indent=1)
    os.replace(tmp, OUT)


def grids(L):
    N = int(round(2 * L / DX)) + 1
    ax = np.linspace(-L, L, N)
    X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij")
    return X, Y, Z


# ------------------------------------------------------------------
# Route A4 profile machinery: validate14131.lump_profile verbatim
# in structure, with the single registered change that the solver
# domain is r in [0, R_EXT] instead of [0, 20]. Same solver
# (branch_scan.solve_profile via validate14131's handle), same
# continuation path (0.01 steps from the omega=0.85 point), same
# tolerances. Spline sampling density identical to the frozen
# record's (8000 points / 20 units -> 18000 / 45 units).
# ------------------------------------------------------------------
_SOLVED_EXT = {}


def lump_profile_ext(omega):
    if omega in _SOLVED_EXT:
        return _SOLVED_EXT[omega]
    BS = V._BS
    gate = BS.solve_profile(0.85, R_EXT)
    prev = gate["sol"]
    xx = np.linspace(0, R_EXT, 18000)
    _SOLVED_EXT[0.85] = (CubicSpline(xx, gate["sol"].sol(xx)[0]),
                         0.85)
    if omega == 0.85:
        return _SOLVED_EXT[omega]
    step = 0.01 if omega > 0.85 else -0.01
    w_cur = 0.85
    while abs(w_cur - omega) > 1e-9:
        w_next = round(w_cur + step, 2)
        if (step > 0 and w_next > omega) or \
                (step < 0 and w_next < omega):
            w_next = omega
        res = BS.solve_profile(w_next, R_EXT, guess_sol=prev)
        prev = res["sol"]
        _SOLVED_EXT[w_next] = (CubicSpline(xx, res["sol"].sol(xx)[0]),
                               w_next)
        w_cur = w_next
    return _SOLVED_EXT[omega]


def build_state(specs, L, mode):
    """Amendment 3 build_state verbatim in structure, on this
    script's grid for box L. mode: 'A4' extended-solved profiles
    evaluated at clip(r,0,40) (inside the solved domain);
    'B4' frozen splines under the frozen truncation rule
    f(r)=f_frozen(r) for r<=20, 0 for r>20; 'A4reg' extended
    profiles on the registered box (Gate R0 read)."""
    X, Y, Z = grids(L)
    phi1 = np.zeros_like(X)
    Pi2 = np.zeros_like(X)
    for omega, z0 in specs:
        rr = np.sqrt(X ** 2 + Y ** 2 + (Z - z0) ** 2)
        if mode in ("A4", "A4reg"):
            fs, w = lump_profile_ext(omega)
            fb = fs(np.clip(rr, 0, 40))
        elif mode == "B4":
            fs, w = lump_profile(omega)
            fb = np.where(rr <= 20.0, fs(np.clip(rr, 0, 40)), 0.0)
        else:
            raise ValueError(mode)
        phi1 = phi1 + fb
        Pi2 = Pi2 + w * fb
        del rr, fb
    zer = np.zeros_like(X)
    S = flat_state(phi1, zer, zer, Pi2)
    del X, Y, Z, phi1, Pi2, zer
    return S


def total_energy(specs, L, mode):
    S = build_state(specs, L, mode)
    _q, eden, _phi = production_densities(S, DX)
    E = float(eden.sum())
    del S, eden, _q, _phi
    gc.collect()
    return E


def pair_attempt(w_lo, w_hi, L, mode):
    z = D_GATE / 2.0
    S = build_state([(w_lo, -z), (w_hi, z)], L, mode)
    c = endpoint_census(S, DX)
    del S
    gc.collect()
    R_rec = FAMILY[w_lo]["E"] / FAMILY[w_hi]["E"]
    rel = (abs(c["R"] - R_rec) / R_rec) if c["R"] is not None \
        else None
    return {
        "pair": f"omega={w_lo} + omega={w_hi}",
        "route": mode,
        "L": L,
        "d": D_GATE,
        "R_record": R_rec,
        "R_recovered": c["R"],
        "rel_err": rel,
        "bar": BAR,
        "n_survivors": c["n_survivors"],
        "survivors": [
            {"Q_r": s["Q_r"], "E_r": s["E_r"],
             "centroid_idx": s["centroid_idx"]}
            for s in c["survivors"]],
        "pass": bool(c["n_survivors"] == 2 and rel is not None
                     and rel <= BAR),
    }


def stage_r0(results):
    """Gate R0 (Amendment 4 s3): extended solve's isolated
    in-box total in the registered box, centred lump, within
    5e-5 relative of E_record(omega), for each gate omega.
    Failure = VOID (BUILD), stop — no pair may be built."""
    if "gate_r0" in results:
        print("gate_r0: already recorded, skipped", flush=True)
        return results["gate_r0"]["pass"]
    rows = {}
    ok = True
    for w in OMEGAS:
        E_box = total_energy([(w, 0.0)], L_REG, "A4reg")
        E_rec = FAMILY[w]["E"]
        rel = abs(E_box - E_rec) / E_rec
        passed = bool(rel <= R0_BAR)
        ok = ok and passed
        rows[f"w={w}"] = {
            "omega": w, "E_box_registered_L15_centred": E_box,
            "E_record": E_rec, "rel_diff": rel, "bar": R0_BAR,
            "pass": passed,
        }
        print(f"R0 w={w}: E_box={E_box:.10f} E_record={E_rec:.10f} "
              f"rel={rel:.6e} pass={passed}", flush=True)
        results["gate_r0"] = {"rows": rows, "pass": bool(ok)}
        save(results)
    results["gate_r0"] = {"rows": rows, "pass": bool(ok)}
    save(results)
    return ok


def stage_route(results, mode, key):
    if key in results:
        print(f"{key}: already recorded, skipped", flush=True)
        return
    z = D_GATE / 2.0
    out = {}
    for pair in PAIRS:
        att = pair_attempt(pair[0], pair[1], L_BIG, mode)
        E1_box = total_energy([(pair[0], -z)], L_BIG, mode)
        E2_box = total_energy([(pair[1], z)], L_BIG, mode)
        E_rec_sum = FAMILY[pair[0]]["E"] + FAMILY[pair[1]]["E"]
        att["isolated_in_box"] = {
            "E1_box": E1_box, "E2_box": E2_box,
            "E_record_sum": E_rec_sum,
            "boundary_frac": (E1_box + E2_box - E_rec_sum)
                             / E_rec_sum,
            "amd3_prediction_pair_loss_le":
                AMD3_PREDICTION[f"{pair[0]}+{pair[1]}"],
        }
        out[f"{pair[0]}+{pair[1]}"] = att
        print(f"{mode} {pair}: R={att['R_recovered']} "
              f"rel={att['rel_err']:.6e} pass={att['pass']} "
              f"boundary={att['isolated_in_box']['boundary_frac']:+.6e}",
              flush=True)
        results[key] = out
        save(results)
    results[key] = out
    save(results)


def stage_verdict(results):
    rows = {}
    all_pass = True
    for pair in PAIRS:
        key = f"{pair[0]}+{pair[1]}"
        a = results["routea4_pairs"][key]
        b = results["routeb4_pairs"][key]
        R_rec = a["R_record"]
        agree = abs(a["R_recovered"] - b["R_recovered"]) / R_rec
        pair_pass = bool(a["pass"] and b["pass"] and agree <= BAR)
        all_pass = all_pass and pair_pass
        rows[key] = {
            "R_record": R_rec,
            "routeA4_R": a["R_recovered"],
            "routeA4_rel_err": a["rel_err"],
            "routeA4_pass": a["pass"],
            "routeB4_R": b["R_recovered"],
            "routeB4_rel_err": b["rel_err"],
            "routeB4_pass": b["pass"],
            "agreement_rel": agree,
            "agreement_bar": BAR,
            "agree": bool(agree <= BAR),
            "pair_pass": pair_pass,
        }
        print(f"verdict {key}: A4={a['R_recovered']} "
              f"B4={b['R_recovered']} agree={agree:.6e} "
              f"pair_pass={pair_pass}", flush=True)
    results["verdict"] = {
        "rows": rows,
        "criterion": "Amendment 4 s5: gate (b) PASSES iff for "
                     "BOTH pairs Route A4 passes AND Route B4 "
                     "passes AND the routes agree within 0.001 "
                     "of R_record",
        "g14131_2b_pass_amd4": bool(all_pass),
    }
    save(results)
    print("G-14131-2(b) Amendment 4:",
          "PASS" if all_pass else "FAIL", flush=True)
    return 0 if all_pass else 1


def main():
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    results = load_results()
    if stage in ("r0", "all"):
        if not stage_r0(results):
            print("VOID (BUILD): Gate R0 FAILED — the extended "
                  "solve does not reproduce the frozen "
                  "single-lump answers in the registered box "
                  "within 5e-5; Amendment 4 s3 stops the build "
                  "here. No pair was built.", flush=True)
            return 3
    if stage in ("routea4", "all"):
        stage_route(results, "A4", "routea4_pairs")
    if stage in ("routeb4", "all"):
        stage_route(results, "B4", "routeb4_pairs")
    if stage in ("verdict", "all"):
        return stage_verdict(results)
    return 0


if __name__ == "__main__":
    sys.exit(main())
