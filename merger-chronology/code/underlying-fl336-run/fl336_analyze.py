#!/usr/bin/env python3
"""FL-336 classification read -- DESIGN-fl336-leg-e-longer-t-
2026-11-12.md s4.3. FL-335's analyser (fl335_analyze.py)
with ONLY the window adaptation frozen in the design:
SEG-W' [120,150), SEG-F' [150,180], F1' [150,165),
F2' [165,180]; the clause-(b) global read reproduced at
the FL-336 window (global_segF below -- A.pitch_segments
carries the FL-323 windows hardcoded); the tracker check
passing the FL-336 final window to A.persistent_positions;
the missing-times check at T=180. All machinery imported
UNMODIFIED from ../fl323-build (fl323_analyze +
p16field_classifier). Bars load from fl336_bars.json
(carried verbatim from FL-335, DESIGN-fl336 s5); absent
bars file -> fail closed, no read. Adaptation produced by
make_fl336_analyze.py (asserted transforms, diff filed in
BUILD-FL336.md)."""

import json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "fl323-build"))
import fl323_analyze as A            # frozen lineage machinery
from p16field_classifier import find_slice_maxima   # frozen

Z0, DZ = A.Z0, A.DZ
Z = Z0 + DZ * np.arange(101)
WIN_OPEN, FINAL_START, T_END = 70.0, 150.0, 180.0
PRESENCE_BAND = A.PRESENCE_BAND      # 0.3 (lineage)
PRESENCE_FLOOR = 0.10                # lineage presence floor
HALF_TOL = 0.30                      # half-presence pitch window
RESOL_DOMAIN = 0.42                  # lineage pitch-resolution domain
SADDLE_PLATEAU = 0.95                # frozen classifier constant
SADDLE_GENUINE = 0.80                # frozen classifier constant
TRACK_TOL = 1.5                      # frozen tracker tolerance


def load_bars():
    p = os.path.join(HERE, "fl336_bars.json")
    if not os.path.exists(p):
        raise SystemExit("fl336_bars.json absent -- bars not "
                         "frozen; no read (fail closed)")
    with open(p) as fh:
        return json.load(fh)


def seg_times(series_by_t, t0, t1, inclusive_end=False):
    return sorted(t for t in series_by_t
                  if t >= t0 and (t <= t1 if inclusive_end
                                  else t < t1))


def track_positions(series_by_t, t0=FINAL_START, t1=T_END,
                    tol=TRACK_TOL, frac=0.8):
    """FL-323 persistent_positions tracking, exposed per print.
    Same greedy +-tol tracking on finder maxima; returns tracks
    ({"ts": [...], "zs": [...]}) with presence >= frac of the
    window's prints, and ALL tracks for the diagnostic."""
    ts_all = seg_times(series_by_t, t0, t1, True)
    tracks = []
    for t in ts_all:
        pk = find_slice_maxima(np.abs(series_by_t[t]))
        zs = sorted(Z0 + float(p["idx"]) * DZ for p in pk)
        used = set()
        for z in zs:
            best, bd = None, tol + 1e-9
            for i, tr in enumerate(tracks):
                if i in used or not tr["zs"]:
                    continue
                d = abs(z - float(np.mean(tr["zs"][-3:])))
                if d < bd:
                    best, bd = i, d
            if best is None:
                tracks.append({"ts": [t], "zs": [z]})
                used.add(len(tracks) - 1)
            else:
                tracks[best]["ts"].append(t)
                tracks[best]["zs"].append(z)
                used.add(best)
    need = frac * len(ts_all)
    persistent = [tr for tr in tracks if len(tr["zs"]) >= need]
    persistent.sort(key=lambda tr: float(np.mean(tr["zs"])))
    return persistent, tracks, ts_all


def window_indices(centre, halfwidth):
    return np.where(np.abs(Z - centre) <= halfwidth + 1e-9)[0]


