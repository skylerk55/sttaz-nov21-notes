# Back-Reaction Does Not Repair the Tick–Bend Map, and the Coupling Is Not Reciprocal: Two Measurements in a Scalar-Field Model

**Skyler I. K. Krieger**

## Abstract

Two related measurements are reported for a classical scalar-field lump. First: the map between the lump's spatial bend profile and its internal tick profile does not track (slope β ≈ 0.55 rather than 1), and two standard back-reaction corrections fail to repair it. An additive correction is shown analytically to be a pure rescaling that cannot change the map's shape. A multiplicative correction absorbs the slope (fitted β₂ between 0.997 and 1.005 in all arms, including out-of-sample transfers) and reduces residuals by one to two orders of magnitude, but the shape breaks persist at every fitted station under the pre-registered criterion, so the map still does not track. Second: the coupling between tone and bend is measured in both directions. The tone→bend static gain is −0.4997. The bend→tick gain is 0.110420 at the closest station and collapses with distance (0.000164 at the farthest), so the ratio of the two directions runs from 4.53 at the closest station to 3045 at the farthest. The coupling is real in both directions but is not one number read from two sides: it is asymmetric in size and unlike in shape. The second measurement is reported as a measurement only; its ratio carries no priced noise scale and no verdict is attached to it.

## 1. Introduction

An earlier measurement in this programme established that the tick profile of a lump [1, 2] does not track its bend profile: a through-origin fit gives β ≈ 0.55 where tracking requires β ∈ [0.95, 1.05] with no shape break. Two natural repairs suggest themselves — the bend the tick experiences may itself be modified by the tick (back-reaction) — and one natural symmetry suggests itself: that the tone→bend and bend→tone couplings are the same coupling seen from either side. Both suggestions are tested here, under criteria fixed in advance.

## 2. Back-reaction

**Additive form.** With x_eff = x + c·y, the map becomes y = βx/(1 − βc): a pure rescaling for any c. Shape and breaks are unchanged, so this form cannot track where the uncorrected form failed. This is a form result; no fit was run.

**Multiplicative form.** With the corrected bend x_eff = x·(1 + c·y)/(1 + c) and one global c per arm, the fitted slopes land on unity — c = 17.82 gives β₂ = 1.00457 (θ = 0 arm); c = 14.75 gives 1.00062 (θ = π); the scaling average gives 1.00009; out-of-sample transfers of the θ = 0 constant give 1.00228 and 0.99718. Residuals shrink by one to two orders of magnitude (maximum |residual| from 0.443 to 0.0277 on the θ = 0 arm). However, the shape-break criterion — a break at any station whose residual exceeds three times its priced floor — still fires at all four fitted stations in every arm. (The surviving breaks are dominated by the far stations, whose priced floors run to 1.4 × 10⁻⁷; the largest absolute residual is 0.0277.) Under the frozen grammar the landing is unchanged: the map does not track, and the earlier verdict stands exactly as filed.

## 3. Reciprocity

The tone→bend direction is a global statics property of the lump: between the two stationary source profiles (ω = 0.85 → bend amplitude 0.05918570; ω = 0.80 → 0.06092544), the gain g_tb = (ΔA/A)/(Δω/ω) = −0.4997 — lowering the tone by 5.9% raises the bend amplitude by 2.9%.

The bend→tick direction is per-station and falls steeply with distance: the gain g_bt is 0.110420 at d = 8, 0.034660 at d = 10, 0.010080 at d = 12, 0.003273 at d = 14, and 0.000164 at d = 20 (relative errors 0.01–0.04%). The ratio |g_tb|/g_bt therefore runs from 4.53 at the closest station to 3045 at the farthest. Both gains are far from zero against their priced floors — the coupling is real in both directions — but they are not the same number, and the bend→tick direction has a distance structure the global direction does not. The strong form of reciprocity — one coupling seen from either side — is not what the measurements show. This section reports measurements with propagated component errors; the ratio's own noise scale has not been priced, and no verdict word is attached to it.

## 4. Conclusion

A slope can be absorbed by a multiplicative back-reaction fit; a shape cannot. The tick–bend map's failure to track survives both correction forms, and the tone–bend coupling is directionally asymmetric by a factor that grows from 4.5 to over 3000 across the measured range. Any future coupled-term proposal for this model must reproduce that asymmetry and that distance fall — which is the same fact as β ≈ 0.55, read in gain form — rather than assume a symmetric exchange.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.

[2] T. D. Lee and Y. Pang, "Nontopological solitons," Physics Reports 221 (1992) 251–350.

## Data availability

The fit records, numerical outputs, and analysis code for both measurements are retained by the author and available on request.

## Code availability

The simulation code behind the runs reported here is publicly available in the repository sttaz-qball-binding on GitHub: https://github.com/skylerk55/sttaz-qball-binding
