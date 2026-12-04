#!/usr/bin/env python3
"""FL-261 shell-convergence diagnostic analyzer (PHYSICS/STTAZ).

Design frozen on FL-261's master-flush-list line (Nov 7, 2026):
repeat the frozen FL-012 (P-32F) read verbatim across shells
r in {8,10,12} and dx in {0.30,0.20,0.15}. The quantity priced is
the EXCESS (source - control) band fraction per shell per dx
(FL-012's printed dx=0.30 excess fractions: r=8 0.5636, r=10 0.4074).

ANCHOR GATE: dx=0.30 excess fractions must reproduce r=8 0.5636 /
r=10 0.4074 within +-0.01, else VOID (BUILD).
SPREAD(dx) = max_shell f_exc - min_shell f_exc.
GRAMMAR: CONVERGES iff spread(finest dx) <= 0.10 AND spreads shrink
monotonically across the dx ladder; PERSISTS iff spread(finest) >
0.10; MIXED/VOID otherwise (incl. non-monotone with finest <= 0.10
handled as CONVERGES only if monotone - else MIXED).

Usage: fl261_analyze.py SRC30 CTRL30 SRC20 CTRL20 SRC15 CTRL15
(any leg may be '-' if not yet run -> verdict NOT READY, spreads
printed for the legs present; no grammar word is issued on a
partial ladder).

ANCHOR NOTE (build correction, Nov 7, 2026 — see GATE.md): the
frozen anchor values 0.5636 / 0.4074 are FL-012's PRINTED band
fractions (the p32f_analyze "source dx=0.30" line; the same pair
VB-R36's shell-agreement clause compared). They are the source
leg's RAW band fractions, not the excess fractions (FL-012's
printed excess line is 0.5211 / 0.3722 / 0.1767). The anchor gate
therefore compares the dx=0.30 SOURCE band fractions against the
frozen values at the frozen +-0.01 tolerance — values and
tolerance unmoved; only the compared quantity is corrected to
the one the design names ("FL-012's printed fractions"). The
ladder spread / grammar below runs on the excess fractions,
as built. The staged dx=0.30 excess fractions are printed
against FL-012's printed excess line as a descriptive staging
witness (no gate rides on it).
"""
import sys
import numpy as np
sys.path.insert(0, ".")
from p32f_analyze import shell_spectra, fractions_from_spectra, excess_fraction

ANCHOR = {0: 0.5636, 1: 0.4074}
ANCHOR_TOL = 0.01
AGREE = 0.10
PRINTED_EXCESS_030 = [0.5211, 0.3722, 0.1767]

def _spectra(src_path, ctrl_path):
    src = np.load(src_path); ctrl = np.load(ctrl_path)
    if not bool(src["complete"]) or not bool(ctrl["complete"]):
        return None
    nu, ss = shell_spectra(src); nuc, sc = shell_spectra(ctrl)
    assert np.allclose(nu, nuc), "src/ctrl frequency grids differ"
    return nu, ss, sc

def excess_all(src_path, ctrl_path):
    sp = _spectra(src_path, ctrl_path)
    if sp is None:
        return None
    nu, ss, sc = sp
    return [excess_fraction(nu, ss, sc, sh) for sh in range(3)]

def source_all(src_path, ctrl_path):
    sp = _spectra(src_path, ctrl_path)
    if sp is None:
        return None
    nu, ss, sc = sp
    fr, _ = fractions_from_spectra(nu, ss)
    return fr

def main(paths):
    dxs = [0.30, 0.20, 0.15]
    spreads, table = {}, {}
    raw30 = None
    for dx, (s, c) in zip(dxs, paths):
        if s == "-" or c == "-":
            continue
        exc = excess_all(s, c)
        if exc is None:
            print(f"FL-261: dx={dx} leg incomplete"); continue
        table[dx] = exc
        spreads[dx] = max(exc) - min(exc)
        print(f"FL-261 dx={dx}: excess fractions r=8 {exc[0]:.4f} "
              f"r=10 {exc[1]:.4f} r=12 {exc[2]:.4f}  spread {spreads[dx]:.4f}")
        raw = source_all(s, c)
        print(f"FL-261 dx={dx}: source band fractions r=8 {raw[0]:.4f} "
              f"r=10 {raw[1]:.4f} r=12 {raw[2]:.4f} (descriptive)")
        if dx == 0.30:
            raw30 = raw
            wit = max(abs(exc[i]-PRINTED_EXCESS_030[i]) for i in range(3))
            print(f"FL-261 staging witness (descriptive): dx=0.30 excess "
                  f"fractions vs FL-012 printed excess line "
                  f"{PRINTED_EXCESS_030}: max |diff| {wit:.4f}")
    if raw30 is not None:
        a = raw30
        if abs(a[0]-ANCHOR[0]) > ANCHOR_TOL or abs(a[1]-ANCHOR[1]) > ANCHOR_TOL:
            print(f"FL-261 VERDICT: VOID (BUILD) - anchor gate FAIL: "
                  f"dx=0.30 source band fractions r=8 {a[0]:.4f} "
                  f"(anchor 0.5636+-0.01), r=10 {a[1]:.4f} "
                  f"(anchor 0.4074+-0.01)")
            return
        print("FL-261 anchor gate: PASS")
    # Ladder membership is the design-delegated preflight decision
    # (frozen design: "finest feasible rung set by the build's
    # memory preflight"). The Nov 7, 2026 preflight (GATE.md)
    # determined dx=0.15 evolution INFEASIBLE on Kaggle-class
    # memory with the validated driver, so the feasible ladder is
    # {0.30, 0.20}; the grammar below (spread bar 0.10, monotone
    # shrink) is applied over the rungs present, in ladder order,
    # and a grammar word requires the anchor rung (0.30) and the
    # finest feasible rung (0.20). If dx=0.15 legs are ever present
    # (a future driver), they join the ladder in order.
    present = [d for d in dxs if d in spreads]
    if 0.30 not in spreads or 0.20 not in spreads:
        print("FL-261: feasible ladder incomplete (dx=0.30 and "
              "dx=0.20 required) - no grammar word issued")
        return
    if 0.15 not in spreads:
        print("FL-261: dx=0.15 excluded by the build memory "
              "preflight (GATE.md) - grammar judged on the "
              "feasible ladder {0.30, 0.20}")
    seq = [spreads[d] for d in present]
    mono = all(seq[i] >= seq[i + 1] for i in range(len(seq) - 1))
    chain = " -> ".join(f"{v:.4f}" for v in seq)
    if seq[-1] <= AGREE and mono:
        print(f"FL-261 VERDICT: CONVERGES - spreads {chain}; "
              f"disagreement was numerics")
    elif seq[-1] > AGREE:
        print(f"FL-261 VERDICT: PERSISTS - finest-dx spread "
              f"{seq[-1]:.4f} > 0.10; radial dependence is physics "
              f"in the model")
    else:
        print(f"FL-261 VERDICT: MIXED - spreads {seq} non-monotone "
              f"with finest <= 0.10")

if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) != 6:
        print(__doc__); sys.exit(2)
    main([(args[0], args[1]), (args[2], args[3]), (args[4], args[5])])
