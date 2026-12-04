# DESIGN — FL-319: CLOCKS DOWN THE CURVATURE — the δω profile of one source, laid over its space-side curve (FL-306 successor)

**Programme:** STTAZ v2. **Status: DESIGN WRITTEN AND FROZEN
Nov 16, 2026.** Registration: Skyler's stage-2 design, voice
call Nov 11, 2026 (his proposal, approved in-call; flush-list
line FL-319), re-confirmed Nov 16, 2026 ("get it done when
it's ready"). The six rulers/testers (R1–R6) were added at
his in-call question and are part of his design, carried
verbatim into §§4–5. Skyler's part ended at stage 2; stages
3–7 proceed under the standing pipeline. **Venue: LOCAL**
(home lane, desk/perturbative class — FL-306's venue).
Freeze m = 1, λ = 1, γ(field) = 0.5, flat space (G = 0)
throughout. Machinery: `branch_scan.solve_profile` and
`deficit_geometry_compute.deficit_chain` imported
unmodified; the perturbation construction is FL-306's,
generalised to two distinct profiles (§3) in a NEW build
file — FL-306's build is not modified.

---

## 1. The question

FL-306 certified that a lump's internal frequency is
shifted by a neighbour's tail field — δω measured at five
separations, both phase arms, far above the machinery's
floors — and found the response is a two-channel mixture,
not a single mechanism. FL-306 never laid that tick curve
over the source's SPACE-side curve. This item does, for
one source, under a shape bar frozen in this document
before any FL-319 read exists:

> At a ladder of stations down one source knot's tail,
> does the tick-shift profile δω(d) follow the source's
> space-side deficit profile — the share of the bend
> still outside each station — or does it fall away on
> its own shape? And does the profile deepen when the
> source is a bigger lump?

The deliverable (Skyler's payload): a certified
tick-shift-vs-distance curve for one source laid against
its space-side curve — the "rate of clocks per
curvature" map — plus the same ladder around a second,
different-size source.

**Claim fence (FL-306 §1, carried forward verbatim in
effect):** a δω profile is a statement about how one
lump's internal frequency responds to a source's tail
field in this freeze, at the priced separations, in the
perturbative regime. It is NOT a time-dilation
measurement (no two clocks are compared in a shared
evolution; no rate ratio is extracted), NOT a redshift,
NOT a gravity result, and NOT evidence for or against
emergent time or emergent gravity. Even a TRACKS verdict
is a MAP / confrontation result — the tick curve's shape
against the space curve's shape — and licenses no time
or gravity claim by itself. Every verdict name in §6
carries this scope.

## 2. Sources, probe, stations (frozen)

**Probe (both arms of the ladder):** the gated ω = 0.85
reference lump (FL-306's probe: f0 = 1.0633, E = 337.6412,
Q = 365.4534, R_rms = 3.5344). Probes are computed
PAIRWISE — source + one probe per computation, never a
simultaneous array (three-body contamination, per the
FL-224 exploration record; Skyler's design).

**Main source:** the ω = 0.85 knot — the same source
whose space-side deficit profile is on record (the
FL-207 construction; the only tone with the full deficit
record, FL-295 §2). Desk-verified at this freeze
(`fl319-build/fl319_desk.py`, gated route): f0 = 1.0633,
E = 337.6412, Q = 365.4534, R_rms = 3.5344, r_peak =
3.668, A(∞) = 0.059186, κ = √(1 − 0.85²) = 0.5267827.

**Main ladder (frozen):** d ∈ {8, 10, 12, 14, 20} — the
FL-306 judged set, at and beyond its judged tail regime
(pair well bottom d = 7; no judged read inside d = 8, no
extrapolation inward). Both phase arms, θ = 0 (Arm +)
and θ = π (Arm −), at every station. The space-side
coordinate at each station (FL-207 construction,
desk-computed at this freeze from the gated profile and
frozen here):

| d | A(d) | A(d)/A(∞) | s(d) = 1 − A(d)/A(∞) | x = s/s(8) |
|---|---|---|---|---|
| 8  | 0.050934 | 0.8606 | 0.139414 | 1.0000 |
| 10 | 0.053007 | 0.8956 | 0.104400 | 0.7488 |
| 12 | 0.054381 | 0.9188 | 0.081187 | 0.5823 |
| 14 | 0.055361 | 0.9354 | 0.064617 | 0.4635 |
| 20 | 0.057126 | 0.9652 | 0.034794 | 0.2496 |
| 40 (far null only) | 0.059186 | 1.0000 | 0.000000 | — |

**Scaling source (R5):** the ω = 0.80 knot — a genuinely
different-size source: desk-verified at this freeze
E = 997.9093, Q = 1172.3411 (≈ 2.96× and 3.21× the main
source's), f0 = 1.0564, R_rms = 4.6875, r_peak = 5.638,
A(∞) = 0.060925, κ = √(1 − 0.80²) = 0.6000000. (FL-225's
record prints r_peak(0.80) = 5.602; the gated desk route
used here — the same route that reproduces
r_peak(0.85) = 3.668 exactly — gives 5.638, a 0.6%
difference attributable to grid resolution; the ladder
below is frozen from the desk value and does not move.)

**Scaling ladder (frozen):** the main ladder scaled by
the sources' ridge ratio r_peak(0.80)/r_peak(0.85) =
1.5371 (R3: separations set from the source's own
ridge/surface scale), rounded to one decimal at this
freeze: **d ∈ {12.3, 15.4, 18.4, 21.5, 30.7}**, matched
to the main ladder by index. Its space-side coordinates
(desk-computed, frozen):

| d | A(d) | A(d)/A(∞) | s(d) | x = s/s(12.3) |
|---|---|---|---|---|
| 12.3 | 0.050361 | 0.8266 | 0.173405 | 1.0000 |
| 15.4 | 0.053432 | 0.8770 | 0.122998 | 0.7093 |
| 18.4 | 0.055418 | 0.9096 | 0.090390 | 0.5213 |
| 21.5 | 0.056889 | 0.9337 | 0.066255 | 0.3821 |
| 30.7 | 0.059504 | 0.9767 | 0.023325 | 0.1345 |

**Regime fence (R3):** every station of both ladders is
in the source's tail regime — outside rim contact,
separations anchored to the source's ridge scale as
above. The tail-identity gate (§4, G1) is applied to
each source separately; a source failing it is not read.

## 3. Construction (frozen)

FL-306's first-order perturbation, generalised to a
source profile f_s ≠ probe profile f_p. The source at
separation d perturbs the probe's stationary problem
through δs_θ = 2cosθ·f_p f_n + f_n² (f_n = the source's
field over the probe's volume, from the gated source
profile's own interpolant), δμ² = V″(s_p)·δs_θ with
V″(s) = −2 + 3s in this freeze, and
δ(ω²) = ∫δμ² f_p² d³x / ∫f_p² d³x,
δω(d, θ) = δ(ω²)/(2ω_p), ω_p = 0.85. The two frozen
components (overlap/cross and density) are computed and
printed separately at every point — the decomposition is
priced openly, as the flush line requires — and the
judged tick curve is the TOTAL δω. At source = probe =
0.85 the construction reduces to FL-306's exactly; the
calibration gate (§4) proves that reduction numerically
before any new read counts.

- **Back-reaction read (R2):** at every station, the
  swapped computation — the source's own first-order
  shift due to the probe, δω_back(d, θ) =
  δ(ω²)_src/(2ω_src) with the roles exchanged — is
  computed and printed.
- **Floors (FL-306 §3 verbatim):** floor_δω(d) := max
  over (i) quadrature doubling spread, (ii) tail-gate
  propagated spread, (iii) profile doubling spread,
  computed per point per arm per source. A read
  CERTIFIES iff |δω| ≥ 5 × floor_δω.
- **Strain clause (FL-306 §2 verbatim):** any point with
  |δω|/ω_p ≥ 0.05 is flagged PERTURBATION STRAINED,
  printed, and excluded from every fit.
- **Print-before-read:** the build's desk mode prints
  the derivation (including the two-profile θ
  structure), the gated tail quantities, and this
  design's frozen tables BEFORE any δω is computed
  (FL-306 discipline). Construction facts of the
  FL-306 §8 class (derivation details only, identical
  bars) may be recorded in the build file before reads;
  nothing else moves without a new registration.

## 4. Gates (frozen; judged before any bar)

- **G0 — inputs, per source.** FL-304 G0(b)/(c) identity
  gate at the source's and probe's tones (profile
  regenerated by the gated route; identity bands as in
  FL-306 D-G0). Failure: NOT EXTRACTED (gate), named
  tone.
- **G1 — tail identity, per source.** FL-305 G1 form
  applied to the source profile: |κ_fit − κ| ≤ 0.01 and
  tail-fit relative residual ≤ 1% over r ∈ [8, 18]
  (κ = 0.5267827 main; 0.6000000 scaling). Failure:
  NOT EXTRACTED (tail), named source.
- **G-S — stationarity.** FL-306's gate verbatim: the
  superposed field of each arm is stationary in the
  co-rotating frame, max|s(x,t) − s(x,0)| ≤ 1×10⁻¹⁰ over
  the sampled interaction region, both arms, per
  source. (Main source: FL-306's G-S stands as the
  record for the identical construction; the build
  re-verifies it for the scaling source and spot-verifies
  the main source.) Failure: NOT EXTRACTED
  (stationarity), named source/arm.
- **R1a — CALIBRATION GATE (main source).** Before any
  FL-319 read counts, the build must reproduce FL-306's
  certified δω table at d ∈ {8, 10, 12, 14, 20}, both
  arms: |δω_319 − δω_306| ≤ max(10 × floor_306(d, arm),
  0.005 × |δω_306(d, arm)|) at all 10 points. Basis: the
  floors are the instrument's measured noise on the
  identical construction; the 0.5% relative cap guards
  the large d = 8 reads, where 10× floor is ~0.09% of
  the read. Failure at any point: NOT EXTRACTED
  (calibration), named points — no FL-319 read from
  either source counts, because the generalised
  machinery is then unproven on the case it must
  reduce to.
- **R1b — ANCHOR STATION.** d = 12 (both arms, main
  source) is computed FIRST in every build session that
  produces judged reads and re-computed LAST; the two
  computations must agree within max(5 × floor(12, arm),
  1×10⁻⁹) per arm. Failure: the session's reads are NOT
  EXTRACTED (anchor drift).
- **R2 — BACK-REACTION GATE (per station, per arm, per
  source).** ε frozen at **0.02**: a station is READ
  only if |δω_back(d, θ)|/ω_src ≤ 0.02; a station above
  ε is FLAGGED (printed with its reads, excluded from
  every fit). Basis, frozen: FL-295's gate pattern (the
  FL-226 1%-on-background-change gate) carried into this
  construction, whose in-construction background
  quantity is the source's own tone; ε is set below
  FL-306's 0.05 strain clause because the source's
  frozen profile is this item's reference standard, and
  above FL-306's largest certified fractional shift
  (0.0154, d = 8 Arm +) so the gate judges the ladder
  rather than pre-flagging its innermost station by
  construction. If ≥ 2 of an arm's 5 stations flag, that
  arm reads BACK-REACTION LIMITED and no fit issues
  from it.

## 5. Bars (frozen) — with their FL-128 noise pricing

**Noise-scale table (standing rule FL-128 — every bar
below is priced here, beside its statement):**

| Statistic | Measured noise scale (source) | Bar threshold | Headroom |
|---|---|---|---|
| Point read δω(d, θ) | floor_δω per point, FL-306 certified ensemble: 1.7×10⁻⁹ … 1.2×10⁻⁶ across the ladder (tail-gate component dominates) | certification at 5 × floor | weakest certified margin on record 866× (d = 10, Arm −) |
| Shape slope β (main) | σ_β = 1.9×10⁻⁵ (Arm +), 7.1×10⁻⁵ (Arm −) — Monte-Carlo (seed 319, 20,000 draws) on FL-306's certified values + floors, frozen propagation of §5 S1 | TRACKS band [0.95, 1.05] (half-width 0.05) | band edge ≥ 700× σ_β from β = 1's noise; desk β (§7) sits ~0.40 below the band, ≈ 5,600× σ_β away |
| Shape slope β (scaling) | no prior ensemble exists — σ_β computed from the run's own floors by the identical frozen MC before judging; expected scale 10⁻⁵…10⁻⁴ (same instrument class) | same band; **if the run's σ_β > 0.01 the scaling shape read is UNPRICED (noise) and reports measurements only** (frozen degradation) | conditional, printed with the read |
| Deepening comparison (S2) | per-point floors as above; both compared points must certify | ≥ 4 of 5 matched stations, both arms | margins as per point reads |
| Back-reaction fraction | same point floors, on the swapped computation | ε = 0.02 on \|δω_back\|/ω_src | FL-306's largest on-record fraction 0.0154 sits 23% under ε |

### Bar D0 — the nulls (R6; judged FIRST)

FL-306 Bar D0 verbatim, per source: (i) **zero-source
control** — source amplitude set to zero in the
identical code path (d = 10-equivalent and d =
20-equivalent stations, both arms): δω must read
EXACTLY 0 (|δω| ≤ 1×10⁻¹²); (ii) **far null** — main
source at d = 40 (computed for this bar only):
|δω(40)| ≤ max(5 × floor_δω(40), 1×10⁻⁴) in both arms
(basis FL-306's: e^{−2κ·40} ≈ e^{−42} is zero for any
physical purpose). Failure of either: NOT EXTRACTED
(null, construction / far), named — nothing else judges
for that source.

### Bar D1 — detection (per source, per arm)

At the source's ladder: δω certifies (§3) at ≥ 4 of 5
points → **SHIFT DETECTED (source, arm)** and the
certified table is the read. ≤ 3 → **NO SHIFT WITHIN
FLOOR (source, arm)**, reporting the priced upper bound
max_d (|δω| + 5 × floor). (The main source's detection
is expected to reproduce FL-306's D1 outcome through
the calibration gate; it is judged, not assumed.)

### Bar S1 — the shape bar (R4; the headline)

Per source, per arm, over the arm's certified, unflagged,
unstrained points (≥ 4 required, else the arm's shape
read is UNCLEAR (certification)):

- x_i := s(d_i)/s(d_1), y_i := |δω(d_i)|/|δω(d_1)|,
  with s(d) the frozen §2 table for that source and
  d_1 the ladder's innermost station;
- β := through-origin least-squares slope
  Σx_i y_i / Σx_i²; σ_β from the frozen Monte-Carlo
  propagation (seed 319; per-point Gaussian draws at
  the run's own floors on the signed δω, full
  renormalisation per draw, 20,000 draws, σ_β = std of
  the drawn β);
- **TRACKS** iff β ∈ [0.95, 1.05] AND no shape break
  (below). Basis for the band: the Einstein-share
  grammar of FL-295's Bar C1, carried verbatim — β = 1
  is the statement "the tick-shift share remaining
  outside each station equals the bend share remaining
  outside it, station by station"; the ±5% band is the
  programme's frozen share band, and §5's noise table
  shows it is ≥ 700× the instrument's σ_β, so the band
  judges physics, not noise.
- **Shape clause:** any fitted station OTHER than the
  normalisation station d_1 (whose residual is 1 − β by
  construction and is printed, never judged) with
  |y_i − βx_i| > 3 × floor_y,i → **SHAPE BREAK** named
  at that station, where floor_y,i := y_i ×
  √[(floor_i/|δω_i|)² + (floor_1/|δω_1|)²]. A shape
  break voids the arm's TRACKS read: the profile is
  not a single-rate law under this overlay, whatever β
  says. No refit, no station dropped to repair it.
- β < 0.95 without a break → **DOES NOT TRACK — TICKS
  FALL FASTER THAN THE BEND** (the tick curve is
  concentrated closer-in than the bend remainder).
  β > 1.05 without a break → **DOES NOT TRACK — TICKS
  REACH FARTHER THAN THE BEND**.
- Printed with every shape read: β ± σ_β, every
  station's x_i, y_i, residual and floor_y,i, and each
  channel's own β (cross-only, density-only — the
  decomposition priced openly, descriptive).

### Bar S2 — the scaling bar (R5)

Matched by ladder index, per arm: the scaling profile
**DEEPENS WITH SOURCE E/Q** iff |δω_scaling(d_i)| >
|δω_main(d_i)| at ≥ 4 of 5 matched stations, with both
compared points certified (uncertified or flagged
points are named and count as non-deepening). ≤ 1 of 5
→ **DOES NOT DEEPEN**. 2–3 → **DEEPENING MIXED**,
stations named. Printed: the per-station depth ratios
and the anchor-index (i = 3) ratio. (The prediction
being priced is the flush line's: the same ladder
around a source with ≈ 3× the E and Q carries a deeper
tick profile. The bar judges the reads, not the
prediction's plausibility.)

## 6. Verdict grammar (closed list; the §1 fence is part of every name)

Headline (exactly one, assembled in this order):

- **NOT EXTRACTED (gate / tail / stationarity /
  calibration / null / anchor)** — named clause; no
  reads count.
- **TICK PROFILE TRACKS THE SPACE CURVE — MAP RESULT,
  THIS FREEZE** (D0 pass; D1 detects; S1 TRACKS on both
  main arms; no shape break): the licensed sentence is
  *"the tail-driven tick-shift profile of the ω = 0.85
  source is distributed down its tail as the source's
  accumulated bend is, station by station, within the
  frozen share band, in this freeze."* Nothing beyond
  that sentence — in particular no statement about time
  dilation, clocks in shared evolution, redshift, or
  gravity (§1 fence).
- **TICK PROFILE DOES NOT TRACK THE SPACE CURVE —
  MAP RESULT, THIS FREEZE** (S1 fails on ≥ 1 main arm),
  with the direction and any SHAPE BREAK stations
  named, and β ± σ_β printed per arm: the tick curve's
  shape is priced against the space curve and is not
  it — itself a confrontation result, reported with its
  numbers.
- **NO SHIFT WITHIN FLOOR** (D1 detects on neither main
  arm): the printed bound is the result.
- **UNCLEAR (named cause)** — certification, anchor, or
  back-reaction failure that leaves < 4 fittable points
  on a main arm without a gate failure above.

Riders (appended, never replacing the headline): the
scaling arm's S1 read (TRACKS / DOES NOT TRACK /
UNPRICED (noise) / UNCLEAR, named), the S2 read
(DEEPENS WITH SOURCE E/Q / DOES NOT DEEPEN / DEEPENING
MIXED), and any BACK-REACTION LIMITED arm. FL-306's
verdict (PHASE RULE FAILS, VB on record) is NOT
re-judged by this item; the calibration gate reproduces
its table as an instrument check, and its phase/decay
bars are not re-run.

## 7. QC self-check (stage 3 — the filter, applied on the face)

- **Outcomes teach different things?** Yes. TRACKS would
  be the first priced statement that the model's tick
  response is distributed the way its bend is — the
  share grammar's positive branch. DOES NOT TRACK with
  a priced β and named shape breaks kills the naive
  share picture in this grammar and prices what the
  tick curve actually does. The scaling arm is genuinely
  open in both directions (no desk table exists for a
  0.80 source; deepening with E/Q can fail). A
  calibration-gate failure would be a major instrument
  finding about the programme's flagship clock
  machinery. Each branch sends the programme somewhere
  different.
- **Instrument separates the rivals?** The rivals are
  (share-tracking, β = 1) vs (tail-shaped fall-off,
  β ≈ 0.5–0.65 class) vs (nothing above floor). The
  desk separation is decisive: σ_β ≈ 2×10⁻⁵…7×10⁻⁵
  against a β gap of ~0.4 — a ~5,600× separation — and
  the per-station shape residuals on the calibration
  table exceed their 3 × floor_y bars by ~10³. The
  instrument is not the weak point of this item; the
  overlay grammar is the question, and it is frozen
  above so it cannot be renegotiated after reads.
- **Desk expectation, stated on the face (from the
  calibration ensemble, §5's table — computed at this
  freeze from FL-306's certified numbers, printed in
  `fl319-build/fl319_desk_numbers.json`):** main-arm
  β_desk = 0.5574 (Arm +), 0.5515 (Arm −); pure-cross
  β = 0.6253, pure-density β = 0.5178 — the total sits
  between its channels, as FL-306's mixture requires.
  Under the frozen S1 grammar the main arm is therefore
  EXPECTED to read DOES NOT TRACK with shape breaks at
  multiple stations. This is recorded now, before any
  FL-319 read, so the outcome — when it lands — is a
  confirmation of a priced expectation, not a surprise
  and not a licence to move the bar. The item's open
  content is the scaling arm, the back-reaction
  behaviour at the scaled stations, and the certified
  pricing itself. (FL-306's QC named its foreseeable
  outcome classes the same way; a foreseeable headline
  with genuinely open riders is not bunk — the QC death
  condition is outcomes that teach nothing in ANY
  branch, which is not the case here.)
- **Data exist?** Yes: both gated profiles regenerate by
  the on-record route (desk-verified at this freeze,
  §2); FL-306's certified table is on disk; the FL-207
  deficit construction is imported machinery with its
  own gate record (FL-295 stage 1).
- **Buildability gate (standing rule):** every ladder
  step is buildable with the named machinery — the
  two-profile generalisation is the only new code, and
  the calibration gate is its build-time proof; every
  written window edge in §§2/4/5 matches a computed
  quantity in the build (stations, κ values, A tables,
  ε, band edges all printed above from the desk run).
- **QC VERDICT: PASS.** Named risks on the face: the
  generalised construction could fail calibration
  (then NOT EXTRACTED (calibration) is the result and
  the generalisation, not the model, is at fault); the
  scaling arm's far stations (d = 30.7) may sit near
  floor (its reads then certify or not, honestly); the
  d = 8 main station's back-reaction fraction (0.0154
  on record) sits within 23% of ε — the gate has real
  teeth exactly where it should.

## 8. Build and estimates

- Build: `fl319-build/fl319_domega.py` (modes: desk |
  gate | perturb | judge), checkpoint JSON per
  (source, d, arm) with atomic tmp+rename (Skyler's
  checkpoint rule); the desk mode prints the derivation
  and the frozen tables before any read.
- **ESTIMATE — build: ~3–4 h** (basis: FL-306's build
  ~2 h actual class, plus the two-profile generalisation
  and the second source's gates/ladder).
- **ESTIMATE — run: ~1–2 h** (basis: FL-306's perturb
  load — 5 stations × 2 arms × 2 resolutions — ×2
  sources, plus back-reaction swaps, nulls, and anchor
  repeats; desk/perturbative class, wall-clock, not a
  bar).
- Judged ON COMPLETION by the build's judge mode under
  §§4–6 exactly; results filed as
  `RESULTS-fl319-clocks-down-the-curvature-YYYY-MM-DD.md`
  (date of the run) with the verdict entered in the
  Verdict Box and the flush-list line updated.
- Lane: home (the rig, the profiles, and the family are
  all local; FL-306 precedent). One heavy local job at a
  time; the perturb stage sequences behind any running
  heavy job and checkpoints per point so a kill costs
  at most one point.

## 9. Fences

- Bars frozen at this writing (Nov 16, 2026), before any
  FL-319 read exists. Nothing in §§2/4/5 moves without
  a new registration.
- The §1 claim fence survives every outcome, including
  TRACKS: this item produces a δω-profile-vs-deficit-
  profile MAP in a freeze. Any use toward a time or
  gravity claim is a NEW stage-2 question for Skyler.
- FL-306's, FL-295's, FL-300/301/302's and FL-294's
  verdicts stand exactly as filed; this item re-judges
  none of them.
- FAILs, bounds, flags and NOT EXTRACTEDs are recorded
  verbatim, never erased.

*End of design. Frozen Nov 16, 2026.*
