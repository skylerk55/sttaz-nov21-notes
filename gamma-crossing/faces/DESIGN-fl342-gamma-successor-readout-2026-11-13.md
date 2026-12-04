# DESIGN — FL-342: GAMMA SUCCESSOR READOUT — a fit that can price the exact radial curve, for the SAME question FL-316 asked (PHYSICS)

**Programme:** STTAZ v2. **Status: DESIGN WRITTEN AND FROZEN
Nov 13, 2026.** Registration class: **SUCCESSOR READOUT** —
commissioned by Skyler on the Nov 13, 2026 voice call
("do the other things too you just suggested"), after
VB-R93 was delivered to him with the successor-readout
question named. **Scope of this registration: design + QC +
registration ONLY. No real read is run under this design
until the §4 pricing stage-gate is discharged (§4.3).**
Fences carried: bars priced from measured noise before any
verdict (FL-128); verdicts only from real files (FL-146);
fail-closed; FL-102 model units only; freeze m = 1, λ = 1,
γ(field) = 0.5 — this item changes no dial and runs no new
background.

---

## 1. Why this item exists — FL-316's failure is localised, and the localisation names the successor

FL-294's γ = 0.99999931 (VB-R73) rests on one instrument
family. FL-316 was the independent second instrument: the
analogue-gravity excitation-metric readout. It ran clean —
Gate A0 background certification PASS, principal-symbol
licence PASS, Gate A1 controls PASS — and its lapse side
priced the background's mass cleanly (M_exc = 0.441171 vs
ADM M = 0.441225, agreement 1.2×10⁻⁴). Its γ read missed:
**γ_exc = 1.04957117 vs the frozen Bar A2 band 0.0370
(deviation 0.049572) — READOUT NOT ADOPTED (VB-R93).**

FL-316's own results record localises the failure, and the
localisation is quantitative, not impressionistic:

- By construction B_exc(r) = (1 − 2m(r)/r)⁻¹, with m(r)
  already constant (= M) across the fit window [15, 25].
  Hence B_exc − 1 = 2Mx/(1 − 2Mx), x = 1/r, carries its
  exact second-order component (+4M²x² ≈ +0.044 in
  coefficient units at this window, where 2M/r ∈
  [0.035, 0.059]).
- FL-316's frozen fit form was LINEAR: B ≈ 1 + c_B·x. A
  linear form fitted to that exact curve absorbs the
  higher-order terms into c_B. Series through x³ with the
  window's uniform-r weighting (Σx³/Σx² = 0.05333,
  Σx⁴/Σx² = 0.002899 at M = 0.441225) predicts
  c_B ≈ 2M + 4M²(0.05333) + 8M³(0.002899) = **0.92598**,
  vs FL-316's measured **c_B = 0.926081** — agreement
  1.1×10⁻⁴. The bias mechanism is closed arithmetically:
  the frozen linear form prices the window-averaged
  curvature of the exact B profile, at radii where the
  weak-field linear form is only a ~5%-accurate
  description of it. The mass side is untouched by this
  (A-fit RMS 8.6×10⁻⁷; M_exc vs ADM above).

So the open question is exactly one: **does an estimator
that can price the exact radial curve recover a γ_exc
that agrees with FL-294, or does the excitation metric's
γ genuinely differ?** FL-316's record states on its face
that a different fit form or window is a NEW design, not
a repair. This is that new design. It asks the SAME
question (independent γ from the analogue/excitation
metric), on the SAME extracted data, with the estimator
as the only changed element.

**Governing fence (carried from FL-316 §1, verbatim in
intent):** analogue gravity prices KINEMATICS ONLY — the
geometry excitations experience. No outcome of this item
licenses an emergent-gravity or emergent-time claim.

## 2. Fences (faced head-on)

- **FL-294 is not re-judged — again.** The judged
  direction is one-way, exactly as FL-316 §2: agreement
  CONFIRMS FL-294 by a second instrument; disagreement
  retires THIS readout family. FL-294 (VB-R73) stands
  exactly as filed under every outcome, and no outcome
  line may be quoted as re-judging it.
- **FL-316 is not repaired, re-run, or re-judged.** Its
  verdict (VB-R93) stands. This item consumes FL-316's
  extracted profiles as DATA (`fl316-build/
  profiles_exc.npz`, with `fl316-build/ckpt/` as the
  provenance record); it does not touch FL-316's build,
  bars, or grammar. FL-316's frozen linear fit is carried
  here only as licence case L0 (§3.3) — a machinery
  provenance check, not a judged read.
