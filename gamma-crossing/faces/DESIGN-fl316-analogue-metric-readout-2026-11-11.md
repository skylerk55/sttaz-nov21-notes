# DESIGN — FL-316: ANALOGUE-GRAVITY EXCITATION-METRIC READOUT — an independent γ from the metric excitations propagate in, and g₀₀ as a field-native clock-rate candidate (FL-312 SURVEY item 3, STRONG FIT)

**Programme:** STTAZ v2. **Status: DESIGN WRITTEN AND FROZEN
Nov 11, 2026.** Registration class: **FL-312 CROSS-PHYSICS
LANE** — designed under Skyler's Nov 11, 2026 authorisation
of the expansion beyond the soliton family, recorded in the
addendum to `ANCESTORS-LANE-2026-11-11.md`. Fences: borrow
methods, never numbers; validation gate inside the frozen
model before the technique is trusted; bars frozen before
runs; fail-closed; FL-102 model units only.
**Source method:** FL-312 survey §3. Analogue gravity
(Unruh 1981; Volovik's superfluid-vacuum programme;
Gordon's 1923 optical metric as ancestor): linearise the
dynamics around an inhomogeneous background; the small
excitations obey a wave equation in an effective metric
built from the background — read off the linearised
theory, not fitted. Survey classification: **TECHNIQUE.**
**Venue: LOCAL** (home lane). Freeze m = 1, λ = 1,
γ(field) = 0.5; the background is the model's OWN
gravity-coupled solution (the model's gravity coupling at
its certified rung, §3) — this item changes no dial.

---

## 1. Why this item exists — a second instrument for the headline number, and a clock definition that comes from the field

FL-294's γ = 0.99999931 — the programme's headline number —
currently rests on ONE instrument family: the orbital/shape
reads of the gravity-coupled runs. No route independent of
those instruments exists. The analogue readout is the only
survey candidate that offers one: linearise the frozen
model around its own gravity-on lump, extract the effective
metric the excitations propagate in, and price that metric's
γ by the metric's own coefficients — a different instrument
measuring the same claimed geometry.

The same extraction yields a second read. The excitation
metric's g₀₀ profile is a candidate DEFINITION of the
emergent clock rate that comes from the field equations
themselves — not from parking an oscillator and extracting
its phase, the route that failed three times (FL-219 DEAD,
FL-226 partial, FL-295 UNCLEAR; FL-297: the parked rate
unstable across honest reads). This item prices whether
that candidate exists and what shape it has.

**The survey's fence, written into this design as a
governing clause (not a caveat):** analogue gravity prices
KINEMATICS, not dynamics. The readout checks the geometry
excitations EXPERIENCE; it does not, by itself, show that
the model's gravity coupling GENERATES that geometry, and
it licenses NO emergent-gravity claim. A γ agreement is a
cross-check between two instruments. A g₀₀ profile is a
clock-rate CANDIDATE. Any use of either toward "emergent
gravity" or "emergent time" is a NEW stage-2 question for
Skyler, not a continuation of this item. §5's verdict names
carry this scope with them.

## 2. Fences (faced head-on)

- **FL-294 is not on trial here.** The judged direction is
  one-way: a γ_exc mismatch outside the frozen band kills
  the READOUT's adoption, not FL-294 (survey §3, verbatim
  in intent). FL-294's verdict stands as filed under every
  outcome of this item, and no outcome line may be quoted
  as re-judging it.
- **FL-295's profile is raw material, not a target.** The
  g₀₀ shape comparison (Bar A3) is made against FL-295's
  RAW (uncertified) slowing profile — centre ≈ 0.15,
  ridge ≈ 0.17, → 0 far, as recorded in
  `fl295-build/array_stations.json` / `array_station_*.json`
  and summarised in survey §3. FL-295's verdict was
  UNCLEAR (instrument); agreement would not certify
  FL-295's reads, and disagreement would not falsify them.
  The bar judges the CANDIDATE's shape, nothing else.
- **The background is certified or the item does not
  run.** The linearisation background is FL-294's
  certified rung (G* = 0.0056214, A(G*) = +6.95×10⁻⁷,
  γ = 0.99999931; `RESULTS-fl294-exact-rung-einstein-
  crossing-2026-11-10.md`; profiles in
  `fl294-build/profiles/`, numbers in
  `fl294-build/fl294_numbers.json`). Gate A0 verifies the
  archived background against FL-294's printed values
  before any linearisation; if the exact-G* profile
  cannot be reconstituted from the archive, Gate A0 reads
  NOT EXTRACTED (background), named — the build does not
  quietly substitute a neighbouring-G profile (the
  bracketing profiles in `fl260-build/profiles/` are NOT
  licensed substitutes under this design; using them
  would be a new registration).
- **One background, one frame, frozen ansatz.** The
  extraction is performed in the background lump's rest
  frame under a static, spherically symmetric ansatz
  (§3). If the linearised system's principal symbol does
  not reduce to a single Lorentzian metric in that frame
  (e.g. birefringent branches — two metrics for two
  polarisation sectors), the outcome is named
  (NO SINGLE METRIC, sectors printed) rather than
  averaged into one.

