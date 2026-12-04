#!/usr/bin/env python3
"""FL-323 analyser -- DESIGN-fl323-leg-e-fourth-attempt-2026-11-12.md
(incl. Amendment A1). Base machinery is FL-299's analyser
VERBATIM (pitch read, presence, leakage correction, the s5
grammar in classify()); FL-323 changes only (i) the expected
time set -- expected_times() below is the s3 grid contract's
single schedule function, the same arithmetic as the variant
driver's target scheduler; (ii) the compile step
(compile_case) mapping the lineage classes to this
registration's MERGED / PAIR / FRAGMENTED / UNCLEAR grammar
with the persistent-position refinement of Amendment A1.
Original FL-299 header follows.
---
FL-299 analyser -- DESIGN-fl299-leg-e-pitch-read-2026-11-11.md
s5 grammar (FL-066 s4 / FL-270 s5 carried clause by clause, with
the verdict carrier replaced by FL-296's certified
frequency-decomposition read transposed to the temporal pitch
axis, design s3). Frozen before any FL-299 run exists
(Nov 11, 2026).

The pitch read below is FL-296's read_freq with the axes
transposed (time in place of space) and nothing else altered:
Hann window, zero-pad x4, peaks of the power spectrum with
prominence >= 10% of the largest peak and separation >= 0.3,
band shares split at inter-peak minima of the spectrum.

Reads the variant driver's log (C2CSLICE complex-slice prints),
writes fl299_verdict.json beside it and prints the verdict.
C2PSHARE / C2ESHARE lines, if present, are parsed for the
descriptive record ONLY -- they carry no verdict weight
(design s2b).
"""
import json, math, os, re, sys

import numpy as np
from scipy.signal import find_peaks

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p16field_classifier import find_slice_maxima  # frozen, unmodified

WIN_OPEN = 70.0          # fragmentation window opens (frozen)
FINAL_START = 120.0      # final window = final 20% of T=150 (frozen)
SHARE_BAR = 0.10         # FL-066 s4 share threshold (frozen)
PRESENCE_BAND = 0.3      # A2: presence band half-width in omega
PRESENCE_FLOOR = 0.10    # A2: presence band-power floor (share floor)


def spectrum(series, dt):
    """The certified read's power spectrum for one segment:
    Hann window, zero-pad x4, z-summed |FFT|^2 (design s3)."""
    n = series.shape[0]
    npad = 4 * n
    win = np.hanning(n)[:, None]
    F = np.fft.fftshift(np.fft.fft(series * win, npad, axis=0), axes=0)
    w = np.fft.fftshift(np.fft.fftfreq(npad, dt)) * 2 * np.pi
    P = np.sum(np.abs(F) ** 2, axis=1)
    return w, P


def read_pitch(series, dt):
    """FL-296 read_freq, axes transposed. series: (nprints, nz)
    complex slice series over one segment at uniform cadence dt.
    Returns (count, [(omega, share), ...] sorted by omega)."""
    w, P = spectrum(series, dt)
    if P.max() <= 0:
        return 0, []
    dw = w[1] - w[0]
    pk, _ = find_peaks(P, prominence=0.10 * P.max(),
                       distance=max(1, int(round(0.3 / dw))))
    if len(pk) == 0:
        return 0, []
    pk = pk[np.argsort(w[pk])]
    bounds = [0]
    for i in range(len(pk) - 1):
        bounds.append(pk[i] + int(np.argmin(P[pk[i]:pk[i + 1] + 1])))
    bounds.append(len(P) - 1)
    es = np.array([P[bounds[i]:bounds[i + 1] + 1].sum()
                   for i in range(len(pk))])
    return len(pk), [(float(w[p]), float(s))
                     for p, s in zip(pk, es / P.sum())]


def band_share(w, P, om):
    """A2 presence statistic: fraction of the segment's total
    spectral energy within +-PRESENCE_BAND of omega om."""
    if P.sum() <= 0:
        return 0.0
    m = np.abs(w - om) <= PRESENCE_BAND
    return float(P[m].sum() / P.sum())


_LEAK_CACHE = {}


def leak_ratio(n, dt, om_from, om_to):
    """A3 measured null: for a pure tone at om_from read through
    the identical spectrum construction at (n, dt), the ratio
    band_share(om_to) / band_share(om_from) -- how much of a
    lone component's band power lands in the other band."""
    key = (n, round(dt, 9), round(om_from, 6), round(om_to, 6))
    if key not in _LEAK_CACHE:
        t = np.arange(n) * dt
        tone = np.exp(1j * om_from * t)[:, None].astype(complex)
        w, P = spectrum(tone, dt)
        own = band_share(w, P, om_from)
        _LEAK_CACHE[key] = (band_share(w, P, om_to) / own) if own > 0 \
            else 0.0
    return _LEAK_CACHE[key]


