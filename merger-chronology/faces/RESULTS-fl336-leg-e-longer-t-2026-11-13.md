# RESULTS — FL-336: leg-E longer-T run (T=180, post-merger window [150,180])

**Judged:** Nov 13, 2026, 06:06 CST hourly check (harvesting run), from the
run's own files per FL-146. Filed as **VB-R95**.

**Run:** Kaggle kernel `skykerkrieger/fl336-kaggle` V2 (pushed Nov 12, 2026;
V1 failed at the contract cell in 21 s — payload gap, fail-closed as designed).
V2 own log: CONTRACT PASS, GATE BUILD PASS, C2CSLICE VALIDATION PASS,
"FL336 GATE: PASS" (84.9 s); driver exit 0 at 31,874.7 s; "RUN DONE (FL336)";
"Successfully ran in 31889.2s" (8 h 51 m). The kernel's in-notebook read did
not run — `fl336_bars.json` was not staged into the kernel payload, so it
failed closed ("bars not frozen; no read") exactly as coded. Judging was
therefore done in the harvesting check with the package's own licensed
analyser (`fl336-build/fl336_analyze.py`, bars = local `fl336_bars.json`,
carried verbatim from FL-335 per design §5) against the harvested output.

**Harvest:** `fl336-build/harvest-v2/fl336_output.txt` — 214,513 bytes,
432 lines, md5 11256a3168139ecb5e65998b9f7d12d2 — byte count and line count
match the kernel's own log ("fl336 output: 432 lines", 214.51 kB).

**Cross-checks (FL-146):** analyser t=0 diag Q=3286.28, E=3907.281 vs the
freeze gate's pair ω=0.80 E=3907.2811 — match at print precision. Final diag
t=180.0 Q=1104.36, E=993.471 — identical to the kernel log's T3D FINAL line.
63/63 cslices present (contract count), 64 diag lines.

## Verdict (frozen grammar, design §§4–5, FL-335 clauses carried verbatim)

**UNCLEAR** — failing read: **no persistent position in the final window**
(`fl336_verdict.json`: `persistent_positions: []`). Per design §1: "If the
instrument still cannot say, the honest answer is UNCLEAR with the failing
component named." The failing component is the persistent-position tracker
over SEG-F′ [150,180]: no slice-maximum track is present in ≥80% of the
window's prints, so no confirmed count exists and no later clause
(connectivity, phase, held-pair) is reached.

## Descriptive record (no verdict weight — the run's own prints)

- Driver peaks are co-located all through the final window: peakL z=−0.30,
  peakR z=+0.30, sep=0.60, amps equal (1.0936 at t=150 → 1.0770 at t=180) —
  the field maximum sits at the centre as a grid-scale double peak.
- The charge centres are still converging: C2CEN sep_CoC 7.7631 (t=150) →
  7.0686 (t=152) → 6.3013 (t=154) → 5.5620 (t=156) — the contraction had
  NOT finished by the end of the window.
- The component decomposition flickers: C2PSHARE n=3 at t=150 (shares
  0.464 / 0.277 / 0.259, centres z=0, ∓6.6), n=2 at t=152, n=3 at t=154.
- Energy still draining at the final print: E=993.471 (dE=−74.574% vs t=0),
  E_m=751.632 (dE_m=−74.777%).

Reading (descriptive): consistent with FL-335's mid-merger picture
(VB-R90: saddle filling across [120,150]) continuing — by T=180 the peaks
have co-located but the charge distribution is still contracting and the
component structure is still unstable, so the licensed instrument still
cannot certify a class. The merger did not complete inside T=180 either.

## Fences

- No automatic kill/park condition (Skyler's Nov 12, 2026 ruling): the
  retry-vs-done-forever decision on Item 11 / the leg-E line returns to
  Skyler with this verdict (VB-R95). No successor is auto-queued.
- FL-335 (VB-R90) and every earlier chain verdict stand unaltered.
- FL-337 (the approved asymmetric-perturbation follow-up) is unaffected:
  it answers a different question (the Δφ=0 phase lock) and proceeds.