def windowed_read(series_by_t, centre, halfwidth):
    """Per-segment windowed pitch read (design s4.4)."""
    idx = window_indices(centre, halfwidth)
    out = {}
    for name, t0, t1, inc in (("SEG-W", 120.0, 150.0, False),
                              ("SEG-F", 150.0, 180.0, True),
                              ("F1", 150.0, 165.0, False),
                              ("F2", 165.0, 180.0, True)):
        ts = seg_times(series_by_t, t0, t1, inc)
        if len(ts) < 4:
            out[name] = {"count": 0, "components": [], "w": None,
                         "P": None, "times": ts, "dt": None}
            continue
        arr = np.stack([series_by_t[t][idx] for t in ts])
        dts = np.diff(ts)
        dt = float(dts[0])
        assert np.allclose(dts, dt), f"{name}: non-uniform cadence"
        cnt, comps = A.read_pitch(arr, dt)
        w, P = A.spectrum(arr, dt)
        out[name] = {"count": cnt, "components": comps, "w": w,
                     "P": P, "times": ts, "dt": dt}
    return out


def window_power_shares(series_by_t, centre, halfwidth):
    """Per-print slice-power share of the window (design s4.5)."""
    idx = window_indices(centre, halfwidth)
    out = {}
    for t in sorted(series_by_t):
        tot = float(np.sum(np.abs(series_by_t[t]) ** 2))
        out[t] = (float(np.sum(np.abs(series_by_t[t][idx]) ** 2))
                  / tot) if tot > 0 else 0.0
    return out


def block_coefficient(series_by_t, centre, halfwidth, ts, omega):
    """Complex coefficient of one window over one time block at
    omega (design s4.6): sum_t sum_z phi * hann(t) * e^{-i om (t-t0)}."""
    idx = window_indices(centre, halfwidth)
    arr = np.stack([series_by_t[t][idx] for t in ts])
    n = len(ts)
    hann = np.hanning(n)[:, None]
    ph = np.exp(-1j * omega * (np.array(ts) - ts[0]))[:, None]
    return complex(np.sum(arr * hann * ph))


def segF_phase(series_by_t, cL, cR, halfwidth, omega_ref,
               block=4):
    """Delta-phi per SEG-F block + drift/scatter (design s4.6)."""
    ts = seg_times(series_by_t, FINAL_START, T_END, True)
    blocks = [ts[i:i + block] for i in range(0, len(ts), block)]
    dphi, centres = [], []
    for b in blocks:
        if len(b) < 2:
            continue
        CL = block_coefficient(series_by_t, cL, halfwidth, b,
                               omega_ref)
        CR = block_coefficient(series_by_t, cR, halfwidth, b,
                               omega_ref)
        dphi.append(float(np.angle(CR * np.conj(CL))))
        centres.append(0.5 * (b[0] + b[-1]))
    dphi = np.array(dphi)
    unw = np.unwrap(dphi)
    drift = float(unw[-1] - unw[0]) if len(unw) >= 2 else 0.0
    scatter = 0.0
    if len(unw) >= 3:
        cf = np.polyfit(centres, unw, 1)
        resid = unw - np.polyval(cf, centres)
        scatter = float(np.sqrt(np.mean(resid ** 2)))
    return {"dphi_blocks": [float(x) for x in dphi],
            "block_centres": centres, "drift_total": drift,
            "scatter": scatter}


