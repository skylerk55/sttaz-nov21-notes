#!/usr/bin/env python3
"""FL-335 Arm 2 -- WHY-DIAGNOSTIC (DESIGN-fl335 s7). Measurements
only: no classification verdict, no bar moved. Quantities frozen
in the design before the read. Runs on the same verified file
as Arm 1, windows from Arm 1's frozen tracking.
"""
import json, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "fl323-build"))
import fl323_analyze as A
import fl335_analyze as F
from p16field_classifier import find_slice_maxima

PATH = os.path.join(HERE, "..", "kaggle-harvest-2026-11-12-fl323",
                    "fl323_output.txt")
bars = F.load_bars()
series, diags = A.parse_log(PATH)

# ---- windows from the frozen tracking (as Arm 1) ----
tracks_fin, _, _ = F.track_positions(series)
centres = [float(np.mean(tr["zs"])) for tr in tracks_fin]
halfwidth = 3.6 if len(centres) < 2 else \
    min(3.6, 0.45 * min(centres[i + 1] - centres[i]
                        for i in range(len(centres) - 1)))
reads = [F.windowed_read(series, c, halfwidth) for c in centres]
doms = {seg: [F.dominant(r[seg]["components"]) for r in reads]
        for seg in ("SEG-W", "SEG-F", "F1", "F2")}
omega_ref = float(np.mean([d[0] for d in doms["SEG-F"]]))

diag = {"omega_ref_SEG-F": omega_ref, "centres": centres,
        "window_halfwidth": halfwidth}

# ---- D2: tone identity over the whole run ----
d2 = {}
for seg in ("SEG-W", "SEG-F", "F1", "F2"):
    pair = [d[0] for d in doms[seg]]
    d2[seg] = {"window_dominants": pair,
               "abs_diff": abs(pair[0] - pair[1]),
               "identical_within_PITCH_TOL":
                   bool(abs(pair[0] - pair[1]) <= bars["PITCH_TOL"])}
diag["D2_tone_identity"] = d2

# ---- D1: phase relation over the whole run ----
def blocks_for(t0, t1, inc, size):
    ts = F.seg_times(series, t0, t1, inc)
    return [ts[i:i + size] for i in range(0, len(ts), size)
            if len(ts[i:i + size]) >= 2]

d1_blocks = []
for name, bl in (("SEG-W", blocks_for(70.0, 120.0, False, 5)),
                 ("SEG-F", blocks_for(120.0, 150.0, True, 4))):
    for b in bl:
        CL = F.block_coefficient(series, centres[0], halfwidth, b,
                                 omega_ref)
        CR = F.block_coefficient(series, centres[1], halfwidth, b,
                                 omega_ref)
        d1_blocks.append({"segment": name,
                          "centre_t": 0.5 * (b[0] + b[-1]),
                          "dphi": float(np.angle(CR * np.conj(CL)))})
cts = np.array([b["centre_t"] for b in d1_blocks])
unw = np.unwrap([b["dphi"] for b in d1_blocks])
fit = np.polyfit(cts, unw, 1)
resid = unw - np.polyval(fit, cts)
diag["D1_phase_relation"] = {
    "blocks": d1_blocks,
    "unwrapped": [float(x) for x in unw],
    "total_winding_70_150": float(unw[-1] - unw[0]),
    "drift_rate_rad_per_t": float(fit[0]),
    "fit_residual_rms": float(np.sqrt(np.mean(resid ** 2))),
    "segW_winding": float(unw[4] - unw[0]),
    "segF_winding": float(unw[-1] - unw[5]),
    "noise_context": "X7 dphi recovery error max 0.0218 rad; "
                     "drift recovery error max 0.0084 rad"}

# ---- D3: positions, shares, saddles, driver-carried series ----
_persist, tracks_all, _ = F.track_positions(series, t0=70.0,
                                            t1=150.0)
# keep the two tracks whose final-window means match the centres
def track_char(tr):
    ts = np.array(tr["ts"]); zs = np.array(tr["zs"])
    slope = float(np.polyfit(ts, zs, 1)[0]) if len(ts) >= 3 else 0.0
    rng = float(zs.max() - zs.min())
    if rng <= bars["RANGE_BAR"] and abs(slope) * 80 <= 1.0:
        ch = "STATIONARY"
    elif rng > bars["RANGE_BAR"] and abs(slope) * 80 <= rng / 2:
        ch = "BREATHING"
    else:
        ch = "DRIFTING"
    return {"n_prints": len(tr["zs"]), "mean": float(zs.mean()),
            "range": rng, "slope_per_t": slope,
            "characterisation": ch,
            "series": [[float(t), float(z)]
                       for t, z in zip(tr["ts"], tr["zs"])]}
