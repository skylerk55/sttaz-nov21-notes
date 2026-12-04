# RESULTS — FL-335: P-16-FIELD leg E, FIFTH attempt (windowed per-fragment pitch read) + WHY-DIAGNOSTIC arm

Judged Nov 12, 2026 from files on disk (FL-146):
`kaggle-harvest-2026-11-12-fl323/fl323_output.txt`
(FL-323's harvested Kaggle output, 165,033 B, 48/48 complex
slices; FINAL t=150.0 Q=1144.84 E=1042.751 cross-checked
against the kernel log and the t=0 gate print E=3907.2811).
Design frozen before the read:
`DESIGN-fl335-leg-e-fifth-attempt-2026-11-12.md` (incl.
Amendments A1–A2). Analyser LICENSED before the read
(`fl335-build/GATE-FL335.md`, `fl335_license.json`).
Commissioned by Skyler's Nov 12, 2026 rulings: "Try leg E
once more with a new read." and "I think we are missing
something in leg e. I have a suspicion that whatever is
messing with that is important to understand." No automatic
kill/park condition — the next-step decision returns to
Skyler. Chain: FL-196 → FL-066 (VB-R59) → FL-270 (VB-R74) →
FL-299 (VB-R81) → FL-323 → this item. Nothing re-judged.

## ARM 1 VERDICT: UNCLEAR (internal: STILL UNCLASSIFIABLE)

Failing read, verbatim from `fl335-build/fl335_verdict.json`:
"saddle ratio in the frozen classifier's unresolved band /
mixed connectivity (clause f); median ratios 0.944".

What the new read DID settle (the FL-323 blocker is closed):
- Two persistent positions, ±7.24, both CONFIRMED by their
  own windowed spectra — SEG-F dominant 0.83449 at share
  1.00 in EACH window; SEG-W 0.87965 share 1.00; F1/F2
  0.78540; SEG-W presence 0.959; half-presence both halves.
  Pitch-identical fragments are no longer an unexcluded
  explanation: each lump independently carries the tone.
  FL-323's §5a fence question is answered — the two lumps
  are two real, separately-read structures singing one tone.
- The global-conflict check (clause b) is clean: the global
  SEG-F read is the same single component the windows read.
- The blocker MOVED, from pitch to connectivity: the median
  saddle ratio between the two structures over the final
  window is 0.9442 (15 of 16 prints yielding a ratio) —
  inside the frozen classifier's unresolved band
  (0.80, 0.95): neither genuinely separated (≤ 0.80) nor
  plateau-connected (≥ 0.95) under the programme's own
  frozen constants. The instrument will not force it:
  UNCLEAR, with the failing component named exactly.
- Track ranges over the final window: 3.0 each (above the
  1.5 RANGE_BAR — the crests wander); per-window SEG-F
  slice-power shares 0.3441 each; ≈ 31% of slice power sits
  between the windows.

## ARM 2 — WHY-DIAGNOSTIC (measurements only; no verdict)

D1 PHASE RELATION: Δφ between the two windows = 0.0 to
machine precision (|Δφ| ≤ 1e-16) in all 9 blocks across
[70,150]; total winding ≈ 5e-17 rad; drift rate ≈ 6e-19
rad/t (X7 noise floor: Δφ error ≤ 0.0218 rad). The two
lumps are EXACTLY phase-locked at zero offset for the whole
windowed era — one coherent system, not two independent
oscillators. FENCE (stated, not hidden): this configuration
is exactly mirror-symmetric (Q_L = Q_R at every print), and
symmetry alone forces Δφ = 0 and identical window tones;
this run cannot separate dynamical locking from symmetry.
That separation needs an asymmetric-perturbation run — a
follow-up for Skyler's decision, not an FL-335 claim.

D2 TONE IDENTITY: each window's dominant pitch is IDENTICAL
to the other's (difference 0.0) in all four segments, and
the shared tone drifts down together over the run:
SEG-W 0.87965 → SEG-F 0.83449 (F1/F2 bin 0.78540 on their
coarser grid). One tone, two lumps, drifting as one.

D3 POSITIONS / SHARES / SADDLE over time:
- No maxima track persists in ≥ 80% of the [70,150] prints.
  The longest tracks are the two side crests (29/41 prints,
  means ∓7.36, range 3.0, BREATHING under the frozen
  descriptive thresholds) and a CENTRAL crest (25/41 prints,
  mean −0.05, range 1.2, STATIONARY) — a third structure at
  centre that comes and goes.
- The saddle between the two strongest maxima FILLS IN
  across the final window: 0.075 at t=120 → 0.27 (124) →
  0.59 (128) → 0.97 (130) → 0.94–0.99 through t=150
  (median 0.9439). At the window's start the pair is deeply
  separated; by its end the valley between them sits at
  ≈ 95–99% of peak height. The system is caught MID-MERGER
  at T=150 — the classification window closes exactly while
  the two structures are joining.
- Driver-carried series: C2CEN separation breathes
  (sep_CoC across the run ranges 5.58–11.64; 5.58 at t=70,
  7.76 at t=150); Q_L = Q_R exactly at every print
  (745.48 → 558.67 per side over [70,150]); per-window
  slice-power share 0.309 → 0.294 per print (L = R).

D4 FAILURE-HISTORY TABLE (all leg-E attempts):
| attempt | stage failed | where met |
| FL-066 | READ — grammar needed a per-fragment share; record carried a per-half split | t=133.7, final window |
| FL-270 | READ — driver vs analyser peak-count disagreement | t=149.8, final window |
| FL-299 | PACKAGING — slice time-grid mismatch; no read | from t=20, all windows |
| FL-323 | READ — §5a fence, global pitch vs spatial count | final window |
| FL-335 | READ — connectivity: saddle in the frozen unresolved band | final window |
The four earlier instrument faults are mechanistically
independent (each verified at its own build: a missing
record product, a count-primacy design, a float-grid
packaging bug, a global-read blind spot). The measured
common feature is in the DATA: the driver's own C2PSHARE
carries ≥ 3 components in 81.25% of all 48 prints and in
12 of 16 final-window prints (third-component share
0.11–0.31), and the final window is where the saddle fills
and the central crest appears. Every read-stage failure was
met in the final window, and the final window is exactly
where this system stops presenting the clean one/two-lump
picture every grammar assumed: it is a three-component,
phase-locked, saddle-filling system in mid-merger.
Instrument → data → theory, in order: the instruments each
failed honestly and independently; the data feature is now
measured; NO theory statement is licensed by FL-335.

## Meaning inside the model (fenced)

Leg E's pair does not sit still to be classified: at the
deepest-binding leg, the two knots keep one tone, one phase,
and breathe together while the valley between them fills —
by T=150 they are most of the way to one structure without
the frozen constants quite letting anyone say so. Whether
that is "a pair in the act of merging" as physics is a
claim for a future registered test (e.g. a longer-T run of
the same configuration, or the asymmetric-perturbation run
D1 names) under Skyler's stage-2 — FL-335 files the
measurements and the fifth UNCLEAR, and stops there.

## Files

Design `DESIGN-fl335-leg-e-fifth-attempt-2026-11-12.md`;
build `fl335-build/` (fl335_analyze.py, fl335_license.py,
fl335_diagnostic.py, fl335_bars.json, fl335_license.json,
fl335_verdict.json, fl335_diag.json, GATE-FL335.md,
BUILD-FL335.md); data `kaggle-harvest-2026-11-12-fl323/`.
Verdict Box: VB-R90.
