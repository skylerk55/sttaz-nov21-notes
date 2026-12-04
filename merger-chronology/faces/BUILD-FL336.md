# BUILD — FL-336 (leg-E longer-T run)

Design: `../DESIGN-fl336-leg-e-longer-t-2026-11-12.md`
(FROZEN Nov 12, 2026 incl. Amendment A1, QC PASS §8 —
recorded on the item's flush-list line). Gate record:
`GATE-FL336.md`. Approved by Skyler Nov 12, 2026, ~20:52
CST: "I would like to do both of those tests." (VB-R90
follow-up (i).)

## Package (fl336-build/, FL-323 pattern)

Payloads copied UNMODIFIED from fl323-build (sha256-verified
against the pushed FL-323 notebook's embedded table at
build time — all match):
- phaseB2_bssn.py, phaseB2nbopt_bssn.py,
  phaseB2_matter_reduction.py, p16field_classifier.py,
  fl323_analyze.py, t3same_omega_field299_ckpt.py (variant
  source).
Generated here by asserted transforms (each replacement
must match exactly once, else the build fails closed):
- `t3same_omega_field336_ckpt.py` via
  `make_variant_driver336.py` from the FL-299 driver:
  docstring block; checkpoint prefix t3sameof336; the
  FL-323 target scheduler (prints only). sha256
  caa40a4e5a258a2ae20acdb98df0725c48094ca4b77941e90ae97
  0deefa23909.
- `fl336_analyze.py` via `make_fl336_analyze.py` from
  fl335_analyze.py — the design §4.3 adaptation ONLY:
  segment table (SEG-W′ [120,150), SEG-F′ [150,180],
  F1′ [150,165), F2′ [165,180]); global clause-(b) read
  reproduced at the FL-336 window (global_segF);
  tracker-consistency call passing (150, 180) to
  A.persistent_positions; missing-times check at T=180;
  bars/verdict filenames. Machinery imported UNMODIFIED.
  sha256 b54488de7892b65fce3ad6ceb86bb47a78781211f48fc
  99c76d1a3884a8084f5.
- `fl336_bars.json`: FL-335's five numeric bars VERBATIM
  (SHARE_DOM 0.50, DRIFT 0.50, SCATTER 0.35, PITCH_TOL
  0.10, RANGE 1.5); provenance string records the carry.
- `fl336_license.py` via `make_fl336_license.py` from
  fl335_license.py (schedule at T=180; X2b/X5 fixtures
  re-pointed at SEG-F′; X10/X11 added; A1 conditions).
  Licence fixtures as built: X10 = two ω=0.80 lumps, width
  3.0, centres ∓(7.2 − 3.9·clip((t−120)/32, 0, 1)) —
  reaching the X9 plateau geometry ∓3.3 at t=152 and
  holding (design §6's sketch said "width breathing";
  the as-built fixture completes the merger by centre
  approach and reads MERGED via clause (f), saddle median
  0.9595 — the registered expectation); X11 = static pair
  at ∓7.24, width 2.2 (the FL-335 print geometry; saddle
  median 0.148 — the design's "≈0.20" sketch value; the
  registered expectation PAIR held).
- `grid_contract.py` (T=180 form), `make_notebook.py`,
  `dryrun_gate.py`, `fl336-kaggle.ipynb` (193,338 B < 1 MB
  at v2), `fl336_push.req.json`.

## Notebook

Cells: staging (payloads base64, sha256-asserted; numba
via the run9conv-wheels-cp313 dataset, offline) → contract
(FL336 CONTRACT: PASS required) → gate (four freezes exact
+ C2CSLICE validation; FL336 GATE: PASS required) → run
(`0 7 0.30 180 10 15 1.0564 2 70`, output fl336_output.txt)
→ tail (fl336_analyze.py on the output). Kernel
skykerkrieger/fl336-kaggle, private, Internet OFF.

## Launch

- v1 pushed Nov 12, 2026 — FAILED at the contract cell
  (missing fl323_analyze.py payload; see GATE-FL336.md).
  Fail-closed: no run started.
- v2 pushed Nov 12, 2026 (kernelId 144703223, version 2).
  Own-log verification: PENDING at this writing — to be
  completed from the kernel's own log (FL336 GATE: PASS +
  FL336 CONTRACT: PASS + first PROGRESS lines) and this
  section updated; the run counts as launched only on
  that evidence.
- Run ESTIMATE ~10.5 h (design §2 basis: 2400 steps ×
  FL-270 V1's measured 15.80 s/step), inside the 12-h
  session cap; checkpoint-resume fence carried (prefix
  t3sameof336, step-50 checkpoints).
- Judgement on completion: fl336_analyze.py on the
  harvested fl336_output.txt (licensed read, carried
  bars), cross-checked against the run's t=0 prints
  (FL-146), verdict to the Verdict Box; Item 11 of the
  expert-flag walk stays OPEN for Skyler's retry-vs-park
  decision after the verdict.
