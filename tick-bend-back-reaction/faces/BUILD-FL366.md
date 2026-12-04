# BUILD — FL-366: reciprocity audit (desk)

Built Nov 20, 2026 (launch pass). Design:
`DESIGN-space-time-mutual-damping-2026-11-20.md` §4 FL-366.

## Definition of R (frozen here, before computation)

Directional gains, both dimensionless, from judged quantities
only:

- **Tone→bend gain g_tb** (statics): from FL-319's desk source
  profiles (`fl319-build/fl319_desk_numbers.json`):
  g_tb = (ΔA_inf/A_inf) / (Δω/ω) between the ω = 0.85 main source
  (A_inf = 0.05918570391938353) and the ω = 0.80 scaling source
  (A_inf = 0.06092544423749127). Companion read: FL-145's judged
  well migration d*(ω): 24.00 at ω = 0.75 → 5.25 at ω = 0.90
  (fractional d* change per fractional ω change), reported
  descriptively — d* is a position, not a bend amplitude, and is
  NOT folded into R.
- **Bend→tick gain g_bt(d)** at each FL-319 station:
  g_bt(d) = (|δω(d)|/ω₀) / s(d), arm main|+, ω₀ = 0.85, δω and
  floors from `fl319_numbers.json` D1 points, s(d) from the desk
  source profile (s(8) = 0.13941397317496962, s(10) =
  0.10439993713656115, s(12) = 0.0811873402793104, s(14) =
  0.06461744365570032, s(20) = 0.03479397714164545).
- **R(d) = |g_tb| / g_bt(d)**, headline R = R(8) (closest,
  strongest-coupling station). Propagated component errors:
  σ(g_bt)/g_bt = floor/|δω| (PRICED floors); σ(g_tb) from the
  gate G0 profile reproducibility (relative 1×10⁻⁴, stated as a
  conservative floor, not a measured A_inf scatter).

## Bars / status

Components PRICED; **R is UNPRICED** — no reciprocity-ratio noise
exists and no synthetic-R licence has been run, so R is reported
as a MEASUREMENT with propagated component errors, never a
verdict (FL-128). The design's question is answered in
measurement language: R of order the priced lineage tolerances
(~1 within a small factor, stable across d) would be consistent
with one mutual coupling; R far from 1, or strongly
d-dependent, kills the strong "same pushback both ways, one
number" form.

## Checkpointing

Runner writes `fl366_state.json` atomically on completion of
each direction's computation.
