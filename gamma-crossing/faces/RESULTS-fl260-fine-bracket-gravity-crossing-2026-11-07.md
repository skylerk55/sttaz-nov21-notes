# RESULTS — FL-260 fine bracket of the gravity crossing (PHYSICS/STTAZ)

**Run + judged:** Nov 7, 2026, ~03:04 CST (02:56 pipeline check), home/desk lane,
full mode in `fl260-build/` (~27 s wall). Design frozen on registration
(`DESIGN-fl260-fine-bracket-gravity-crossing-2026-11-07.md`); FL-253 (VB-R37)
NOT re-judged — this is a new item with its own verdict.

## Verdict (frozen grammar)

**GRAVITY MOVES THE SHAPE TOWARD EINSTEIN** — the driver's headline under the
frozen grammar. **No rung reads AT EINSTEIN** (|A| ≤ 1.3×10⁻⁴): the crossing is
bracketed, not hit. A(G) at the six window rungs, all gates PASS:

| G | ω_phys | A | γ |
|---|---|---|---|
| 0.005 | 0.779428 | +0.007908 | 0.992154 |
| 0.0055 | 0.774307 | +0.001569 | 0.998434 |
| 0.006 | 0.769555 | −0.004959 | 1.004984 |
| 0.0065 | 0.765150 | −0.011667 | 1.011805 |
| 0.007 | 0.761071 | −0.018549 | 1.018899 |
| 0.0075 | 0.757297 | −0.025598 | 1.026270 |

- **Tightest bracket: G ∈ (0.0055, 0.006)** (FL-253's was (0.005, 0.0075)).
- **Interpolated zero G\* = 0.005620** (driver's linear interpolation;
  descriptive only, no verdict weight per the frozen grammar).
- Closest rung: G = 0.0055, A = +0.001569 — still ~12× the 1.3×10⁻⁴
  Einstein tolerance.

## The FL-253 limit, repaired

Matched-ω flat controls were **ADMITTED AT EVERY RUNG** (FD route at all six;
chain validation PASS at ω = 0.80/0.78, max rel. diff 3.8×10⁻⁴ vs the 1% bar).
Δ_shape (gravity's reshaping, split from the frequency slide) is negative at
every rung: −0.0487 (G = 0.005) → −0.0530 → −0.0574 → −0.0620 → −0.0666 →
−0.0715 (G = 0.0075). The slide/shape split is now priced across the whole
window, not only G ≤ 0.003 as in FL-253.

## Gates

Gate 0 PASS exact (A = 0.061245, γ = 0.942289). Gate 1 PASS at all documented
and fine rungs. Per-rung Gates 2/3 PASS (two-grid |ΔA| ≤ 5.6×10⁻⁶ vs the 0.002
bar; identity residuals ≤ 2.5×10⁻¹³ vs the 1.0 bar). Endpoint identity vs
FL-253's judged values reproduced (G = 0.005 |ΔA| = 4.5×10⁻⁶; G = 0.0075
|ΔA| = 5.2×10⁻⁷).

## Meaning inside the model

The A = 0 crossing in the model's own coupling is now located to a
0.0005-wide bracket (G\* ≈ 0.00562 descriptive). The crossing is carried by
gravity's reshaping of the lump at every priced rung — Δ_shape < 0 throughout,
growing in magnitude across the window — not by the frequency slide alone.
Fences: FL-211 deficit read (Read A) on Step 9 gravitating statics; NOT a
PPN/metric extraction; model units only (FL-102); ξ = 0.

## Patterns

- Direction and monotone fall of A(G): EXPECTED (FL-253's curve continued).
- Δ_shape priced and negative at G ≥ 0.005 for the first time: the FL-253
  stated limit is closed; the reshape-dominance strengthens with G.
- No AT EINSTEIN rung at 0.0005 fineness: the crossing threads between
  rungs, as the design's QC note allowed ("a rung inside the window vs the
  crossing threading between rungs teach different lessons either way").

## Loose ends / follow-ups

None auto-queued. Any finer bracket (e.g. 0.0001 steps around G\*) is a new
registration — Skyler's stage-2 call, held in VB-R41 per the two-box rule.
Cross-track: the parallel track's directed J-fabric A(G) pricing (FL-224
amendment, Nov 7 ~1:00 AM) remains owed; whether J's G\* matches home's
≈ 0.00562 is the pattern to watch — neither item's verdict depends on it.

Record: `fl260-build/fl260_numbers.json` + `fl260-build/full_run.log`.
