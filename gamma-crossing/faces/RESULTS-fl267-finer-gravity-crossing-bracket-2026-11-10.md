# RESULTS — FL-267: finer gravity-crossing bracket inside G ∈ (0.0055, 0.006) (PHYSICS)

**Judged Nov 10, 2026, 15:36 CST check** — run completed 15:19 CST (started 15:12 CST by the 15:06 check under the heavy token, systemd-launched full run), judged in this check from `fl267-build/fl267_numbers.json` + `run_full.log` against the frozen grammar in `DESIGN-fl267-finer-gravity-crossing-bracket-2026-11-10.md` §§1–5 (carried in `fl267-build/GATE.md`). FL-260's verdict VB-R41 stands unaltered; this is FL-267's own verdict.

## Judged reads (all six rungs PRICED, all gates PASS)

Gate 0 PASS exact (A = 0.061245, γ = 0.942289). Gate 1 PASS at every rung incl. endpoint identity vs FL-260 judged A: G = 0.0055 |ΔA| = 3.63×10⁻⁷, G = 0.006 |ΔA| = 5.27×10⁻⁸ (bar 0.002). Per-rung Gates 2/3 PASS (|ΔA| ≈ 4.5–4.8×10⁻⁶; identity residuals ~10⁻¹⁴). Matched-ω flat controls ADMITTED at every rung (FD route; chain validation PASS).

| G | A(G) | γ(G) | A_flat matched | Δ_shape | labels |
|---|---|---|---|---|---|
| 0.0055 | +0.001569 | 0.998434 | 0.054606 | −0.053037 | IN WINDOW (both legs), CLOSER |
| 0.0056 | +0.000278 | 0.999722 | 0.054187 | −0.053910 | IN WINDOW (both legs), CLOSER |
| 0.0057 | −0.001020 | 1.001021 | 0.053765 | −0.054786 | IN WINDOW (both legs), CLOSER |
| 0.0058 | −0.002326 | 1.002331 | 0.053340 | −0.055666 | IN WINDOW (both legs), CLOSER |
| 0.0059 | −0.003639 | 1.003652 | 0.052912 | −0.056550 | IN WINDOW (both legs), CLOSER |
| 0.0060 | −0.004959 | 1.004984 | 0.052481 | −0.057440 | IN WINDOW (both legs), CLOSER |

## Grammar walk (§5, frozen)

- Headline rung G = 0.006: CLOSER → candidate headline TOWARD. Frequency-slide cap: every admitted Δ_shape (−0.0530 → −0.0574) lies far outside ±0.002, so the cap does NOT fire — the movement is gravity's reshaping, not the frequency slide.
- AT EINSTEIN: no rung — closest |A| = 0.000278 at G = 0.0056 vs the 1.3×10⁻⁴ bar (~2.1× outside).
- Tightest A = 0 bracket: **(0.0056, 0.0057)**; linearly interpolated zero **G\* = 0.0056214** (descriptive only, no verdict weight) — vs FL-260's G\* = 0.005620, a shift of +1.4×10⁻⁶.

## Verdict: GRAVITY MOVES THE SHAPE TOWARD EINSTEIN

The finer bracket confirms and sharpens VB-R41: A falls monotonically through zero inside the parent bracket, the crossing localises to (0.0056, 0.0057), and the interpolated zero is stable to ~10⁻⁶ against the parent's coarser ladder. No rung is AT EINSTEIN. Claim scope (inherited): a statement about the γ read on gravity-shaped profiles inside this model — not a PPN γ, not a statement about nature. The branch-identity caveat stands: FL-267 inherits FL-260's unchecked same-branch assumption (FL-292 machinery, registered Nov 10, is the item that prices it). Any still-finer bracket is a new registration held in VB-R68 for discussion per the two-box rule — not auto-queued.