## 3. Construction (frozen)

Machinery: new `fl316-build/`; the production gravity-
coupled solver route (`fl294-build/step9_gravity_arch.py`
class) imported unmodified for the background; the
linearisation is this item's build, its algebra printed
in-build BEFORE any read (print-before-read discipline).

- **Linearisation (frozen route).** Perturb the frozen
  model's field equations — including its own gravity
  coupling exactly as implemented in the production
  solver — about the certified background
  φ_bg (with its archived metric/back-reacted fields as
  archived). Collect the linear operator on the
  perturbation; the effective metric g^μν_exc is read
  from the operator's PRINCIPAL SYMBOL (the
  second-derivative coefficient matrix), normalised so
  the asymptotic (r → ∞) metric is Minkowski — the
  standard analogue construction (Unruh/Gordon form).
  Any lower-order (mass/potential) terms are printed
  separately and do NOT enter the metric.
- **Read (i) — γ_exc (frozen operational definition).**
  Write the extracted static spherical metric as
  ds² = −A(r) dt² + B(r) dr² + r² dΩ². In the outer
  region r ∈ [15, 25] (frozen window: outside the lump,
  inside the record's working radius), fit
  A(r) ≈ 1 − 2M_exc/r and B(r) ≈ 1 + 2γ_exc M_exc/r by
  the frozen least-squares route over the window's grid;
  γ_exc is the fitted ratio coefficient. M_exc is
  printed (it is a consistency read, not judged against
  any imported mass — FL-102). Floors: fit-window shift
  (window [14, 24] and [16, 26] partners), radial-grid
  doubling, and background-regeneration spread imported
  from FL-294's own gate floors; floor_γ := the max,
  recorded whatever it is.
- **Read (ii) — the clock candidate (frozen
  definition).** ν_clock(r) := √(−g₀₀(r)) / √(−g₀₀(∞))
  = √A(r) under the §3 normalisation; the slowing depth
  is D(r) := 1 − ν_clock(r). The candidate's quoted
  stations are the FL-295 station radii on record
  (centre r = 0 class, ridge r = r_peak ≈ 3.668 class,
  far r = 25) taken from `fl295-build/array_stations.json`
  — the radii are consumed from the record, not
  re-chosen.
- **Controls (frozen):** (C-a) vanishing background
  (φ ≡ 0, gravity coupling at the same rung): the
  extraction must return Minkowski — A ≡ B ≡ 1 within
  floors, D(r) ≡ 0 within floors. (C-b) gravity-OFF lump
  background (the flat-space ω = 0.85 gated lump, G = 0):
  the excitation metric must come out NON-geometric in
  the frozen sense — γ_exc's fit must fail its own floor
  test OR return γ_exc consistent with the flat
  background's known triviality as printed by the
  construction (the build prints which; the judged
  clause is: no γ_exc may be PRICED from a G = 0
  background — a priced value there reads NOT ADOPTED
  (control, gravity-off), since it would show the
  readout manufacturing geometry from the extraction
  rather than the background).

## 4. Gates and bars (frozen)

### Gate A0 — background certification

The archived FL-294 rung background reproduces FL-294's
printed A(G*) and γ to the record's own gate tolerances
(its §4 branch certification values, consumed from
`fl294-build/GATE.md`). Failure: NOT EXTRACTED
(background), named discrepancy.

### Gate A1 — controls

C-a (Minkowski return) and C-b (no priced γ from G = 0)
as frozen in §3. Failure of either: NOT ADOPTED
(control, named) — no judged read is quoted.

### Bar A2 — the γ cross-check (judged only if A0–A1 pass)

**|γ_exc − 0.99999931| ≤ max(5 × floor_γ, 0.01).**
**Basis, frozen:** 0.99999931 is FL-294's certified value
(its own bar beaten ~187×; its uncertainty is not the
loose side of this comparison). γ_exc is a
linearised-theory quantity extracted by a fit over a
finite window — 1% is the agreement standard at which two
instruments may be said to measure the same geometry at
this instrument's honest resolution; a tighter band would
pretend the window-fit floors are smaller than the
doubling/window spreads will show, and a looser one would
let a genuinely different geometry pass as agreement.
Failure: **READOUT NOT ADOPTED (γ mismatch)** — FL-294
untouched (§2), the mismatch printed with its floors.

### Bar A3 — clock-candidate shape (judged independently of A2's outcome, after it)

The g₀₀-implied slowing depths at the consumed stations
must satisfy ALL of: **|D(centre) − 0.15| ≤ 0.05**;
**|D(ridge) − 0.17| ≤ 0.05**; **D(25) ≤ 0.01**; and
D(r) monotone-recovering between ridge and r = 25 at the
printed station set (no second extremum exceeding
0.02 in depth). **Basis, frozen:** the comparison values
are FL-295's RAW reads (centre ≈ 0.15, ridge ≈ 0.17,
→ 0 far), which carry no certified floors — the ±0.05
band is a SHAPE band: it asks whether the field-native
candidate has the same profile character (deep at centre,
deepest near the ridge, gone far out) within the raw
reads' own print precision, and it is explicitly NOT a
certification of either instrument (§2). Failure:
**NO CLOCK CANDIDATE (shape)** — the g₀₀ profile, printed
in full, does not have the recorded shape; the candidate
is declined, not repaired.