- **The clock candidate is NOT carried.** FL-316's Bar
  A3 declined the g₀₀ clock candidate on shape; that
  question is closed in FL-316 and is not reopened here.
  This item is γ only.
- **Same background, same extraction, no substitutes.**
  The background is FL-294's certified rung (G* =
  0.0056214, γ = 0.99999931) exactly as consumed by
  FL-316; Gate A0 and the controls are carried (§3.1).
  If the extracted profiles cannot be consumed from the
  archive as filed, the item reads NOT EXTRACTED
  (archive), named — the build does not re-extract under
  new choices or substitute a neighbouring-G profile.
- **RUN-ALL-PATHS (Skyler's standing rule, Nov 10,
  2026).** The fit-form question has several defensible
  answers; this design does NOT pick one. All four
  variants in §3.2 are built, licensed, priced, and read,
  and the variant SET's outcome is the result (§5).
  Selecting post hoc the variant nearest FL-294's value
  is forbidden on the face of the grammar: inter-variant
  spread is itself a reported verdict component.
- **No real read before priced bars (FL-128).** The
  agreement-bar FORM is frozen in §4; each variant's
  numeric floor is measured in the licence stage (on
  synthetic and partner data only) and locked in a bars
  file whose hash the read stage checks before it will
  run (§4.3). Until that file exists, this design
  registers UNPRICED bars and licenses measurements only
  — no γ verdict of any kind.

## 3. Construction (frozen)

Machinery: new `fl342-build/`; FL-316's build is imported
read-only (extraction arrays + fit utilities consumed,
never modified). Print-before-read discipline: every
variant's fit route and the licence suite print to the
build record BEFORE the real-read stage is unlocked.

### 3.1 Carried gates (verbatim from FL-316)

- **Gate A0 — background certification:** as FL-316 §4 —
  the archived rung background reproduces FL-294's
  printed A(G*) = +6.95×10⁻⁷ and γ = 0.99999931 to the
  record's gate tolerances (FL-316 measured |ΔA| =
  1.7×10⁻¹⁰, |Δγ| = 4.8×10⁻⁹). Discharge route: consume
  FL-316's `ckpt/gate.json` (hash recorded in the build
  record) AND re-verify the two printed values from
  `profiles_exc.npz` headers at build; any mismatch
  reads NOT EXTRACTED (background), named.
- **Gate A1 — controls (carried):** (C-a) vanishing
  background returns Minkowski exactly (FL-316 measured
  max |A_exc − 1| = |B_exc − 1| = |D| = 0.00, tolerance
  1×10⁻⁹); (C-b) the G = 0 lump manufactures no geometry
  — no γ priceable from a G = 0 background. Carried
  verdicts are consumed from `ckpt/controls.json` (hash
  recorded), AND each §3.2 variant, applied to the flat
  control arrays, must fail its own floor test (no
  priceable γ) — a variant that prices a γ from flat
  data fails Gate A1 for that variant, named, and is
  excluded from the read (the item proceeds on the
  surviving variants; if none survive, NOT ADOPTED
  (control)).

### 3.2 The four fit variants (all frozen; all run)

Common inputs: A_exc(r), B_exc(r) from
`profiles_exc.npz`; the ν∞ normalisation exactly as
FL-316 froze it (tail fit on [30, 40], ν∞ = +0.01115118
as measured there; its spread enters §4 floors).
M_A denotes the lapse-side mass; γ_V := (B-side
coefficient) / (2 M_A) unless a variant defines γ
directly. Primary window W0 = [15, 25] (FL-316's frozen
window) unless a variant's definition says otherwise.

- **V1 — EXACT-INVERSE.** Fit the exact form in the
  variable where it is linear: B_exc(r)⁻¹ = 1 − 2 M_B·x,
  least squares over W0 (intercept frozen at 1). γ_V1 =
  M_B / M_A, with M_A from FL-316's frozen A-fit route
  on W0. Companion gate, frozen: the pointwise mass
  function m(r) := (r/2)(1 − B_exc⁻¹) is printed across
  W0; if its drift across W0 exceeds the §4.2 licence-
  priced drift floor, V1 reads NOT PRICED (m-drift) for
  that variant — the constant-m premise it prices is
  itself checked, not assumed.
