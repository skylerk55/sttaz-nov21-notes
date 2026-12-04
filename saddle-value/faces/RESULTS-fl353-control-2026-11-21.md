# RESULTS — FL-353 kick-off control rung (Nov 21, 2026)

Run: Kaggle `skykerkrieger/fl353-kaggle` V1, status complete (fresh API, 05:36 CST check). Own-log: GATE PASS, BUILD-ONLY t=0 E=3548.5550; RUN DONE (FL353) at log-time 24,342.2 s (≈6.8 h). Harvest: `fl353_output.txt` (164,318 B) + in-kernel analyser JSONs, in goal hidden_files/harvest-2026-11-21-0536/dl/.

Configuration: FL-353's in-notebook kick-off CONTROL (no kick applied), d=7.0, dx=0.30, L=15, T=150, ω=0.80, F0=1.0564, contact start (peaks sep 0.60). Grammar: FL-337 frozen bars verbatim (fl353_bars.json).

## t=0 cross-check (FL-146)
Analyser's tracker-independent t=0: Q=3170.98, E=3548.555 — exact match to the kernel's own gate print. PASS.

## Verdicts (package's own frozen analysers, run in-kernel)
- **Connectivity (fl335_analyze): MERGED.** Exactly one persistent lump in [120,150], centred z=−5.7375 (track range 4.5 — the remnant drifted off-centre); every read count=1, share 1.0; presence_SEG-W 0.943. Final diag t=150: Q=1199.58, E=1085.03.
- **Δφ lock read (fl337_dphi): UNCLEAR** — failing read verbatim: "primary read needs exactly two persistent lumps in [120,150], found 1: [-5.737500000000001]".

## Reading — control caveat for the whole FL-353 ladder (load-bearing)
FL-353's unkicked control at d=7 ends MERGED by T=150. Two sibling d=7 controls did not: FL-335 (VB-R90) was caught mid-merger at T=150 (saddle median 0.9442, two lumps phase-locked), and FL-354's symmetric control (VB-R157) also sat at saddle 0.944, connectivity UNCLEAR. So at d=7 the merger timescale straddles T=150 across this run family — completion by T=150 is marginal, not a stable endpoint. Consequence, recorded before any kick arm runs: a kicked FL-353 arm ending MERGED cannot be read as kick-caused breakage, and a RESTORES read requires a two-lump final window this control did not produce. Kick arms are judged per-arm under the frozen grammar with this control on their face. Pattern flag: merger-completion timing at d=7 varies across near-identical constructions — UNEXPECTED against FL-335/FL-354's shared 0.944 stall; what would confirm/kill it: FL-354's AMP arms and FL-362's d=9 rung landing on either side of the same boundary.

---

## ADDENDUM — Diagnosis pass, Nov 24, 2026 (audit U37 / tension C-10, desk)

**Landing: DIAGNOSED.** The initial-condition-sensitivity hypothesis
is confirmed in a specific, named form: the three d=7 controls are
NOT identically initialised. FL-353's control differs from
FL-335/FL-354 by exactly one parameter — the inter-lump phase
offset δ.

Parameter comparison from the runs' own files (criteria stated
before the comparison: the hypothesis is supported only if a
saved parameter differs across the three while d, ω, dx, T match):

| | FL-335 | FL-354 control | FL-353 control |
|---|---|---|---|
| d | 7.0 | 7.0 | 7.0 |
| ω (both lumps) | 0.80 | 0.80 | 0.80 |
| T | 150 | 150 | 150 |
| phase offset δ | 0 | 0 | **+0.50** |
| t=0 Q | 3286.28 | 3286.28 | **3170.98** |
| t=0 E | 3907.281 | 3907.281 | **3548.555** |
| T=150 state | mid-merger, saddle 0.9442 | UNCLEAR, saddle 0.944 | MERGED, 1 lump at z=−5.7375 |

- FL-353's build record (`fl353-build/BUILD-FL353.md`) states the
  notebook carries the kick-off control rung with "δ=0.50 injected,
  KICK_T=−1" — i.e. this control is the FL-337 configuration with
  the kick disabled, not the δ=0 symmetric configuration. This
  RESULTS file's configuration line omits δ; that omission is the
  record defect that made the family look identically initialised.
- Independent corroboration: FL-337 ran the same δ=+0.50, d=7,
  ω=0.80 configuration and landed identically — t=0 Q=3170.98 /
  E=3548.555, final Q=1199.58 / E=1085.03, one persistent lump at
  z=−5.7375, presence 0.943 (RESULTS-fl337-legE-2026-11-21.md,
  VB-R164). FL-353's finals match FL-337's to all printed digits.
- The δ=0 pair (FL-335, FL-354) likewise agree with each other
  (same t=0 prints; saddle 0.9442 vs 0.9441853). So the family
  splits cleanly by δ, not by run-to-run scatter: δ=0 stalls at
  the 0.944 saddle at T=150; δ=+0.50 completes the merger by
  T=150. The t=0 totals already differ (Q −3.5%, E −9.2% at
  δ=+0.50), so the two configurations are measurably different
  initial data, not one configuration read twice.

Residue: none for U37/C-10 as a tension — the three outcomes are
two configurations, not three reads of one. Quoting discipline
going forward: "the d=7 control" must name its δ (δ=0 →
mid-merger/UNCLEAR at T=150; δ=+0.50 → MERGED at T=150).