def presence_corrected(half, om_j, om_other):
    """A3 presence: component j's band share in the half,
    corrected for the other component's mainlobe leakage."""
    if half["P"] is None:
        return 0.0
    bs_j = band_share(half["w"], half["P"], om_j)
    bs_k = band_share(half["w"], half["P"], om_other)
    return bs_j - bs_k * leak_ratio(half["n"], half["dt"],
                                    om_other, om_j)


def _seg(series_by_t, t0, t1, inclusive_end=False):
    ts = sorted(t for t in series_by_t
                if t >= t0 and (t <= t1 if inclusive_end else t < t1))
    return ts


def pitch_segments(series_by_t):
    """Frozen segments (design s3): SEG-W [70,120), SEG-F
    [120,150], halves F1 [120,135), F2 [135,150]. Returns
    {name: {"count", "components", "w", "P", "times"}}."""
    out = {}
    for name, t0, t1, inc in (("SEG-W", 70.0, 120.0, False),
                              ("SEG-F", 120.0, 150.0, True),
                              ("F1", 120.0, 135.0, False),
                              ("F2", 135.0, 150.0, True)):
        ts = _seg(series_by_t, t0, t1, inc)
        if len(ts) < 4:
            out[name] = {"count": 0, "components": [], "w": None,
                         "P": None, "times": ts, "n": len(ts),
                         "dt": None}
        else:
            arr = np.stack([series_by_t[t] for t in ts])
            dts = np.diff(ts)
            dt = float(dts[0])
            assert np.allclose(dts, dt), f"{name}: non-uniform cadence"
            cnt, comps = read_pitch(arr, dt)
            w, P = spectrum(arr, dt)
            out[name] = {"count": cnt, "components": comps, "w": w,
                         "P": P, "times": ts, "n": len(ts), "dt": dt}
    return out


def classify(segW, segF, halfF1, halfF2, finder_final_counts):
    """DESIGN-fl299 s5 grammar (presence per Amendment A2).
    seg*/half*: pitch_segments entries. finder_final_counts:
    descriptive finder counts at every final-window print.
    Returns (verdict, failing_read_or_None, detail dict)."""
    cntW, compsW = segW["count"], segW["components"]
    cntF, compsF = segF["count"], segF["components"]
    detail = {"count_SEG-W": cntW, "count_SEG-F": cntF,
              "components_SEG-F": compsF, "components_SEG-W": compsW}
    # s5a fence: pitch 1 against unanimous spatial >= 2.
    fence = (cntF == 1 and len(finder_final_counts) > 0
             and all(c >= 2 for c in finder_final_counts))
    detail["fence_fired"] = bool(fence)
    if fence:
        return ("STILL UNCLASSIFIABLE",
                "pitch count 1 against unanimous spatial count >= 2 "
                "over the final window -- pitch-identical fragments "
                "not excluded", detail)
    if cntF >= 2:
        two = sorted(compsF, key=lambda x: -x[1])[:2]
        detail["two_strongest_SEG-F"] = two
        if all(s >= SHARE_BAR for _, s in two):
            (om_a, _), (om_b, _) = two[0], two[1]

            def present(om_j, om_k, half):
                return presence_corrected(half, om_j, om_k) \
                    >= PRESENCE_FLOOR
            detail["presence_corrected"] = {
                f"{om:.3f}": [presence_corrected(halfF1, om, other),
                              presence_corrected(halfF2, om, other)]
                for om, other in ((om_a, om_b), (om_b, om_a))}
            missing = [om for om, other in ((om_a, om_b), (om_b, om_a))
                       if not (present(om, other, halfF1)
                               and present(om, other, halfF2))]
            if missing:
                return ("STILL UNCLASSIFIABLE",
                        "component not persistent across the final "
                        f"window (omega={missing[0]:.3f} absent from a "
                        "final half)", detail)
            return ("FRAGMENTED", None, detail)
        return ("STILL UNCLASSIFIABLE",
                "two-strongest pitch share below 0.10 on SEG-F "
                f"(shares {[round(s, 6) for _, s in two]})", detail)
    if cntF == 1 and cntW == 1:
        return ("SINGLE", None, detail)
    if cntF == 1 and cntW >= 2:
        return ("MERGED-LATE", None, detail)
    return ("STILL UNCLASSIFIABLE",
            f"no clause matched (SEG-W count {cntW}, SEG-F count "
            f"{cntF})", detail)


CSLICE_RE = re.compile(r"C2CSLICE t=([\d.]+) axis=z x=0 y=0 re=(.*?) im=(.*)$")
DIAG_RE = re.compile(r"t=([\d.]+) Q=([-\d.]+) E=([-\d.]+)")


def parse_log(path):
    series = {}
    diags = []
    with open(path) as fh:
        for line in fh:
            m = CSLICE_RE.search(line)
            if m:
                t = float(m.group(1))
                re_v = np.array([float(x) for x in m.group(2).split()])
                im_v = np.array([float(x) for x in m.group(3).split()])
                series[t] = re_v + 1j * im_v
                continue
            m = DIAG_RE.search(line)
            if m and "C2" not in line:
                diags.append((float(m.group(1)), float(m.group(2)),
                              float(m.group(3))))
    return series, diags


