"""FL-366 — reciprocity audit (desk). R defined in BUILD-FL366.md
before computation. Judged quantities only. Checkpointed.
"""
import json, resource
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STATE = HERE / "fl366_state.json"
OUT = HERE / "fl366_numbers.json"


def ckpt(state):
    tmp = STATE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=1))
    tmp.replace(STATE)


def main():
    state = {}
    desk = json.loads((ROOT / "fl319-build" / "fl319_desk_numbers.json").read_text())
    nums = json.loads((ROOT / "fl319-build" / "fl319_numbers.json").read_text())

    # tone -> bend (statics, desk source profiles)
    A85 = desk["source_main"]["A_inf"]
    A80 = desk["source_scaling"]["A_inf"]
    g_tb = ((A80 - A85) / A85) / ((0.80 - 0.85) / 0.85)
    state["g_tb_done"] = True
    ckpt(state)

    # bend -> tick per station (arm main|+ D1 points)
    s_prof = desk["source_main"]["s"]
    pts = nums["judge_detail"]["D1"]["main|+"]["points"]
    rows = []
    for p in pts:
        d = p["d"]
        s = s_prof[str(d)]
        g_bt = (abs(p["domega"]) / 0.85) / s
        rel_err = p["floor"] / abs(p["domega"])
        rows.append({"d": d, "domega": p["domega"], "floor": p["floor"],
                     "s": s, "g_bt": g_bt, "g_bt_rel_err": rel_err,
                     "R": abs(g_tb) / g_bt,
                     "R_abs_err": abs(g_tb) / g_bt * rel_err})
    out = {
        "g_tb": g_tb,
        "g_tb_inputs": {"A_inf_w0.85": A85, "A_inf_w0.80": A80},
        "fl145_dst_companion": {
            "dstar_w0.75": 24.00, "dstar_w0.90": 5.25,
            "frac_dstar_per_frac_omega": ((5.25 - 24.00) / 24.00) / ((0.90 - 0.75) / 0.75),
            "note": "position read, descriptive only — not folded into R"},
        "stations": rows,
        "R_headline_d8": rows[0]["R"],
        "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
    }
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(out, indent=1))
    tmp.replace(OUT)
    state["done"] = True
    ckpt(state)
    print("g_tb =", g_tb)
    for r in rows:
        print(f"d={r['d']:>5} g_bt={r['g_bt']:.6g} (+/- {r['g_bt_rel_err']:.2%})  R={r['R']:.4g}")
    print("peak RSS MB:", out["peak_rss_mb"])


if __name__ == "__main__":
    main()
