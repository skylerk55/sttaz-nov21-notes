#!/usr/bin/env python3
"""FL-335 analyser licensing gate -- DESIGN-fl335 s6 (+ A1 X9).
Known-answer synthetic cases on the leg's own schedule; the X7
battery MEASURES the instrument noise that prices the bars
(design s6 bar-setting rule). Runs BEFORE any real-data read.
Provisional bars = the rule's floors; candidate frozen bars
are computed from the measurements and written to
fl335_license.json for transcription into fl335_bars.json
(Amendment A2) by hand.
"""
import json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "fl323-build"))
import fl323_analyze as A
import fl335_analyze as F

Z = F.Z
TIMES = A.expected_times()
PROV_BARS = {"SHARE_DOM_BAR": 0.50, "DRIFT_BAR": 0.50,
             "SCATTER_BAR": 0.35, "PITCH_TOL": 0.10,
             "RANGE_BAR": 1.5}


def lump_profile(c, W):
    return 1.0 / np.cosh((Z - c) / W)


def series(comps):
    """comps: dicts centre(t)|const, A, omega, phase(t)|const,
    width(t)|const (default 2.2)."""
    out = {}
    for t in TIMES:
        s = np.zeros(len(Z), dtype=complex)
        for cp in comps:
            c = cp["centre"](t) if callable(cp["centre"]) \
                else cp["centre"]
            W = cp["width"](t) if callable(cp.get("width")) \
                else cp.get("width", 2.2)
            ph = cp["phase"](t) if callable(cp.get("phase")) \
                else cp.get("phase", 0.0)
            s += cp["A"] * lump_profile(c, W) * \
                np.exp(1j * (cp["omega"] * t + ph))
        out[t] = s
    return out


def run(ser):
    return F.analyze_core(ser, PROV_BARS)


results = {}
noise = {"dphi_err": [], "drift_err": [], "pitch_err": [],
         "dom_share": [], "scatter": [], "track_range": []}

# ---- X1 single lump -> MERGED
ser = series([{"centre": 0.0, "A": 1.0, "omega": 0.80}])
r = run(ser)
results["X1"] = {"verdict": r["verdict"], "pass": r["verdict"] == "MERGED",
                 "failing": r.get("failing_read")}
tr, _, _ = F.track_positions(ser)
noise["track_range"] += [float(max(t["zs"]) - min(t["zs"])) for t in tr]

# ---- X2 THE HARD CASE: pitch-identical pair, dphi=0.7 -> PAIR (phase-locked)
ser2 = series([{"centre": -6.6, "A": np.sqrt(0.5), "omega": 0.80},
               {"centre": 6.6, "A": np.sqrt(0.5), "omega": 0.80,
                "phase": 0.7}])
r2 = run(ser2)
ok = (r2["verdict"] == "PAIR"
      and r2.get("internal_class") == "PAIR (phase-locked)")
w = r2.get("windows", [])
if len(w) == 2:
    for wi in w:
        pe = abs(wi["dominant_SEG-F"][0] - 0.80)
        noise["pitch_err"].append(pe)
        noise["dom_share"].append(wi["dominant_SEG-F"][1])
    ok = ok and all(abs(wi["dominant_SEG-F"][0] - 0.80) <= 0.10
                    for wi in w)
    ok = ok and abs(np.mean(r2["phase_SEG-F"]["dphi_blocks"]) - 0.7) <= 0.35
results["X2"] = {"verdict": r2["verdict"],
                 "internal": r2.get("internal_class"), "pass": bool(ok),
                 "failing": r2.get("failing_read"),
                 "saddle_medians": [s["median"] for s in
                                    r2.get("saddle_adjacencies", [])],
                 "phase": r2.get("phase_SEG-F")}
tr, _, _ = F.track_positions(ser2)
noise["track_range"] += [float(max(t["zs"]) - min(t["zs"])) for t in tr]

# ---- X2b identical pair at -/+7.2, phi winding 3.0 over [70,150]
ser2b = series([{"centre": -7.2, "A": np.sqrt(0.5), "omega": 0.80},
                {"centre": 7.2, "A": np.sqrt(0.5), "omega": 0.80,
                 "phase": lambda t: 3.0 * max(0.0, t - 70.0) / 80.0}])