def expected_times(coarse=10.0, fine=2.0, win_start=70.0, T=150.0):
    """THE schedule function (DESIGN-fl323 s3 grid contract).
    The variant driver's target scheduler computes the same
    set from the same argv; grid_contract.py asserts the two
    agree and that a driver-format log parses against this set.
    There is no second hand-written time list anywhere."""
    ts = []
    t = 0.0
    while t < win_start - 1e-9:
        ts.append(round(t, 10)); t += coarse
    t = win_start
    while t < T - 1e-9:
        ts.append(round(t, 10)); t += fine
    ts.append(round(T, 10))
    return sorted(set(ts))


Z0, DZ = -15.0, 0.3   # slice grid (driver ax: -L..L at dx)


def persistent_positions(series_by_t, t0=120.0, t1=150.0,
                         tol=1.5, frac=0.8):
    """Persistent descriptive-finder positions over the final
    window (Amendment A1): maxima positions per print (frozen
    p16field_classifier on |phi|), greedily tracked across
    prints within +-tol; a track is persistent if present in
    >= frac of the window's prints. Returns sorted centres."""
    ts = _seg(series_by_t, t0, t1, True)
    if not ts:
        return []
    tracks = []   # each: {"zs": [...], "n": int}
    for t in ts:
        pk = find_slice_maxima(np.abs(series_by_t[t]))
        zs = sorted(Z0 + float(p["idx"]) * DZ for p in pk)
        used = set()
        for z in zs:
            best, bd = None, tol + 1e-9
            for i, tr in enumerate(tracks):
                if i in used:
                    continue
                d = abs(z - float(np.mean(tr["zs"][-3:])))
                if d < bd:
                    best, bd = i, d
            if best is None:
                tracks.append({"zs": [z], "n": 1})
                used.add(len(tracks) - 1)
            else:
                tracks[best]["zs"].append(z)
                tracks[best]["n"] += 1
                used.add(best)
    need = frac * len(ts)
    return sorted(float(np.mean(tr["zs"]))
                  for tr in tracks if tr["n"] >= need)


def compile_case(segW, segF, halfF1, halfF2, finder_final_counts,
                 positions):
    """DESIGN-fl323 s5 + Amendment A1 compile: frozen lineage
    classify() first; then the brief-grammar mapping with the
    persistent-position refinement on pitch-resolved reads
    only. Returns (verdict, internal_class, failing, detail)."""
    internal, failing, detail = classify(
        segW, segF, halfF1, halfF2, finder_final_counts)
    detail["persistent_positions"] = positions
    detail["internal_class"] = internal
    if internal == "STILL UNCLASSIFIABLE":
        return "UNCLEAR", internal, failing, detail
    if internal == "SINGLE":
        return "MERGED", internal, failing, detail
    if internal == "MERGED-LATE":
        detail["merged_late"] = True
        return "MERGED", internal, failing, detail
    if internal == "FRAGMENTED":
        # pitch-resolved read (lineage sense): refine by the
        # persistent-position count (A1).
        if len(positions) >= 3:
            return "FRAGMENTED", internal, failing, detail
        return "PAIR", internal, failing, detail
    return "UNCLEAR", internal, f"unmapped internal class {internal}", detail


def analyze(path):
    series, diags = parse_log(path)
    missing = [t for t in expected_times() if t not in series]
    if missing:
        verdict, failing = ("UNCLEAR",
                            "complex slice not carried at t = "
                            + ", ".join(f"{t:.1f}" for t in missing))
        return {"verdict": verdict, "failing_read": failing,
                "n_cslice": len(series)}
    segs = pitch_segments(series)
    finder_final = []
    for t in _seg(series, FINAL_START, 150.0, True):
        finder_final.append(len(find_slice_maxima(np.abs(series[t]))))
    positions = persistent_positions(series)
    verdict, internal, failing, detail = compile_case(
        segs["SEG-W"], segs["SEG-F"], segs["F1"], segs["F2"],
        finder_final, positions)
    out = {"verdict": verdict, "internal_class": internal,
           "failing_read": failing,
           "n_cslice": len(series),
           "finder_final_counts": finder_final,
           "segments": {k: {"count": v["count"],
                            "components": v["components"]}
                        for k, v in segs.items()},
           "detail": detail}
    if diags:
        out["final_diag"] = {"t": diags[-1][0], "Q": diags[-1][1],
                             "E": diags[-1][2]}
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "fl323_output.txt"
    out = analyze(path)
    outpath = os.path.join(os.path.dirname(os.path.abspath(path)),
                           "fl323_verdict.json")
    with open(outpath, "w") as fh:
        json.dump(out, fh, indent=1)
    print("FL323 VERDICT:", out["verdict"], "(internal:", out.get("internal_class"), ")")
    if out.get("failing_read"):
        print("failing read:", out["failing_read"])
    print("segments:", json.dumps(out.get("segments", {})))
    print("verdict json:", outpath)