_longest = sorted(tracks_all, key=lambda tr: -len(tr["zs"]))[:4]
diag["D3_tracks_70_150"] = {
    "n_tracks_persistent_80pct": len(_persist),
    "note": "no maxima track persists in >=80% of [70,150] prints"
            if not _persist else "persistent tracks present",
    "longest_tracks": [track_char(tr) for tr in _longest]}

shares = [F.window_power_shares(series, c, halfwidth) for c in centres]
ts_all = sorted(series)
diag["D3_window_power_share"] = {
    "times": ts_all,
    "left": [shares[0][t] for t in ts_all],
    "right": [shares[1][t] for t in ts_all]}

# per-print saddle between the two strongest maxima (frozen formula)
saddle_series = []
for t in ts_all:
    if t < 70.0:
        continue
    vals = np.abs(series[t])
    pk = find_slice_maxima(vals)
    if len(pk) < 2:
        saddle_series.append([t, None])
        continue
    p1, p2 = pk[0], pk[1]
    lo, hi = min(p1["imax"], p2["imax"]), max(p1["imax"], p2["imax"])
    sad = float(np.min(vals[lo + 1:hi])) if hi - lo >= 2 \
        else float(min(p1["amp"], p2["amp"]))
    saddle_series.append([t, sad / (0.5 * (p1["amp"] + p2["amp"]))])
diag["D3_saddle_strongest_two"] = saddle_series
fin_sad = [s for t, s in saddle_series if t >= 120.0 and s is not None]
diag["D3_saddle_final_window"] = {
    "median": float(np.median(fin_sad)),
    "min": float(np.min(fin_sad)), "max": float(np.max(fin_sad))}

# driver-carried C2CEN / C2PSHARE / t= half-charge series
cen_re = re.compile(r"C2CEN t=([\d.]+) zbar_L=([-\d.]+) "
                    r"zbar_R=([-\d.]+) sep_CoC=([-\d.]+) "
                    r"Q_L=([-\d.]+) Q_R=([-\d.]+)")
ps_re = re.compile(r"C2PSHARE t=([\d.]+) n=(\d+) (.*)$")
pk_re = re.compile(r"z_(\d+)=([-\d.]+) share_\d+=([-\d.]+)")
c2cen, c2pshare = [], []
with open(PATH) as fh:
    for line in fh:
        m = cen_re.search(line)
        if m:
            c2cen.append([float(x) for x in m.groups()])
            continue
        m = ps_re.search(line)
        if m:
            peaks = [[float(z), float(s)]
                     for _, z, s in pk_re.findall(m.group(3))]
            c2pshare.append({"t": float(m.group(1)),
                             "n": int(m.group(2)), "peaks": peaks})
diag["D3_C2CEN"] = c2cen
diag["D3_C2PSHARE"] = c2pshare

# ---- D4: failure-history data check (table in RESULTS; the
# measured part: C2PSHARE component counts over the run) ----
ns = [p["n"] for p in c2pshare]
fin = [p for p in c2pshare if p["t"] >= 120.0]
diag["D4_C2PSHARE_counts"] = {
    "n_prints": len(ns),
    "frac_prints_n>=3": float(np.mean([1.0 if n >= 3 else 0.0
                                       for n in ns])),
    "final_window_ns": [p["n"] for p in fin],
    "final_window_third_share_range":
        [(sorted([s for _, s in p["peaks"]], reverse=True)[2]
          if p["n"] >= 3 and len(p["peaks"]) >= 3 else None)
         for p in fin]}

with open(os.path.join(HERE, "fl335_diag.json"), "w") as fh:
    json.dump(diag, fh, indent=1, default=str)
print(json.dumps({k: diag[k] for k in
                  ("D2_tone_identity", "D1_phase_relation",
                   "D3_saddle_final_window", "D4_C2PSHARE_counts")},
                 indent=1, default=str))
print("D3 tracks: persistent =", diag["D3_tracks_70_150"]
      ["n_tracks_persistent_80pct"],
      "| longest:", [(t["characterisation"], round(t["range"], 2),
                      t["n_prints"]) for t in
                     diag["D3_tracks_70_150"]["longest_tracks"]])
print("diag json:", os.path.join(HERE, "fl335_diag.json"))
