# BUILD — FL-365: back-reaction conversion fit (desk)

Built Nov 20, 2026 (launch pass, Skyler's "launch a big study"
order). Design: `DESIGN-space-time-mutual-damping-2026-11-20.md`
§4 FL-365. **This record is written BEFORE any fit is run; the
form below is frozen on its face, per the design.**

## Frozen form (no per-station tuning, ever)

Inputs per arm: FL-319's archived S1 series (x = bend deficit
profile s(d)/s(d₁), y = |δω(d)|/|δω(d₁)|, floor_y) from
`fl319-build/fl319_numbers.json` — arms main|+, main|−,
scaling|avg. FL-319's judge grammar is reused verbatim:
β = Σxy/Σx² (through origin), resid = y − βx, shape break at any
station i ≥ 1 with |resid_i| > 3·floor_y_i, TRACKS iff
β ∈ [0.95, 1.05] AND no shape break.

**Arm A (additive back-reaction) — analytic, no fit:** corrected
bend x_eff = x + c·y gives y = β·x_eff ⟹ y = βx/(1 − βc): a pure
rescale of β with the shape (and every break) unchanged. This
form CANNOT track where the one-way form failed, for any c.
Recorded as a form-degeneracy result; no fit is run on it.

**Arm B (multiplicative back-reaction) — the fitted form:**
the tick deficit at a station is read against the bend corrected
by the tick deficit's own back-effect in proportion to the bend
itself: x_eff,i = x_i·(1 + c·y_i), one global coefficient c ≥ 0
per arm. Judging: β₂ = Σ x_eff·y / Σ x_eff², resid₂ = y − β₂·x_eff,
breaks by the same 3·floor_y rule on resid₂, TRACKS iff
β₂ ∈ [0.95, 1.05] AND no break. c is fitted ONCE per arm by
minimising Σ_{i≥1} resid₂_i² over c ∈ [0, 50] (grid + golden
refine) — a single global coefficient, never per-station.
**Out-of-sample rider (frozen here):** c fitted on arm main|+
is applied unchanged to main|− and scaling|avg; those landings
are reported separately and carry the real evidential weight,
since the in-sample fit has one free parameter on four fitted
stations.

## Bars / status

β₂ judged against FL-319's frozen bands (σ_β ≤ 0.01 PRICED
lineage; [0.95, 1.05] track band). **c itself is UNPRICED** —
reported as a measurement with the fit residual, never a verdict
quantity (FL-128). **VB-R107 stands exactly as filed** — a TRACKS
landing here registers a new candidate conversion for wall W-02
and amends nothing.

## Build note (Nov 20, 2026, same pass — caught before any judging)

The first run of the fitter applied x_eff unnormalised: at the
anchor station (x = y = 1) x_eff = 1 + c, which silently rescales
the through-origin slope and is not the frozen form — FL-319's x
is a profile *normalised at its anchor*, so the corrected profile
must be normalised at its anchor too: x_eff = x·(1 + c·y)/(1 + c).
That normalisation is part of the form's definition (the
correction factor relative to its anchor value), applied in the
rerun; the buggy run's numbers were discarded and no verdict was
filed from them. The state checkpoint was cleared for the rerun.

## Checkpointing

The runner writes `fl365_state.json` atomically (temp + rename)
after each arm; a relaunch resumes from it.
