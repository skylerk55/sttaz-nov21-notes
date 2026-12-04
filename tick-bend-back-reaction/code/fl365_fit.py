"""FL-365 — back-reaction conversion fit (desk).
Form frozen in BUILD-FL365.md BEFORE this script was run:
Arm A additive = pure rescale (analytic, no fit).
Arm B: x_eff = x*(1 + c*y), one global c >= 0 per arm, judged with
FL-319's own grammar (beta through origin on x_eff, breaks at
|resid| > 3*floor_y, TRACKS iff beta in [0.95, 1.05] and no break).
Out-of-sample rider: c from main|+ applied to main|- and scaling|avg.
Checkpointed per arm.
"""
import json, resource
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "fl319-build" / "fl319_numbers.json"
STATE = HERE / "fl365_state.json"
OUT = HERE / "fl365_numbers.json"


def ckpt(state):
    tmp = STATE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=1))
    tmp.replace(STATE)


def judge(x, y, fy):
    beta = float(np.sum(x * y) / np.sum(x * x))
    resid = y - beta * x
    breaks = [int(i) for i in range(1, len(y)) if abs(resid[i]) > 3 * fy[i]]
    return {"beta": beta, "resid": resid.tolist(), "break_idx": breaks,
            "tracks": bool(0.95 <= beta <= 1.05 and not breaks)}


def fit_c(x, y, fy):
    def sse(c):
        xe = x * (1.0 + c * y) / (1.0 + c)
        b = np.sum(xe * y) / np.sum(xe * xe)
        r = y - b * xe
        return float(np.sum(r[1:] ** 2))
    grid = np.concatenate([[0.0], np.logspace(-3, np.log10(50.0), 400)])
    vals = [sse(c) for c in grid]
    c0 = float(grid[int(np.argmin(vals))])
    lo, hi = c0 / 3.0, c0 * 3.0 + 1e-9
    for _ in range(200):
        m1, m2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
        if sse(m1) < sse(m2):
            hi = m2
        else:
            lo = m1
    return float((lo + hi) / 2.0)


def main():
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    d = json.loads(SRC.read_text())
    S1 = d["judge_detail"]["S1"]
    arms = {}
    for name in ["main|+", "main|-", "scaling|avg"]:
        if name in state.get("arms_done", []):
            continue
        s = S1[name]
        x, y, fy = (np.array(s[k], float) for k in ("x", "y", "floor_y"))
        base = judge(x, y, fy)
        c = fit_c(x, y, fy)
        xe = x * (1.0 + c * y) / (1.0 + c)
        corr = judge(xe, y, fy)
        arms[name] = {"oneway": base, "c_fit": c, "corrected": corr,
                      "x_eff": xe.tolist(), "stations": s["stations"]}
        state.setdefault("arms_done", []).append(name)
        state.setdefault("arms", {}).update(arms)
        ckpt(state)
    arms = state["arms"]
    # out-of-sample rider: c(main|+) applied to the other arms
    c_plus = arms["main|+"]["c_fit"]
    oos = {}
    for name in ["main|-", "scaling|avg"]:
        s = S1[name]
        x, y, fy = (np.array(s[k], float) for k in ("x", "y", "floor_y"))
        oos[name] = {"c_applied": c_plus, "judged": judge(x * (1.0 + c_plus * y) / (1.0 + c_plus), y, fy)}
    out = {"arms": arms, "out_of_sample": oos,
           "armA_additive": "degenerate: y = beta*x/(1-beta*c) — pure rescale, shape and breaks unchanged for any c; cannot track",
           "peak_rss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0}
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(out, indent=1))
    tmp.replace(OUT)
    state["done"] = True
    ckpt(state)
    for n, a in arms.items():
        print(n, "one-way beta", round(a["oneway"]["beta"], 5),
              "breaks", a["oneway"]["break_idx"],
              "| c_fit", round(a["c_fit"], 4),
              "beta2", round(a["corrected"]["beta"], 5),
              "breaks2", a["corrected"]["break_idx"],
              "TRACKS" if a["corrected"]["tracks"] else "DOES NOT TRACK")
    for n, o in oos.items():
        j = o["judged"]
        print("OOS", n, "beta2", round(j["beta"], 5), "breaks", j["break_idx"],
              "TRACKS" if j["tracks"] else "DOES NOT TRACK")
    print("peak RSS MB:", out["peak_rss_mb"])


if __name__ == "__main__":
    main()
