# RESULTS — FL-354 symmetric control rung (PHYSICS)

Run of record: Kaggle `skykerkrieger/fl354-kaggle` V1 (kernelId 146334471),
launched Nov 20, 2026, 22:36–22:48 CST check; status `complete` at the
Nov 21, 2026, 02:06 CST check (fresh API). Harvested in the harvesting run:
kernel output files downloaded (`fl354_output.txt`, 164,993 B; in-kernel
analyser verdict JSONs). Judged in the same run under the frozen suite
grammar (`DESIGN-phase-lock-merger-suite-2026-11-20.md` §4 FL-354;
`fl354_bars.json`: LOCK_TOL 0.11, PITCH_TOL 0.1, FL-337 lineage).

## What this rung is

The notebook as built carries the SYMMETRIC CONTROL rung only:
AMP_R=1, ZOFF_R=0, δ=0, d=7, ω=0.80 both lumps, T=150. The registered
asymmetry arms (AMP_R ∈ {0.9, 0.8, 0.7}; ZOFF_R ∈ {+0.3, +0.6, +1.2})
stage per push and have NOT run. This verdict is the control's, not
the battery's.

## Own-log / output facts (FL-146 discipline)

- GATE: CONTRACT steps 1–5 PASS; "FL354 GATE: PASS"; gate t=0
  Q=3286.2835, E=3907.2811 (frozen lineage exact).
- Run: FRESH START, 2000/2000 steps, FINAL t=150.0 Q=1144.84,
  E=1042.751 (dE −73.313%), E_m=656.765; elapsed 10,514 s.
- t=0 cross-check in the verdict JSONs: Q=3286.28, E=3907.281 —
  matches the run's own t=0 print. Final diag t=150 Q=1144.84,
  E=1042.751 — matches FINAL.

## Verdict (control rung)

- **Δφ read (fl337_dphi.py, in-kernel): LOCKED.** dphi_early ≈ −5.0e-17,
  dphi_F ≈ −2.8e-18, W ≈ 5.0e-17, S ≈ 3.5e-17 — all ≈ 0, far inside
  LOCK_TOL 0.11. Tone: both persistent windows' dominant SEG-F =
  0.8344855, difference 0 ≤ PITCH_TOL 0.1. LOCKED is the EXPECTED,
  trivially-forced outcome for a mirror-symmetric δ=0 control; it
  carries no asymmetry information.
- **Connectivity read (fl335_analyze.py, in-kernel): UNCLEAR.**
  Failing read verbatim: "saddle ratio in the frozen classifier's
  unresolved band / mixed connectivity (clause f); median ratios
  0.944" (median 0.9441853, n=15 prints, frac 0.9375). This reproduces
  FL-335's own judged state (VB-R90, median saddle ratio 0.9442)
  on an independent run of the same configuration — EXPECTED.

Filed as VB-R157. FL-354's asymmetry arms remain owed and unjudged.