r2b = run(ser2b)
exp_drift = 3.0 * (147.0 - 123.0) / 80.0    # block centres 123..147
ok = (r2b["verdict"] == "PAIR"
      and r2b.get("internal_class") == "PAIR (phase-drifting)")
if "phase_SEG-F" in r2b:
    derr = abs(r2b["phase_SEG-F"]["drift_total"] - exp_drift)
    noise["drift_err"].append(derr)
    ok = ok and derr <= 0.35
results["X2b"] = {"verdict": r2b["verdict"],
                  "internal": r2b.get("internal_class"),
                  "pass": bool(ok), "failing": r2b.get("failing_read"),
                  "drift": None if "phase_SEG-F" not in r2b else
                  r2b["phase_SEG-F"]["drift_total"],
                  "expected_drift": exp_drift}

# ---- X3 different-tone pair -> PAIR, per-window tones correct
ser3 = series([{"centre": -6.6, "A": np.sqrt(0.70), "omega": 0.80},
               {"centre": 6.6, "A": np.sqrt(0.30), "omega": 0.30}])
r3 = run(ser3)
w3 = r3.get("windows", [])
ok = (r3["verdict"] == "PAIR" and len(w3) == 2
      and abs(w3[0]["dominant_SEG-F"][0] - 0.80) <= 0.10
      and abs(w3[1]["dominant_SEG-F"][0] - 0.30) <= 0.10)
results["X3"] = {"verdict": r3["verdict"], "pass": bool(ok),
                 "failing": r3.get("failing_read"),
                 "dominants": [wi.get("dominant_SEG-F") for wi in w3]}
tr, _, _ = F.track_positions(ser3)
noise["track_range"] += [float(max(t["zs"]) - min(t["zs"])) for t in tr]
# X8 leakage: other-tone share inside each window (from X3 reads)
leak = []
if len(w3) == 2:
    for wi, other in ((w3[0], 0.30), (w3[1], 0.80)):
        comps = wi["reads"]["SEG-F"]["components"]
        near = [s for om, s in comps if abs(om - other) <= 0.30]
        leak.append(max(near) if near else 0.0)
        noise["dom_share"].append(wi["dominant_SEG-F"][1])
results["X8"] = {"other_tone_share_in_window": leak,
                 "pass": bool(leak and max(leak) <= 0.25
                              and min(noise["dom_share"]) >= 0.75)}

# ---- X4 three lumps -> FRAGMENTED
ser4 = series([{"centre": -6.6, "A": np.sqrt(0.35), "omega": 0.80},
               {"centre": 6.6, "A": np.sqrt(0.35), "omega": 0.80},
               {"centre": 0.0, "A": np.sqrt(0.30), "omega": 0.30}])
r4 = run(ser4)
results["X4"] = {"verdict": r4["verdict"],
                 "pass": r4["verdict"] == "FRAGMENTED",
                 "failing": r4.get("failing_read"),
                 "saddle_states": r4.get("saddle_states")}

# ---- X5 separating fragments + phase winding -> UNCLEAR (clause d)
def cx(t):
    return (5.5 + 4.0 * (t - 120.0) / 30.0) if t >= 120.0 \
        else (3.0 + 2.5 * (t - 70.0) / 50.0) if t >= 70.0 else 3.0
ser5 = series([{"centre": lambda t: -cx(t), "A": np.sqrt(0.5),
                "omega": 0.80},
               {"centre": lambda t: cx(t), "A": np.sqrt(0.5),
                "omega": 0.80,
                "phase": lambda t: 4.0 * max(0.0, t - 120.0) / 30.0}])
r5 = run(ser5)
ok = (r5["verdict"] == "UNCLEAR"
      and "held-pair clause fails" in (r5.get("failing_read") or ""))
results["X5"] = {"verdict": r5["verdict"], "pass": bool(ok),
                 "failing": r5.get("failing_read")}

