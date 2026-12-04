# RESULTS — FL-376: 1.4131 profile-construction agreement test

Run Nov 20, 2026 (lane C). Design: `DESIGN-fl376-construction-agreement-2026-11-20.md`
(frozen-proposed). Build: `fl376-build/fl376_compute.py`; numbers:
`fl376-build/fl376_numbers.json`; log: `fl376-build/fl376_run.log`.
Venue: local desk, venv python. Total compute ~25 s.

## Scope fence (per tasking)

This run measured ONLY the construction-agreement spread (isolated-lump
E per construction). It did NOT compute any pair ratio / own-ratio —
that measurement belongs to a separate agent's clean 1.4131 run.
Gate R0 is not re-judged; the record value is not moved; no canonical
construction is picked (that is a design ruling for the next
1.4131-class registration, per the design).

## Instrument validation (t=0 discipline)

The harness sums production energy density slab-by-slab (2-row halo,
`phaseB2_bssn.d()` replicated verbatim) so the dx=0.15 grid fits the
host's ~1.3 GB MemAvailable. Before any dx=0.15 cell ran, all six
dx=0.30 cells were cross-checked against the Amendment-4 machinery's
own full production path (`validate14131_amd4.total_energy`):
**agreement ≤ 5.1e-16 relative in every cell** — the slab instrument
is the production instrument. The dx=0.30 A4reg/B4 energies also
reproduce the R-3 desk values on the design's face (ω=0.95:
116.7925715906 / 116.7703866808 vs R-3's 116.79257159061851 /
116.77038668079182).

Environment note: the venv's scipy 1.14 removed the positional-`x`
form of `simpson()` that the frozen `branch_scan` solver calls. The
harness wraps `scipy.integrate.simpson` back to the old signature
before importing the judged machinery (same function, numerically
identical). No judged file was modified.

## Priced construction spread (the product)

Relative spread |E_A4reg − E_B4| / mean(E), L=15 box, centred lump:

| ω | dx=0.30 spread | dx=0.15 spread (finer mesh) | ≤ 5e-5 bar on finer mesh? |
|---|---|---|---|
| 0.85 | 8.69e-9 | 6.94e-9 | YES |
| 0.90 | 2.388e-6 | 2.370e-6 | YES |
| 0.95 | 1.900e-4 | 1.890e-4 | **NO — exceeds bar by 3.8×** |

Energies (finer mesh, dx=0.15): ω=0.85: A4reg 337.6407981346,
B4 337.6407957913 · ω=0.90: A4reg 171.0826960548, B4 171.0822906064 ·
ω=0.95: A4reg 116.7929329036, B4 116.7708616703. (dx=0.30 energies in
the numbers file; both meshes checkpointed per cell.)

## Landing

**DISAGREEMENT at ω=0.95, agreement at ω=0.85 and ω=0.90** — exactly
the design's expected landing, now priced on BOTH meshes. The spread
is strongly ω-dependent and is **not a mesh artefact**: refining
dx 0.30 → 0.15 moves the ω=0.95 spread only 1.900e-4 → 1.890e-4.
Per the design's DISAGREEMENT clause: **no future 1.4131-class gate
may be frozen tighter than the measured spread at its ω** — i.e.
≥ ~1.9e-4 relative at ω=0.95, ≥ ~2.4e-6 at ω=0.90, ≥ ~9e-9 at
ω=0.85 (use the larger, dx=0.30, figure as the conservative price).

Core/tail split (R-3 method): the spread lives in the CORE
(rr ≤ 20). At ω=0.95, dx=0.30, the A4reg tail (rr>20) carries
2.41e-4 absolute = 2.06e-6 of the box energy — reproducing R-3's
tail exoneration to the digit — while the core energies differ by
2.19e-2 absolute between constructions. B4 tails are ~1e-6 absolute
at every ω (the frozen spline is zero beyond r=20 by construction;
its small tail is the box-corner leakage of the core profile's
gradient terms inside rr≤20 cells only — recorded as measured).

## Status

**RUN + RESULTS.** Measurements only beyond the design's own
agreement grammar (the 5e-5 bar and spread table were frozen-proposed
on the design's face with their noise basis stated; no science
verdict beyond the agreement/disagreement landing the design
registered).
