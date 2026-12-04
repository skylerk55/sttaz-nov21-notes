# BUILD — FL-335 (leg-E fifth attempt: windowed per-fragment pitch read + why-diagnostic arm)

Design: `../DESIGN-fl335-leg-e-fifth-attempt-2026-11-12.md`
(FROZEN Nov 12, 2026 incl. Amendments A1–A2, QC PASS §8).
Commissioned by Skyler's Nov 12, 2026 rulings ("Try leg E
once more with a new read." + the suspicion that creates
Arm 2). Built and judged Nov 12, 2026. Analysis of existing
data — no new run, no Kaggle slot, no heavy token.

## 1. Data (FL-146 verified before the design froze)

FL-323's kernel output harvested from Kaggle (kernels/output
API; signed-URL download) to
`../kaggle-harvest-2026-11-12-fl323/fl323_output.txt`
(165,033 B): 48/48 C2CSLICE prints, FINAL t=150.0 Q=1144.84
E=1042.751 matching the kernel's own log; in-kernel verdict
JSON harvested alongside. FL-323's frozen analyser re-run
locally on the file reproduces the in-kernel verdict JSON
EXACTLY (dict equality). Record correction (design §2):
`../fl323-build/fl323_verdict.json` is the build-time W5
smoke output, not the run verdict — genuine run detail is
in the harvested JSON (finder counts
[2,2,2,2,4,5,5,3,4,5,4,3,3,3,3,3], positions ±7.24,
SEG-W/SEG-F 0.84823/0.83449).

## 2. Code (new; lineage files unmodified)

- `fl335_analyze.py` — Arm 1. Imports FL-323's frozen
  machinery (parse_log, expected_times, spectrum, read_pitch,
  band_share, pitch_segments, persistent_positions) and the
  frozen classifier's find_slice_maxima; adds: per-print
  tracking (consistency-checked against the frozen
  persistent_positions, fail-closed), windowed per-segment
  pitch reads, window slice-power shares, SEG-F block phase
  coefficients, saddle/connectivity per Amendment A1, and
  the §5 grammar (MERGED / PAIR±sub-label / FRAGMENTED /
  UNCLEAR with clauses a–f named). Bars load from
  fl335_bars.json; absent → fail closed, no read.
- `fl335_license.py` — §6 gate: cases X1–X6, X8, X9 + the
  X7 noise battery; candidate bars computed by the design's
  frozen rule from measured noise.
- `fl335_diagnostic.py` — Arm 2 (D1–D4), measurements only.
  Two bookkeeping fixes during its build, before any
  results were written: the D4 third-share statistic
  corrected to the third-largest share (n≥3 prints only),
  and the D3 track unpacking corrected (persistent vs all
  tracks). No quantity definition changed.
- `fl335_bars.json` — the frozen numeric table (Amendment
  A2), transcribed from the licence measurements by hand.

## 3. Licensing / gate

See GATE-FL335.md: ANALYSER LICENSED, all of X1–X6, X8, X9
at their registered classes, X7 noise table measured
(Δφ err ≤ 0.0218 rad; drift err ≤ 0.0084 rad; pitch err
≤ 0.0146; stationary track range 0.0; min dominant share
1.0; X8 leakage 0.0). Bars frozen in Amendment A2 BEFORE
the real read.

## 4. Judgement

Arm 1 run on the harvested file → `fl335_verdict.json`:
UNCLEAR (clause f). Arm 2 → `fl335_diag.json`. Full record:
`../RESULTS-fl335-leg-e-fifth-attempt-2026-11-12.md`;
Verdict Box VB-R90. Estimates vs actual: design+build+
licence+judgement completed inside ~1 h (estimate was ~2 h;
basis stated in the design §9).