## 5. Verdict grammar (closed list)

Headline (exactly one; the §1 fence is part of every name):

- **METRIC READ AGREES — CLOCK CANDIDATE PRICED
  (KINEMATIC CROSS-CHECK ONLY)** (A0–A1 pass; A2 and A3
  pass): the licensed sentences are exactly: *"the
  excitation metric of the frozen model at the certified
  rung carries γ_exc as tabled, agreeing with FL-294's
  γ inside the frozen band by an independent instrument"*
  and *"a field-native clock-rate candidate ν_clock(r)
  exists with the tabled shape."* No emergent-gravity or
  emergent-time claim is licensed (§1).
- **METRIC READ AGREES — NO CLOCK CANDIDATE** (A2 pass,
  A3 fail): the γ cross-check stands; the g₀₀ candidate
  is declined on shape, profile printed.
- **READOUT NOT ADOPTED (γ mismatch)** / **NOT ADOPTED
  (control, named)** / **NO SINGLE METRIC (sectors
  printed)** / **NOT EXTRACTED (background / machinery)**
  — named; FL-294 and FL-295 stand exactly as filed.

## 6. QC self-check (the filter, applied on the face)

- **Outcomes teach different things?** Yes: AGREE +
  CANDIDATE gives the headline number a second instrument
  AND hands the time line a field-native definition to
  build a future stage-2 question on; AGREE without the
  candidate separates the two claims cleanly (geometry
  cross-checks, clock does not follow this route);
  MISMATCH retires the readout before it can contaminate
  anything, with the one-way fence protecting FL-294;
  NO SINGLE METRIC would itself be a finding about the
  model's excitation structure (birefringence), reported
  not smoothed.
- **Instrument separates the rivals?** The rivals are
  (the geometry is really in the excitations) vs (the
  orbital/shape reads and the metric read share an
  artefact) vs (the extraction manufactures geometry).
  The instruments are genuinely disjoint in construction
  (principal-symbol algebra on a linearisation vs
  dynamical orbit/shape evolution), the G = 0 control
  convicts a manufacturing extraction before any judged
  read, and the Minkowski control convicts a biased one.
  The γ band is set by the new instrument's floors, not
  by FL-294's precision — the comparison cannot pass by
  borrowing the old read's tightness.
- **Data exist?** The certified background and its gate
  record are on disk and named (`fl294-build/`); the
  FL-295 station record is on disk and named
  (`fl295-build/array_stations.json`). The linearisation
  algebra is the build; its failure modes are the named
  gates (A0/A1, NO SINGLE METRIC), not assumptions.
- **QC verdict: PASS.** Named risks on the face: the
  principal symbol of the model's gravity-coupled system
  may not reduce to a single metric (a named outcome);
  the archive may not reconstitute the exact-G*
  background (Gate A0 fails closed rather than
  substituting); the ±0.05 shape band judges against
  UNCERTIFIED raw reads — the design says so on its face
  and scopes A3's outcome to the candidate only.

## 7. Build and estimates

- Build: `fl316-build/fl316_metric.py` (modes: gate |
  controls | linearise | read | judge); the linearisation
  algebra and the γ_exc fit route print BEFORE any read
  (print-before-read discipline); checkpoint JSON per
  stage (atomic tmp+rename).
- **ESTIMATE — build: ~3 h** (basis: the heaviest desk
  load of the four FL-312 designs — the linearised
  operator and its principal symbol must be derived for
  the model's specific gravity coupling and printed;
  comparable to FL-314's build with derivation in place
  of level production).
- **ESTIMATE — run: ~1 h** (basis: extraction and fits
  over the archived background at two resolutions plus
  window partners — desk class once the algebra exists;
  wall-clock, not a bar).
- Judged ON COMPLETION by the build's judge mode under
  §§4–5 exactly; results record to be filed as
  `RESULTS-fl316-analogue-metric-readout-2026-11-11.md`
  (date of the run). Stages 4–7 follow through the
  standing pipeline under the FL-312 lane authorisation.

## 8. Fences

- Bars frozen at this registration (Nov 11, 2026) under
  the FL-312 Cross-Physics Lane authorisation. A
  build-stage correction of the FL-302 A1 class
  (construction facts only — e.g. the symbol extraction's
  implementation route — recorded BEFORE any read,
  identical bars) may be recorded in the build file;
  nothing else moves without a new registration.
- The §1 governing fence survives every outcome,
  including a clean AGREE + CANDIDATE: this item prices
  kinematics — the geometry excitations experience — and
  any claim about the gravity coupling GENERATING that
  geometry, or about emergent time, is a NEW stage-2
  question for Skyler.
- FAILs and NOT ADOPTEDs recorded verbatim, never
  erased. FL-303 is not used by this lane and is not
  used here.

*End of design. Frozen Nov 11, 2026.*
