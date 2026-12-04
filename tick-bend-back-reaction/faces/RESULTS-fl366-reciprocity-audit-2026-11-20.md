# RESULTS — FL-366: reciprocity audit (desk) — MEASUREMENTS ONLY

**Run:** Nov 20, 2026, launch pass. From the item's own output
(`fl366-build/fl366_numbers.json`; R defined on the face of
`fl366-build/BUILD-FL366.md` before computation). Filed as
**VB-R128**. Real peak memory: **11.9 MB**. **R is UNPRICED** —
no reciprocity-ratio noise exists; everything below is a
measurement with propagated component errors, never a verdict
(FL-128).

## The two directions

**Tone→bend (statics, global):** g_tb = (ΔA_inf/A_inf)/(Δω/ω)
between FL-319's two judged source profiles (ω = 0.85 →
A_inf = 0.05918570; ω = 0.80 → A_inf = 0.06092544):
**g_tb = −0.4997** — lowering the tone by 5.9% raises the bend
amplitude by 2.9%. Companion (descriptive, not in R): FL-145's
well migration — d* moves 24.00 → 5.25 as ω goes 0.75 → 0.90
(fractional d* change per fractional ω change = −3.91).

**Bend→tick (per station, arm main θ=0):** g_bt(d) =
(|δω|/ω₀)/s(d), priced floors as errors:

| d | g_bt | rel. err | R(d) = |g_tb|/g_bt |
|---|---|---|---|
| 8 | 0.110420 | 0.01% | **4.53** |
| 10 | 0.034660 | 0.02% | 14.42 |
| 12 | 0.010080 | 0.04% | 49.58 |
| 14 | 0.003273 | 0.04% | 152.7 |
| 20 | 0.000164 | 0.04% | 3045 |

## Measurement landing

The two directions are **not one number read from two sides**:
at the closest, strongest station the bend→tick gain is already
4.5× smaller than the tone→bend gain, and it collapses with
distance (a further ~670× by d = 20) while the tone→bend gain is
a global statics property of a lump. In measurement language:
the strong form of Skyler's reciprocity — "the same pushback
both ways," one coupling seen from either side — is **not what
the judged record shows**; the coupling is real in both
directions (both gains are priced-far-from-zero) but asymmetric
in size and unlike in shape. Any future coupled-term proposal
(FL-369's 𝒟_ST or another) must reproduce this asymmetry —
g_bt's steep distance fall is the same fact as FL-319's
β ≈ 0.55, read in gain form — rather than assume a symmetric
exchange. This is a measurement report; pricing R (a
synthetic-coupled-pairs licence) is named as the step that
would be required before any verdict word could attach to it,
and is not auto-registered.