def saddle_ratios(series_by_t, tracks):
    """Per-adjacency median saddle ratio over the final window
    (Amendment A1 clause (f)): per print, each track's peak =
    finder maximum nearest its tracked z within +-1.5; ratio =
    min |phi| between the two peak indices / mean peak amp."""
    ts_all = seg_times(series_by_t, FINAL_START, T_END, True)
    n_adj = max(0, len(tracks) - 1)
    ratios = [[] for _ in range(n_adj)]
    for t in ts_all:
        vals = np.abs(series_by_t[t])
        peaks = find_slice_maxima(vals)
        pz = [(Z0 + float(p["idx"]) * DZ, p) for p in peaks]
        chosen = []
        for tr in tracks:
            zt = dict(zip(tr["ts"], tr["zs"])).get(t)
            if zt is None:
                chosen.append(None)
                continue
            cand = [(abs(z - zt), p) for z, p in pz
                    if abs(z - zt) <= TRACK_TOL + 1e-9]
            chosen.append(min(cand, key=lambda x: x[0])[1]
                          if cand else None)
        for i in range(n_adj):
            p1, p2 = chosen[i], chosen[i + 1]
            if p1 is None or p2 is None:
                continue
            lo, hi = min(p1["imax"], p2["imax"]), \
                max(p1["imax"], p2["imax"])
            saddle = float(np.min(vals[lo + 1:hi])) if hi - lo >= 2 \
                else float(min(p1["amp"], p2["amp"]))
            meanamp = 0.5 * (p1["amp"] + p2["amp"])
            if meanamp > 0:
                ratios[i].append(saddle / meanamp)
    out = []
    for r in ratios:
        out.append({"n_prints": len(r),
                    "frac_of_window": len(r) / len(ts_all),
                    "median": float(np.median(r)) if r else None,
                    "series_min": float(np.min(r)) if r else None,
                    "series_max": float(np.max(r)) if r else None})
    return out


def dominant(components):
    if not components:
        return None
    return max(components, key=lambda x: x[1])


def global_segF(series_by_t):
    """Adaptation (iii): the clause-(b) global SEG-F read on
    the FL-336 window [150,180] -- A.pitch_segments carries
    the FL-323 windows hardcoded, so its SEG-F entry is
    reproduced here construction-for-construction (seg_times
    + A.read_pitch + A.spectrum on the full slice)."""
    ts = seg_times(series_by_t, FINAL_START, T_END, True)
    if len(ts) < 4:
        return {"count": 0, "components": [], "w": None,
                "P": None, "times": ts, "n": len(ts), "dt": None}
    arr = np.stack([series_by_t[t] for t in ts])
    dts = np.diff(ts)
    dt = float(dts[0])
    assert np.allclose(dts, dt), "SEG-F': non-uniform cadence"
    cnt, comps = A.read_pitch(arr, dt)
    w, P = A.spectrum(arr, dt)
    return {"count": cnt, "components": comps, "w": w, "P": P,
            "times": ts, "n": len(ts), "dt": dt}


