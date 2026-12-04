# RESULTS — FL-365: back-reaction conversion fit (desk)

**Run:** Nov 20, 2026, launch pass (Skyler's "launch a big study"
order). Judged from the item's own output files per FL-146
(`fl365-build/fl365_numbers.json`, form frozen in
`fl365-build/BUILD-FL365.md` before any fit). Filed as **VB-R126**.
Real peak memory of the runner: **31.8 MB** (measured in-process;
the FL-337-class 3 GB gate does not apply to this desk item).

## Grammar (FL-319's, verbatim)

β through-origin on the (corrected) bend profile; shape break at
any station i ≥ 1 with |resid_i| > 3·floor_y_i; TRACKS iff
β ∈ [0.95, 1.05] AND no shape break. One-way arm reproduces
VB-R107 exactly (β = 0.55739 / 0.55148 / 0.52747, breaks at all
four fitted stations, all arms) — the machinery is FL-319's own.

## Arm A — additive back-reaction: degenerate (analytic)

x_eff = x + c·y ⟹ y = βx/(1 − βc): a pure rescale for any c.
Shape and breaks unchanged; this form **cannot** track where the
one-way form failed. No fit run; recorded as a form result.

## Arm B — multiplicative back-reaction: slope absorbed, shape not

Corrected bend x_eff = x·(1 + c·y)/(1 + c), one global c per arm:

| arm | c (fit) | β₂ | breaks | landing |
|---|---|---|---|---|
| main θ=0 | 17.82 | **1.00457** | all 4 stations | DOES NOT TRACK |
| main θ=π | 14.75 | **1.00062** | all 4 stations | DOES NOT TRACK |
| scaling avg | 138.58 | **1.00009** | all 4 stations | DOES NOT TRACK |
| OOS: c(θ=0) → θ=π | 17.82 | **1.00228** | all 4 stations | DOES NOT TRACK |
| OOS: c(θ=0) → scaling | 17.82 | **0.99718** | all 4 stations | DOES NOT TRACK |

Residuals shrink by one to two orders of magnitude vs the
one-way form (max |resid| 0.443 → 0.0277 on main θ=0; 0.449 →
0.0144 on θ=π; 0.473 → 0.0042 scaling) but remain above the
3·floor_y break line at every station — floor_y runs to
1.4×10⁻⁷ at the far station, so the surviving breaks are
dominated by the far stations' tiny priced floors; the largest
absolute residual is 0.0277 (θ=0, d = 10).

## Landing

**DOES NOT TRACK under FL-319's frozen grammar** — the shape
breaks persist, so no TRACKS word is earned and **VB-R107 stands
exactly as filed** (this item amends nothing).

**Priced measurement carried out of it:** the one-way slope
failure (β ≈ 0.55, ~45σ from tracking) is *entirely* absorbed by
a single back-reaction coefficient — β₂ ∈ [0.997, 1.005] on all
five reads including both out-of-sample applications, with the
two main arms' coefficients consistent (c = 17.82 / 14.75). The
scaling arm's c = 138.58 is ill-conditioned (its y collapses to
≈ 0 beyond the second station) and is reported, not relied on.
**c itself is UNPRICED** (no licence prices its scatter) — a
measurement, per FL-128. What this means for wall W-02: the
tick-vs-bend mismatch has exactly the slope a missing
back-reaction term predicts, but at FL-319's priced precision
the two-way form still does not reproduce the profile's shape —
the conversion is not locked, and the residual shape (largest at
d = 10, resid +0.0277) is the next thing a successor form must
explain. No successor is auto-registered by this result.
