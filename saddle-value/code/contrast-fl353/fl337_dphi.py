#!/usr/bin/env python3
"""FL-337 PRIMARY READ: the Delta-phi verdict module --
DESIGN-fl337-leg-e-asymmetric-perturbation-2026-11-12.md
s4-s5 (FROZEN Nov 12, 2026, before any build or run).

Question: with a delta = +0.50 rad phase offset injected on
one lump at t=0, does the pair's relative phase return to
~0 (LOCKED -- the FL-335 zero was dynamical), stay at its
offset (HOLDS OFFSET -- the zero was a symmetry artefact),
or wind (DRIFTING -- no lock)?

Machinery: FL-335's block coefficients / windowed reads /
tracker, imported from the package's byte-identical
fl335_analyze.py copy (itself importing fl323_analyze
UNMODIFIED). Block structure per design s4: [70,120) in
5-print blocks (SEG-W: 5 blocks), [120,150] in 4-print
blocks (SEG-F: 4 blocks) -- 9 blocks over [70,150], the
same blocking FL-335 Arm 2 measured.

Quantities (frozen): dphi_early = circular mean of the
first two blocks; dphi_F = circular mean over the SEG-F
blocks; W = total unwrapped winding over [70,150]; S =
RMS residual of the unwrapped series against its best-fit
line (the machinery's scatter, as FL-335 D1 reported it).

Bars (frozen, priced from FL-335's licence noise -- dphi
error <= 0.0218 rad): LOCK_TOL 0.11 (5.0x), OFFSET_MIN
0.25 (11x), WIND_BAR 0.50 (FL-335 DRIFT_BAR carried),
SCATTER_BAR 0.35 (FL-335's carried).

Grammar, evaluated in the design's order:
  LOCKED:        |dphi_F| <= LOCK_TOL (circular) AND
                 |W| <= WIND_BAR AND S <= SCATTER_BAR
  HOLDS OFFSET:  circ-dist(dphi_F, dphi_early) <= LOCK_TOL
                 AND |dphi_F| >= OFFSET_MIN (circular) AND
                 |W| <= WIND_BAR AND S <= SCATTER_BAR
  DRIFTING:      |W| > WIND_BAR AND the best-fit drift
                 sign agrees between [70,110] and [110,150]
  UNCLEAR:       anything else (incl. partial relaxation,
                 tracker != 2 lumps, unconfirmed tones).
"""
import json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "fl323-build"))
import fl323_analyze as A            # frozen lineage machinery
import fl335_analyze as F            # byte-identical FL-335 copy

DELTA_INJ = 0.50
LOCK_TOL = 0.11
OFFSET_MIN = 0.25
WIND_BAR = 0.50
SCATTER_BAR = 0.35
WIN_OPEN, T_END = 70.0, 150.0


def circ_mean(angles):
    a = np.asarray(angles, dtype=float)
    return float(np.angle(np.mean(np.exp(1j * a))))


def circ_dist(a, b):
    return float((float(a) - float(b) + np.pi) % (2 * np.pi) - np.pi)


def dphi_blocks(series_by_t, cL, cR, halfwidth, omega_ref):
    """The 9 frozen blocks over [70,150]: SEG-W [70,120) in
    5-print blocks, SEG-F [120,150] in 4-print blocks; each
    block's dphi = arg(C_R * conj(C_L)) from FL-335's block
    coefficients at the common reference pitch."""
    out = []
    for t0, t1, inc, bsz in ((70.0, 120.0, False, 5),
                             (120.0, 150.0, True, 4)):
        ts = F.seg_times(series_by_t, t0, t1, inc)
        for i in range(0, len(ts), bsz):
            b = ts[i:i + bsz]
            if len(b) < 2:
                continue
            CL = F.block_coefficient(series_by_t, cL, halfwidth,
                                     b, omega_ref)
            CR = F.block_coefficient(series_by_t, cR, halfwidth,
                                     b, omega_ref)
            out.append((0.5 * (b[0] + b[-1]),
                        float(np.angle(CR * np.conj(CL)))))
    return out