def analyze_core(series_by_t, bars):
    """The frozen grammar (design s5 + Amendment A1) on a parsed
    slice series. Returns the verdict dict."""
    out = {"n_cslice": len(series_by_t)}
    missing = [t for t in A.expected_times(10.0, 2.0, 70.0, 180.0)
               if t not in series_by_t]
    if missing:
        out.update(verdict="UNCLEAR",
                   failing_read="complex slice not carried at t = "
                   + ", ".join(f"{t:.1f}" for t in missing))
        return out
    tracks, _all_tracks, ts_fin = track_positions(series_by_t)
    centres = [float(np.mean(tr["zs"])) for tr in tracks]
    frozen = A.persistent_positions(series_by_t, FINAL_START, T_END)
    if len(frozen) != len(centres) or \
            any(abs(a - b) > 1e-9 for a, b in zip(frozen, centres)):
        out.update(verdict="UNCLEAR",
                   failing_read="tracker consistency check failed: "
                   "FL-336 tracking disagrees with the frozen "
                   "persistent_positions")
        return out
    out["persistent_positions"] = centres
    if not centres:
        out.update(verdict="UNCLEAR",
                   failing_read="no persistent position in the "
                   "final window")
        return out
    if len(centres) >= 2:
        seps = [centres[i + 1] - centres[i]
                for i in range(len(centres) - 1)]
        halfwidth = min(3.6, 0.45 * min(seps))
    else:
        halfwidth = 3.6
    out["window_halfwidth"] = halfwidth

    # ---- per-window reads + confirmation (design s5) ----
    windows = []
    for c, tr in zip(centres, tracks):
        rd = windowed_read(series_by_t, c, halfwidth)
        domF = dominant(rd["SEG-F"]["components"])
        info = {"centre": c,
                "reads": {k: {"count": v["count"],
                              "components": v["components"]}
                          for k, v in rd.items()},
                "track_range_final": float(max(tr["zs"])
                                           - min(tr["zs"])),
                "power_share_SEG-F": None}
        if domF is not None:
            ps = window_power_shares(series_by_t, c, halfwidth)
            tsF = seg_times(series_by_t, FINAL_START, T_END, True)
            info["power_share_SEG-F"] = float(
                np.mean([ps[t] for t in tsF]))
            info["dominant_SEG-F"] = [domF[0], domF[1]]
        windows.append((info, rd, domF))
    out["windows"] = [w[0] for w in windows]

    def half_present(rd, om):
        res = {}
        for h in ("F1", "F2"):
            res[h] = any(abs(w - om) <= HALF_TOL and s >= PRESENCE_FLOOR
                         for w, s in rd[h]["components"])
        return res

    confirmed, fail_a, fail_c = [], None, False
    for info, rd, domF in windows:
        c = info["centre"]
        if domF is None or domF[1] < bars["SHARE_DOM_BAR"]:
            fail_a = (f"position z={c:.2f} unconfirmed: SEG-F "
                      f"windowed dominant share "
                      f"{0.0 if domF is None else domF[1]:.3f} below "
                      f"the {bars['SHARE_DOM_BAR']} bar (clause i)")
            break
        presW = A.band_share(rd["SEG-W"]["w"], rd["SEG-W"]["P"],
                             domF[0]) if rd["SEG-W"]["P"] is not None \
            else 0.0
        info["presence_SEG-W"] = float(presW)
        if presW < PRESENCE_FLOOR:
            fail_a = (f"position z={c:.2f} unconfirmed: SEG-W "
                      f"presence {presW:.3f} below the 0.10 floor "
                      f"at its SEG-F pitch {domF[0]:.3f} (clause ii)")
            break
        hp = half_present(rd, domF[0])
        info["half_presence"] = hp
        if not hp["F1"] and not hp["F2"]:
            fail_a = (f"position z={c:.2f} unconfirmed: its tone "
                      f"is absent from both final halves "
                      f"(clause iii)")
            break
        if hp["F1"] != hp["F2"]:
            fail_c = True
        confirmed.append(info)
    if fail_a:
        out.update(verdict="UNCLEAR", failing_read=fail_a)
        return out
    if fail_c:
        out.update(verdict="UNCLEAR",
                   failing_read="confirmed count changes between "
                   "the final-window halves (clause c)")
        return out

    # ---- global-conflict check (clause b) ----
    glob = {"SEG-F": global_segF(series_by_t)}
    out["global_SEG-F"] = {"count": glob["SEG-F"]["count"],
                           "components": glob["SEG-F"]["components"]}
    doms = [w[0]["dominant_SEG-F"][0] for w in windows]
    for om, s in glob["SEG-F"]["components"]:
        if s >= PRESENCE_FLOOR and all(abs(om - d) > RESOL_DOMAIN
                                       for d in doms):
            out.update(verdict="UNCLEAR",
                       failing_read=f"global SEG-F component at "
                       f"omega={om:.3f} (share {s:.3f}) has no "
                       f"window home (clause b)")
            return out

    n = len(confirmed)
    # ---- connectivity (Amendment A1 clause f) ----
    if n >= 2:
        saddles = saddle_ratios(series_by_t, tracks)
        out["saddle_adjacencies"] = saddles
        states = []
        for sd in saddles:
            if sd["frac_of_window"] < 0.8 or sd["median"] is None:
                states.append("unresolved")
            elif sd["median"] >= SADDLE_PLATEAU:
                states.append("connected")
            elif sd["median"] <= SADDLE_GENUINE:
                states.append("separated")
            else:
                states.append("unresolved")
        out["saddle_states"] = states
        if all(s == "connected" for s in states):
            out.update(verdict="MERGED",
                       internal_class="MERGED (connected plateau)",
                       failing_read=None)
            return out
        if any(s != "separated" for s in states):
            out.update(verdict="UNCLEAR",
                       failing_read="saddle ratio in the frozen "
                       "classifier's unresolved band / mixed "
                       "connectivity (clause f); median ratios "
                       + ", ".join("None" if sd["median"] is None
                                   else f"{sd['median']:.3f}"
                                   for sd in saddles))
            return out

    if n == 1:
        out.update(verdict="MERGED", internal_class="MERGED",
                   failing_read=None)
        return out
    if n >= 3:
        out.update(verdict="FRAGMENTED",
                   internal_class="FRAGMENTED", failing_read=None)
        return out

    # ---- exactly 2: phase + held-pair clause (design s5) ----
    (iL, rdL, domL), (iR, rdR, domR) = windows[0], windows[1]
    omega_ref = 0.5 * (domL[0] + domR[0])
    phase = segF_phase(series_by_t, centres[0], centres[1],
                       halfwidth, omega_ref)
    phase["omega_ref"] = omega_ref
    out["phase_SEG-F"] = phase
    trL, trR = tracks[0], tracks[1]
    common = sorted(set(trL["ts"]) & set(trR["ts"]))
    if len(common) >= 3:
        zL = dict(zip(trL["ts"], trL["zs"]))
        zR = dict(zip(trR["ts"], trR["zs"]))
        sep_series = [zR[t] - zL[t] for t in common]
        slope = float(np.polyfit(common, sep_series, 1)[0])
    else:
        slope = 0.0
    out["separation_slope_final"] = slope
    separating = (max(iL["track_range_final"],
                      iR["track_range_final"]) > bars["RANGE_BAR"]
                  and slope > 0)
    if separating and abs(phase["drift_total"]) > bars["DRIFT_BAR"]:
        out.update(verdict="UNCLEAR",
                   failing_read="held-pair clause fails: tracks "
                   "separate across the final window (range "
                   f"{max(iL['track_range_final'], iR['track_range_final']):.2f} "
                   f"> {bars['RANGE_BAR']}, separation slope "
                   f"{slope:+.3f}) while the relative phase winds "
                   f"{phase['drift_total']:+.2f} rad beyond the "
                   f"{bars['DRIFT_BAR']} bar (clause d)")
        return out
    locked = (abs(phase["drift_total"]) <= bars["DRIFT_BAR"]
              and phase["scatter"] <= bars["SCATTER_BAR"])
    sub = "PAIR (phase-locked)" if locked else "PAIR (phase-drifting)"
    out.update(verdict="PAIR", internal_class=sub, failing_read=None)
    return out


def analyze(path, bars=None):
    if bars is None:
        bars = load_bars()
    series, diags = A.parse_log(path)
    out = {"tracker_independent_first": {
        "n_diag_lines": len(diags),
        "t0": {"t": diags[0][0], "Q": diags[0][1],
               "E": diags[0][2]} if diags else None,
        "final_diag": {"t": diags[-1][0], "Q": diags[-1][1],
                       "E": diags[-1][2]} if diags else None}}
    out.update(analyze_core(series, bars))
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "fl336_output.txt"
    out = analyze(path)
    outpath = os.path.join(HERE, "fl336_verdict.json")
    with open(outpath, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print("FL336 VERDICT:", out["verdict"],
          "(internal:", out.get("internal_class"), ")")
    if out.get("failing_read"):
        print("failing read:", out["failing_read"])
    print("verdict json:", outpath)
