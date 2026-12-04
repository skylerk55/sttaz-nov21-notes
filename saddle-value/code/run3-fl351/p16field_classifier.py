#!/usr/bin/env python3
"""P-16-FIELD fate classifier — DESIGN-p16-followup-fieldfate.md s3,
frozen at registration. Applied per diagnostic print to the axial
|phi| slice plus the half-space centre-of-charge separation.

Genuine maxima on the slice use the 1D analogue of the genuine
field peak-finder (p16why_peaks.py): a peak is a connected plateau
of slice points that are local maxima (>= both neighbours) with
amplitude >= PEAK_AMP = 0.30; a plateau counts once, position is
the amplitude-weighted centroid, amplitude the plateau maximum.
No half-space slot read is used anywhere.

Print classes (s3 step 4, closed list):
  MERGED    iff < 2 genuine maxima, or sep_peaks < 2.0, or
            saddle ratio >= 0.95.
  TWO-PEAK  iff >= 2 genuine maxima, sep_peaks >= 2.0, saddle
            ratio <= 0.80, and |sep_CoC - sep_peaks| <= 0.5.
  UNRESOLVED otherwise.

Leg fate over the final-25 t window (s3 step 5): CAPTURE iff
every window print is TWO-PEAK; MERGED iff every print is
MERGED; UNCLEAR otherwise.
"""
import numpy as np
from scipy import ndimage

PEAK_AMP = 0.30        # s3 step 1, inherited verbatim
CONTACT_SEP = 2.0      # s3 step 4 contact clause
SADDLE_PLATEAU = 0.95  # s3 step 4 plateau clause (P-16-WHY s4)
SADDLE_GENUINE = 0.80  # s3 step 4 revival criterion (P-16-WHY s4)
COC_BAR = 0.5          # s3 step 4 corroboration clause


def find_slice_maxima(vals, thresh=PEAK_AMP):
    """Genuine local maxima of a 1D axial |phi| slice.

    Returns list of dicts {idx (float, amp-weighted centroid in
    index units), imax (index of the run's max voxel), amp},
    sorted by descending amp."""
    vals = np.asarray(vals, dtype=float)
    mx = ndimage.maximum_filter(vals, size=3, mode="nearest")
    cand = (vals >= mx) & (vals >= thresh)
    lab, n = ndimage.label(cand)
    peaks = []
    for k in range(1, n + 1):
        idx = np.where(lab == k)[0]
        v = vals[idx]
        pos = float(np.sum(idx * v) / np.sum(v))
        peaks.append({"idx": pos, "imax": int(idx[int(np.argmax(v))]),
                      "amp": float(v.max()), "nvox": int(len(idx))})
    peaks.sort(key=lambda p: -p["amp"])
    return peaks


def classify_print(vals, ax, sep_coc):
    """Classify one diagnostic print per s3. vals: axial |phi|
    slice; ax: coordinate array (uniform); sep_coc: half-space
    centre-of-charge separation at the same print (may be None
    only if no charge read exists -- then a <= 0.80 saddle cannot
    corroborate and the print is UNRESOLVED by the s3 clause)."""
    vals = np.asarray(vals, dtype=float)
    ax = np.asarray(ax, dtype=float)
    dx = float(ax[1] - ax[0])
    peaks = find_slice_maxima(vals)
    out = {"n_maxima": len(peaks),
           "peaks": [{"z": float(ax[0] + p["idx"] * dx),
                      "amp": p["amp"]} for p in peaks],
           "sep_peaks": None, "saddle_ratio": None,
           "sep_coc": sep_coc, "class": None}
    if len(peaks) < 2:
        out["class"] = "MERGED"
        return out
    p1, p2 = peaks[0], peaks[1]
    z1, z2 = ax[0] + p1["idx"] * dx, ax[0] + p2["idx"] * dx
    sep = abs(z2 - z1)
    out["sep_peaks"] = float(sep)
    lo, hi = min(p1["imax"], p2["imax"]), max(p1["imax"], p2["imax"])
    if hi - lo >= 2:
        saddle = float(np.min(vals[lo + 1:hi]))
    else:
        saddle = float(min(p1["amp"], p2["amp"]))
    meanamp = 0.5 * (p1["amp"] + p2["amp"])
    ratio = saddle / meanamp if meanamp > 0 else None
    out["saddle_ratio"] = ratio
    if sep < CONTACT_SEP:
        out["class"] = "MERGED"
    elif ratio is not None and ratio >= SADDLE_PLATEAU:
        out["class"] = "MERGED"
    elif (ratio is not None and ratio <= SADDLE_GENUINE
          and sep_coc is not None and abs(sep_coc - sep) <= COC_BAR):
        out["class"] = "TWO-PEAK"
    else:
        out["class"] = "UNRESOLVED"
    return out


def leg_fate(print_classes):
    """s3 step 5 over the fate-window prints (closed list)."""
    if not print_classes:
        return "UNCLEAR"
    if all(c == "TWO-PEAK" for c in print_classes):
        return "CAPTURE"
    if all(c == "MERGED" for c in print_classes):
        return "MERGED"
    return "UNCLEAR"


def halfspace_sep_coc(qden, Z):
    """|zbar_R - zbar_L| from half-space charge centroids
    (C2 instrumentation definition: qden-weighted means over
    Z < 0 and Z > 0)."""
    qL = float(np.sum(qden[Z < 0]))
    qR = float(np.sum(qden[Z > 0]))
    if qL == 0.0 or qR == 0.0:
        return None
    zL = float(np.sum(qden[Z < 0] * Z[Z < 0]) / qL)
    zR = float(np.sum(qden[Z > 0] * Z[Z > 0]) / qR)
    return zR - zL