def dphi_quantities(series_by_t, cL, cR, halfwidth, omega_ref):
    blocks = dphi_blocks(series_by_t, cL, cR, halfwidth, omega_ref)
    if len(blocks) < 4:
        return None
    centres = np.array([c for c, _ in blocks])
    dphi = np.array([v for _, v in blocks])
    early = circ_mean(dphi[:2])
    segf = [v for c, v in blocks if c >= 120.0]
    if len(segf) < 2:
        return None
    final = circ_mean(segf)
    unw = np.unwrap(dphi)
    W = float(unw[-1] - unw[0])
    cf = np.polyfit(centres, unw, 1)
    S = float(np.sqrt(np.mean((unw - np.polyval(cf, centres)) ** 2)))
    def slope(mask):
        if mask.sum() < 2:
            return 0.0
        return float(np.polyfit(centres[mask], unw[mask], 1)[0])
    s1 = slope(centres <= 110.0)
    s2 = slope(centres > 110.0)
    return {"blocks": [(float(c), float(v)) for c, v in blocks],
            "dphi_early": early, "dphi_F": final, "W": W, "S": S,
            "slope_70_110": s1, "slope_110_150": s2,
            "omega_ref": float(omega_ref)}


def grammar(q):
    """The frozen s5 grammar, in the design's order."""
    if abs(circ_dist(q["dphi_F"], 0.0)) <= LOCK_TOL \
            and abs(q["W"]) <= WIND_BAR and q["S"] <= SCATTER_BAR:
        return "LOCKED", None
    if abs(circ_dist(q["dphi_F"], q["dphi_early"])) <= LOCK_TOL \
            and abs(circ_dist(q["dphi_F"], 0.0)) >= OFFSET_MIN \
            and abs(q["W"]) <= WIND_BAR and q["S"] <= SCATTER_BAR:
        return "HOLDS OFFSET", None
    if abs(q["W"]) > WIND_BAR \
            and q["slope_70_110"] * q["slope_110_150"] > 0:
        return "DRIFTING", None
    return "UNCLEAR", ("no grammar clause matched: dphi_F "
                       f"{q['dphi_F']:+.3f}, dphi_early "
                       f"{q['dphi_early']:+.3f}, W {q['W']:+.3f}, "
                       f"S {q['S']:.3f}")


def dphi_verdict(series_by_t):
    """Primary read on a parsed slice series. Returns the
    verdict dict (verdict + all measured quantities)."""
    tracks, _all, _ts = F.track_positions(series_by_t)
    centres = [float(np.mean(tr["zs"])) for tr in tracks]
    if len(centres) != 2:
        return {"verdict": "UNCLEAR",
                "failing_read": "primary read needs exactly two "
                f"persistent lumps in [120,150], found "
                f"{len(centres)}: {centres}"}
    halfwidth = min(3.6, 0.45 * (centres[1] - centres[0]))
    rdL = F.windowed_read(series_by_t, centres[0], halfwidth)
    rdR = F.windowed_read(series_by_t, centres[1], halfwidth)
    domL = F.dominant(rdL["SEG-F"]["components"])
    domR = F.dominant(rdR["SEG-F"]["components"])
    if domL is None or domR is None:
        return {"verdict": "UNCLEAR",
                "failing_read": "a window has no SEG-F dominant "
                "tone -- reference pitch undefined"}
    omega_ref = 0.5 * (domL[0] + domR[0])
    q = dphi_quantities(series_by_t, centres[0], centres[1],
                        halfwidth, omega_ref)
    if q is None:
        return {"verdict": "UNCLEAR",
                "failing_read": "insufficient phase blocks over "
                "[70,150]"}
    verdict, failing = grammar(q)
    out = {"verdict": verdict, "failing_read": failing,
           "centres": centres, "window_halfwidth": halfwidth}
    out.update(q)
    return out


def analyze(path):
    series, diags = A.parse_log(path)
    out = {"tracker_independent_first": {
        "n_diag_lines": len(diags),
        "t0": {"t": diags[0][0], "Q": diags[0][1],
               "E": diags[0][2]} if diags else None,
        "final_diag": {"t": diags[-1][0], "Q": diags[-1][1],
                       "E": diags[-1][2]} if diags else None},
        "n_cslice": len(series)}
    missing = [t for t in A.expected_times() if t not in series]
    if missing:
        out.update(verdict="UNCLEAR",
                   failing_read="complex slice not carried at t = "
                   + ", ".join(f"{t:.1f}" for t in missing))
        return out
    out.update(dphi_verdict(series))
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "fl337_output.txt"
    out = analyze(path)
    outpath = os.path.join(HERE, "fl337_dphi_verdict.json")
    with open(outpath, "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print("FL337 DPHI VERDICT:", out["verdict"])
    if out.get("failing_read"):
        print("failing read:", out["failing_read"])
    for k in ("dphi_early", "dphi_F", "W", "S"):
        if k in out:
            print(f"  {k} = {out[k]:+.4f}" if isinstance(out[k], float)
                  else f"  {k} = {out[k]}")
    print("verdict json:", outpath)