- **V2 — SECOND-ORDER EXPANSION.** Fit B_exc − 1 =
  c₁x + c₂x² over W0 (partner: + c₃x³, printed);
  γ_V2 = c₁ / (2 M_A′), where M_A′ is the A-side mass
  from the matched second-order A fit A_exc = 1 −
  2M_A′x + a₂x² over W0 (partner printed). This variant
  removes the +4M²x² absorption by construction and
  prices whether M_A is stable under the same
  correction that moves c_B.
- **V3 — WIDE WINDOW.** FL-316's frozen LINEAR fit form,
  unchanged, on the wide window W3 = [25, 38] (partner
  [28, 39]); M_A from the same linear A fit on the same
  window; γ_V3 as FL-316's ratio. The linear bias
  shrinks ∝ ⟨x⟩ (≈ ×0.6 vs W0) while the signal B − 1
  shrinks with it — whether the window alone reaches
  inside the band is measured, not assumed. Frozen
  caution on the face: W3 overlaps FL-316's ν∞ tail-fit
  region [30, 40]; the normalisation floor for V3 is
  therefore re-measured in the licence stage with a
  disjoint-tail partner (tail fit on [32, 40] and
  [35, 40] variants), not imported from FL-316's W0
  floors.
- **V4 — JOINT NONLINEAR EXACT-CURVE.** Nonlinear least
  squares of the two-parameter exact family
  B_model(r) = (1 − 2Mx)^(−γ) over W0 (γ = 1 returns
  the exact Schwarzschild-form B; γ is a direct fit
  parameter, not a ratio), jointly reported with the
  A-side fit A_exc ≈ 1 − 2M_A x on W0 (FL-316's route):
  γ_V4 is the fitted γ; the fitted M vs M_A consistency
  is printed (descriptive, not a bar). Initialisation,
  bounds (M ∈ [0.1, 1.0], γ ∈ [0.5, 1.5]), and the
  optimiser route are frozen in the build record before
  the licence runs.

### 3.3 Licence — synthetic exact-curve data, true γ known (frozen; runs BEFORE any real read)

All licence data are synthetic profiles built on the
same radial grid and window set as the real arrays, with
the ADM-scale mass M₀ = 0.441225 (the real background's
mass, so the bias sizes are the real ones):

- **L0 — provenance / bias closure.** FL-316's frozen
  linear estimator, applied to the exact synthetic curve
  B = (1 − 2M₀x)⁻¹, A = 1 − 2M₀x on W0, must return
  c_B within 2×10⁻³ of the series prediction 0.92598
  (§1) and γ within 2×10⁻³ of FL-316's measured
  1.04957117-class value for that curve; and applied to
  FL-316's real archived profiles it must reproduce
  γ_exc = 1.04957117 at print precision (FL-146
  cross-check that the consumed data are FL-316's data).
- **L1 — exact γ = 1 recovery.** A = 1 − 2M₀x,
  B = (1 − 2M₀x)⁻¹ (γ_true = 1). Every variant must
  recover |γ_V − 1| ≤ 0.005.
- **L2 — known γ ≠ 1 recovery.** B = (1 − 2M₀x)^(−γ_t),
  A = 1 − 2M₀x, for γ_t ∈ {0.90, 1.10}. Every variant
  that claims γ-sensitivity must recover |γ_V − γ_t| ≤
  0.01 on both cases. (V1's recovery here is first-order
  exact by construction — B⁻¹ = (1 − 2M₀x)^(γ_t) ≈
  1 − 2γ_tM₀x — and its second-order residual is exactly
  what this case measures; no variant is exempt.)
- **L3 — m-drift contamination.** m(r) rising through
  the window (m(r) = M₀·(1 − 0.15·exp(−((r − 15)/6)²))
  − class profile, printed in the build record),
  B = (1 − 2m(r)/r)⁻¹, A from the matching ν profile.
  Each variant must either recover γ within its L1/L2
  tolerances OR fail closed through its own gate (V1's
  m-drift gate; V2/V4 fit-RMS floor; V3 window partner
  spread) — a variant that silently returns a shifted
  γ on L3 fails the licence.
- **Licence verdict:** LICENSED per variant iff L0–L3
  pass for that variant. A variant that fails its
  licence is excluded from the read and the exclusion is
  part of the result. If NO variant is licensed, the
  item reads NOT ADOPTED (licence) and stops — no real
  read is attempted.

**Licence tolerance basis (frozen):** the tolerances
(0.005 / 0.01) sit well under FL-316's agreement band
(0.0370) and under half the deviation being adjudicated
(0.0496 / 2 ≈ 0.025): an instrument that cannot recover
a known γ to better than half the effect under judgement
cannot adjudicate the effect (FL-128, applied at licence
stage).

## 4. Bars (form frozen; numeric floors priced at licence stage — §4.3)

### 4.1 Agreement bar (per variant, form frozen from FL-316 §4)

**|γ_V − 0.99999931| ≤ max(5 × floor_V, 0.01)**, judged
per licensed variant. Basis carried from FL-316: 1% is
the floor of the band form; the multiplier prices the
variant's own measured noise, never FL-294's precision.

### 4.2 floor_V — components (all measured in the licence stage, on synthetic / partner data only)

floor_V := max of: (i) window-shift spread (partners
[14, 24] / [16, 26] for W0 variants; [28, 39] partner
for V3); (ii) radial-grid decimation spread (×2, ×4, as
FL-316); (iii) ν∞ normalisation spread (order-1 vs
order-2 tail variants; for V3, the disjoint-tail
partners of §3.2); (iv) licence recovery error (max
|γ_V − γ_true| over L1–L2). For V1, the m-drift gate
threshold is the L3-measured drift at which recovery
leaves tolerance. FL-316's measured W0 floors (window
3.14×10⁻³, decimation 4.2×10⁻⁶, normalisation
7.40×10⁻³, floor_γ = 7.40×10⁻³) are the recorded scale
expectation, NOT imported values — every component is
re-measured per variant.

### 4.3 Pricing stage-gate (fail-closed)

The licence stage writes `fl342-build/bars.json`
(per-variant floor_V, band, licence verdicts, and the
hash of `profiles_exc.npz` consumed) BEFORE the read
stage exists as a runnable mode. The read stage refuses
to run without that file and hash match. **Until
bars.json exists, this item's bars are UNPRICED under
FL-128 and no γ number from the real profiles may be
quoted as a verdict input.** (Descriptive machinery
prints — L0's reproduction of FL-316's own filed number
— are provenance checks on FL-316's record, not reads
under this item.)

## 5. Verdict grammar (closed list; the §1 kinematic fence is part of every name)

Per-variant outcome (each licensed variant, exactly one):
**VARIANT AGREES** (|γ_V − 0.99999931| ≤ its priced
band) / **VARIANT DISAGREES** (outside its band) /
**VARIANT NOT PRICED** (named gate: m-drift, fit floor,
control) / **VARIANT NOT LICENSED** (§3.3).

Headline (exactly one):

- **CROSS-CHECK CONFIRMED (KINEMATIC ONLY)** — at least
  two licensed variants with DISJOINT bias mechanisms
  (the exact-form class V1/V2/V4 vs the window class V3
  count as disjoint from each other; variants inside the
  exact-form class count as one mechanism for this
  clause) return VARIANT AGREES, AND every licensed
  variant's γ_V lies within the combined floors
  (max pairwise |γ_Vi − γ_Vj| ≤ floor_Vi + floor_Vj).
  Licensed sentence, exactly: *"a successor readout of
  the excitation metric, by an estimator licensed on
  exact-curve data, carries γ agreeing with FL-294's γ
  inside its priced band — FL-294 is confirmed by a
  second instrument (kinematics only)."*
- **SUCCESSOR READ ADOPTED — SINGLE MECHANISM
  (KINEMATIC ONLY)** — agreement holds but only within
  one bias-mechanism class, or the mutual-consistency
  clause fails while ≥ 1 variant agrees: the confirming
  variant(s) named; the confirmation is weaker and says
  so.
- **VARIANTS DISAGREE** — licensed variants straddle the
  target beyond combined floors with no variant
  excludable on a named gate: the spread is the result;
  no variant is selected; FL-294 unconfirmed by this
  route, and unrebutted (§2).
- **SUCCESSOR READ NOT ADOPTED** — every licensed
  variant returns VARIANT DISAGREES, or no variant is
  licensed, or Gate A1 excludes all variants: the
  excitation-metric readout family is retired on this
  question; FL-294 stands as filed (§2).
- **NOT EXTRACTED (background / archive / machinery)**
  — named; fail-closed.

## 6. QC self-check (the filter, applied on the face)

- **Rivals distinct, every landing teaches?** Yes. The
  rivals are: (R1) FL-316's miss was pure fit-form bias
  and the excitation metric's γ is FL-294's γ; (R2) the
  excitation metric's γ genuinely differs from the
  orbital/shape γ — the two instruments measure
  different geometry in this model; (R3) the extraction
  itself manufactures the B-side curvature. Landings:
  R1 → CONFIRMED (the headline number gains its second
  instrument; gap 2 of the self-disproof programme
  closes); R2 → NOT ADOPTED / VARIANTS DISAGREE with
  bias-corrected variants converging away from 1 — a
  real, publishable-grade instrument finding, not a
  null; R3 → Gate A1 / licence convict before any judged
  read. No landing is silent.
- **Instrument separates the rivals?** The bias under
  adjudication is calculable in closed form (§1: series
  prediction matches FL-316's measured c_B to 1.1×10⁻⁴),
  so the licence can demand recovery of KNOWN γ on
  exact curves at the real radii and real mass — an
  estimator that cannot do that is excluded before it
  touches the real profiles (L1/L2), and an estimator
  that can do it but is fooled by mass-function drift is
  caught by L3. The four variants' bias mechanisms are
  disjoint by construction (exact-inverse algebra /
  explicit series terms / window geometry / joint
  nonlinear family), so agreement across classes cannot
  be one shared artefact wearing four costumes.
- **Data exist?** Yes, verified on disk at design time:
  `fl316-build/profiles_exc.npz` + `ckpt/{gate,
  linearise,controls,read,judge}.json` (read.json carries
  FL-316's full fit record incl. partner/decimation/
  normalisation floors); FL-294's numbers record in
  `fl294-build/`. No new solver run, no new background,
  no outside data.
- **QC verdict: PASS.** Named risks on the face: (a)
  V3's signal shrinks with radius while the profile's
  fit RMS does not — V3 may return NOT PRICED or a wide
  floor; that is a licensed landing, not a defect.
  (b) V1's result is near-determined IF m(r) is exactly
  constant on W0 — which is why V1 alone can never
  carry CONFIRMED (the disjoint-mechanism clause,
  §5) and why its m-drift gate is a gate, not a print.
  (c) The whole item inherits FL-316's extraction; if
  the extraction (not the fit) is the artefact, R3's
  gates are the catch — stated, not hidden.

## 7. Build and estimates

- Build: `fl342-build/fl342_readout.py` (modes: gate |
  licence | price | read | judge; `read` refuses without
  the §4.3 bars file). Checkpoint JSON per stage (atomic
  tmp+rename). The licence suite and every variant route
  print BEFORE the read stage is unlocked.
- **Venue: LOCAL (home lane, light)** — fits and licence
  synthetics over archived profiles; no solver run, no
  heavy token, no Kaggle slot.
- **ESTIMATE — build: ~2–3 h** (basis: FL-316's full
  build incl. derivation ran ~1 h of desk compute once
  its design existed; FL-342 reuses that extraction and
  its load is the four-variant licence suite, comparable
  to FL-335's analyser+licence ~1 h plus the V4 nonlinear
  route).
- **ESTIMATE — run: ~30 min** (basis: FL-316's read
  stage — fits over 5001-point windows plus partners and
  decimations — was desk-minutes class; ×4 variants plus
  licence synthetics stays in that class; wall-clock,
  not a bar).
- Judged ON COMPLETION under §§4–5 exactly; results
  record to be filed as `RESULTS-fl342-gamma-successor-
  readout-<run date>.md`. Stages 4–7 follow through the
  standing pipeline; the real read runs only after the
  §4.3 pricing stage-gate discharges.

## 8. Fences

- Bars' FORM frozen at this registration (Nov 13, 2026)
  under Skyler's Nov 13, 2026 commission; numeric floors
  are priced only by the §4.3 licence-stage procedure —
  any other change to a bar, window, variant, or licence
  tolerance is a new registration, not an amendment.
- A build-stage correction of the FL-302 A1 class
  (construction facts only — e.g. the optimiser's
  implementation route for V4 — recorded BEFORE any
  read, identical bars) may be recorded in the build
  file; nothing else moves.
- FAILs, NOT ADOPTEDs, and excluded variants are
  recorded verbatim, never erased. FL-294 (VB-R73),
  FL-316 (VB-R93), and FL-295 stand exactly as filed
  under every outcome of this item.

*End of design. Frozen Nov 13, 2026.*