# ---- X6 lumpy single (width breathing) -> NOT PAIR/FRAGMENTED
ser6 = series([{"centre": 0.0, "A": 1.0, "omega": 0.80,
                "width": lambda t: 2.2 if t < 70.0 else
                2.2 + 1.2 * (0.5 - 0.5 * np.cos(2 * np.pi
                                                * (t - 70.0) / 40.0))}])
r6 = run(ser6)
results["X6"] = {"verdict": r6["verdict"],
                 "pass": r6["verdict"] not in ("PAIR", "FRAGMENTED"),
                 "failing": r6.get("failing_read")}

# ---- X9 plateau pair (A1) -> MERGED via connectivity clause (f)
ser9 = series([{"centre": -3.3, "A": 1.0, "omega": 0.80, "width": 3.0},
               {"centre": 3.3, "A": 1.0, "omega": 0.80, "width": 3.0}])
r9 = run(ser9)
results["X9"] = {"verdict": r9["verdict"],
                 "internal": r9.get("internal_class"),
                 "pass": r9["verdict"] == "MERGED",
                 "failing": r9.get("failing_read"),
                 "saddle_medians": [s["median"] for s in
                                    r9.get("saddle_adjacencies", [])]}

# ---- X7 noise battery: identical pair, dphi x amplitude-ratio grid
for dphi0 in (0.0, 0.7, 2.0, -1.3):
    for ratio in (1.0, 0.75):
        aL = np.sqrt(1.0 / (1.0 + ratio ** 2))
        aR = ratio * aL
        ser7 = series([{"centre": -6.6, "A": aL, "omega": 0.80},
                       {"centre": 6.6, "A": aR, "omega": 0.80,
                        "phase": dphi0}])
        tracks7, _, _ = F.track_positions(ser7)
        centres7 = [float(np.mean(t["zs"])) for t in tracks7]
        if len(centres7) != 2:
            results.setdefault("X7_fail", []).append(
                [dphi0, ratio, "positions", centres7])
            continue
        seps = centres7[1] - centres7[0]
        hw = min(3.6, 0.45 * seps)
        rdL = F.windowed_read(ser7, centres7[0], hw)
        rdR = F.windowed_read(ser7, centres7[1], hw)
        domL = F.dominant(rdL["SEG-F"]["components"])
        domR = F.dominant(rdR["SEG-F"]["components"])
        om_ref = 0.5 * (domL[0] + domR[0])
        ph = F.segF_phase(ser7, centres7[0], centres7[1], hw, om_ref)
        est = float(np.mean(ph["dphi_blocks"]))
        err = (est - dphi0 + np.pi) % (2 * np.pi) - np.pi
        noise["dphi_err"].append(abs(float(err)))
        noise["drift_err"].append(abs(ph["drift_total"]))
        noise["scatter"].append(ph["scatter"])
        noise["pitch_err"] += [abs(domL[0] - 0.80), abs(domR[0] - 0.80)]
        noise["dom_share"] += [domL[1], domR[1]]

noise_max = {k: (float(max(v)) if v else None) for k, v in noise.items()}
cand = {"SHARE_DOM_BAR": 0.50,
        "DRIFT_BAR": max(0.50, 3 * (noise_max["drift_err"] or 0.0)),
        "SCATTER_BAR": max(0.35, 3 * (noise_max["scatter"] or 0.0)),
        "PITCH_TOL": max(0.10, 3 * (noise_max["pitch_err"] or 0.0)),
        "RANGE_BAR": max(1.5, 10 * (noise_max["track_range"] or 0.0))}
share_ok = (noise_max["dom_share"] is not None
            and noise_max["dom_share"] >= 0.0
            and min(noise["dom_share"]) >= 0.75)
licensed = all(results[k]["pass"] for k in
               ("X1", "X2", "X2b", "X3", "X4", "X5", "X6", "X8", "X9")) \
    and share_ok and "X7_fail" not in results
out = {"cases": results, "noise_max": noise_max,
       "min_dom_share": float(min(noise["dom_share"])),
       "candidate_bars": cand, "share_headroom_ok": bool(share_ok),
       "LICENSED": bool(licensed)}
with open(os.path.join(HERE, "fl335_license.json"), "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("FL335 ANALYSER", "LICENSED" if licensed else "NOT LICENSED")
sys.exit(0 if licensed else 1)
