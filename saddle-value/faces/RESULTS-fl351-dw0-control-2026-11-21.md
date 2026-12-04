# RESULTS — FL-351 Δω=0 control rung (PHYSICS) — judged Nov 21, 2026, 09:06 CST check

Kernel: `skykerkrieger/fl351-kaggle` (status complete, failureMessage empty; own log: FL351 GATE: PASS, RUN DONE (FL351) at wall 24,375.8 s). Harvest: goal hidden_files/harvest-2026-11-21-0906/ (fl351_output.txt 165,065 B + analyser JSONs).

Configuration: identical-tone pair, ω_R = 0.8000 both lumps (F0R = 1.0564), d = 7.0, G = 0, T = 150. Frozen bars (fl351_bars.json, FL-337 grammar verbatim, priced from FL-335 licence dphi noise 0.0218 rad): LOCK_TOL 0.11, WIND_BAR 0.5, SCATTER_BAR 0.35, PITCH_TOL 0.1. No bar moved.

t=0 cross-check (FL-146): Q = 3286.28, E = 3907.281 — matches the run's own gate prints exactly. FINAL t=150: Q = 1144.84, E = 1042.751 (dE = −73.313%).

## Verdict (VB-R160)
- **Δφ LOCKED — control PASSES.** dphi_early = −5.0e-17, dphi_F = −2.8e-18, W = 5.0e-17, S = 3.5e-17 — zero drift to machine precision, ~15 orders inside LOCK_TOL. EXPECTED: identical tones built in, zero drift read out. The Δφ instrument is validated end-to-end on a Kaggle run: it returns LOCKED/zero where zero was constructed, so the suite's offset arms (FL-353/FL-354 family, ω_R rung next) read against a certified control.
- **Connectivity UNCLEAR.** FL-335 classifier: saddle median 0.944185 in the frozen unresolved band (clause f) — reproduces FL-335's own 0.9442 and FL-354 control's 0.944 on a third independent run. The mid-merger saddle state at T=150 is a property of this configuration, not of any tone offset.

## Patterns
- EXPECTED: Δφ ≡ 0 on the identical-tone control (validates the instrument).
- EXPECTED (now thrice-replicated): saddle ratio 0.944 unresolved at T=150 for the d=7 G=0 pair — merger completion straddles T=150 in this family (cf. FL-353 control completing MERGED, VB-R159).

## Next
Stage the ω_R = 0.82 rung of the FL-351 suite on this kernel's completion (per queue order). Follow-ups from verdicts wait in the Verdict Box per the two-box rule.
