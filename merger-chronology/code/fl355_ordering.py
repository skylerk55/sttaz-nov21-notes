"""FL-355 -- event ordering: lock vs saddle vs tone (desk).

Reads ONLY existing judged products (BUILD-FL355.md registers the
event definitions and thresholds on its face before this run):
  ../fl335-build/fl335_diag.json, fl335_verdict.json
  ../fl336-build/harvest-v2/fl336_output.txt
Produces fl355_numbers.json -- an ordering MEASUREMENT. Re-judges
nothing. The P-10 arm is gated (no P-10 harvest on disk) and is
recorded, not run.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOCK_TOL = 0.11      # FL-337 frozen, priced (5x dphi noise 0.0218)
PITCH_TOL = 0.1      # FL-335 frozen


def first_crossing(series, thresh):
    """series: [(t, v|None)] -> first t with v >= thresh, else None."""
    for t, v in series:
        if v is not None and v >= thresh:
            return t
    return None


def first_sustained(series, thresh, tmin):
    """First t >= tmin with v >= thresh and no later v < thresh."""
    cand = None
    for t, v in series:
        if t < tmin or v is None:
            continue
        if v >= thresh:
            if cand is None:
                cand = t
        else:
            cand = None
    return cand


def first_block_locked(blocks, tol=LOCK_TOL):
    for b in blocks:
        if abs(b["dphi"]) <= tol:
            return b["centre_t"]
    return None


def selftest():
    blocks = [{"centre_t": 74.0, "dphi": 0.4},
              {"centre_t": 84.0, "dphi": 0.05},
              {"centre_t": 94.0, "dphi": 0.01}]
    assert first_block_locked(blocks) == 84.0
    s = [(70.0, 0.2), (72.0, 0.85), (74.0, 0.5), (76.0, 0.97),
         (78.0, 0.99)]
    assert first_crossing(s, 0.80) == 72.0
    assert first_crossing(s, 0.95) == 76.0
    assert first_sustained(s, 0.80, 70.0) == 76.0
    assert first_sustained(s, 0.95, 70.0) == 76.0
    out = {"selftest": "PASS", "cases": 5,
           "note": "extractors recover planted crossing times exactly"}
    with open(os.path.join(HERE, "fl355_license.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("FL355 SELFTEST: PASS")
    return out


def main():
    if "--selftest" in sys.argv:
        return selftest()
    diag = json.load(open(os.path.join(ROOT, "fl335-build",
                                       "fl335_diag.json")))
    verd = json.load(open(os.path.join(ROOT, "fl335-build",
                                       "fl335_verdict.json")))
    events = {}

    # E-LOCK / E-TONE from FL-335's own diagnostic products
    events["E_LOCK_first_block_centre"] = first_block_locked(
        diag["D1_phase_relation"]["blocks"])
    events["E_LOCK_fence"] = ("windowed read opens at t=70; lock is "
                              "already exact at the first block, so "
                              "the true lock time is <= 74 (block "
                              "centre) and unresolvable earlier")
    events["E_LOCK_max_abs_dphi_all_blocks"] = max(
        abs(b["dphi"]) for b in diag["D1_phase_relation"]["blocks"])
    tone = {}
    for seg in ("SEG-W", "SEG-F", "F1", "F2"):
        d2 = diag["D2_tone_identity"][seg]
        tone[seg] = {"abs_diff": d2["abs_diff"],
                     "identical_within_PITCH_TOL":
                     d2["identical_within_PITCH_TOL"]}
    events["E_TONE_segments"] = tone
    events["E_TONE_earliest_segment"] = (
        "SEG-W [70,120): tone identity holds over the whole earliest "
        "segment (abs diff 0.0 <= 0.1); convergence time <= 70 at "
        "segment resolution -- no finer tone series exists")

    # E-CREST: central track in D3 longest tracks
    crest = None
    for tr in diag["D3_tracks_70_150"]["longest_tracks"]:
        if abs(tr["mean"]) <= 1.0:
            crest = {"first_t": tr["series"][0][0],
                     "n_prints": tr["n_prints"], "mean": tr["mean"],
                     "range": tr["range"],
                     "characterisation": tr["characterisation"]}
    events["E_CREST_central"] = crest

    # E-SADDLE from D3 per-print series
    saddle = [(t, v) for t, v in diag["D3_saddle_strongest_two"]]
    events["E_SADDLE_080_first"] = first_crossing(saddle, 0.80)
    events["E_SADDLE_095_first"] = first_crossing(saddle, 0.95)
    events["E_SADDLE_080_sustained_from120"] = first_sustained(
        saddle, 0.80, 120.0)
    events["E_SADDLE_095_sustained_from120"] = first_sustained(
        saddle, 0.95, 120.0)
    events["E_SADDLE_at_120"] = [v for t, v in saddle if t == 120.0]
    events["E_SADDLE_final_window"] = diag["D3_saddle_final_window"]

    # FL-336 continuation: C2CEN + driver peaks, parsed from harvest
    txt = open(os.path.join(ROOT, "fl336-build", "harvest-v2",
                            "fl336_output.txt")).read()
    coc = [(float(a), float(b)) for a, b in re.findall(
        r"C2CEN t=([\d.]+) .*?sep_CoC=([\d.]+)", txt)]
    win = [(t, s) for t, s in coc if 150.0 <= t <= 180.0]
    tmin, smin = min(win, key=lambda p: p[1])
    events["E_COC_MIN_150_180"] = {"t": tmin, "sep_CoC": smin}
    events["E_COC_first_le_3"] = next(
        (t for t, s in win if s <= 3.0), None)
    events["E_COC_at_150"] = win[0][1] if win else None
    peaks = [(float(a), float(b)) for a, b in re.findall(
        r"t=([\d.]+) Q=[\d.]+ .*?sep=([\d.]+) cen_z", txt)]
    pwin = [(t, s) for t, s in peaks if 150.0 <= t <= 180.0]
    events["E_PEAK_SEP_at_150"] = pwin[0][1] if pwin else None
    events["E_PEAK_SEP_min_150_180"] = min(s for _, s in pwin)

    # t=0 cross-check (FL-146): both harvests share the frozen config
    events["crosscheck_t0"] = {
        "fl335_verdict_t0": verd["tracker_independent_first"]["t0"],
        "fl336_coc_t0": coc[0]}

    events["P10_arm"] = ("GATED: P-10 not complete, no harvest on "
                         "disk; arm not run, no P-10 number reported")
    events["ordering_summary"] = [
        "phase lock: already exact at first block (centre t=74, "
        "window opens t=70)",
        "tone identity: holds over the whole earliest segment "
        "SEG-W [70,120)",
        "central crest: first appears t=%s" % (
            crest["first_t"] if crest else None),
        "saddle reaches 0.80 at t=%s, 0.95 at t=%s (first "
        "crossings); sustained >=0.95 from t=%s" % (
            events["E_SADDLE_080_first"], events["E_SADDLE_095_first"],
            events["E_SADDLE_095_sustained_from120"]),
        "charge-centre convergence still running at T=150: sep_CoC "
        "minimum %s at t=%s in the FL-336 continuation, rebounding "
        "after -- connectivity/convergence is the LAST event, "
        "still unfinished at T=180" % (smin, tmin)]
    with open(os.path.join(HERE, "fl355_numbers.json"), "w") as f:
        json.dump(events, f, indent=1)
    print(json.dumps(events, indent=1))
    print("FL355 DONE -> fl355_numbers.json")


if __name__ == "__main__":
    main()
