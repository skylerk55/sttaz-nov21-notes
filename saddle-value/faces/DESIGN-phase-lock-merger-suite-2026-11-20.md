# DESIGN — Phase-lock / merger-as-lock test suite (FL-351…FL-363, with FL-337 / FL-336 / P-10 carried as already-queued)

Registered Nov 20, 2026. PHYSICS (STTAZ v2).
**Status: DESIGN + REGISTRATION ONLY. Nothing in this document launches,
builds, or re-judges anything.** Bars below are PROPOSED unless a line
says FROZEN (only FL-337's are frozen, in its own design). Per FL-128,
a proposed bar whose noise is not yet measured is marked **UNPRICED** —
an item with an UNPRICED bar may report measurements only, never a
science verdict, until its in-build licence prices the noise.

## 0. Commission

Skyler, Fri Nov 20, 2026, ~13:38–13:43 CST, voice call (main chat),
on the leg-E / lifetime phase-lock:

- "develop the tests of everything I just talked about and get and
  find out. If I missed a few that are common tests that should be
  developed, if I was a professional theorist, I develop them."
- "Put them in queue."
- "I want you to do a deep research into my chat… make sure you pull
  out every single idea plus tests that should be ran, that are
  follow-up tests and everything."

**Correction owed and stated plainly (assistant error in-call, NOT
Skyler's):** in the call the assistant said the asymmetry test "had
already been run and they still locked." That is **false**. FL-335's
lock was measured in an exactly mirror-symmetric configuration, and
the asymmetric-perturbation run (FL-337) has **not run** (see §2).
Skyler's ideas below are designed against the true record.

**Definition fence (two-box / no-re-judgement rule):** Skyler's
proposal that "merged" be *defined* as phase-locked is a definition
change. It is registered here as a **proposal for Skyler's adoption**
(§4, FL-355/FL-356 carry it as a measurement question). It does NOT
re-judge FL-335 (UNCLEAR, VB-R90), FL-336 (UNCLEAR, VB-R95), FL-341
(NO SURVIVOR, VB-R99), or any other verdict, and no verdict in this
suite may use the new definition until Skyler adopts it in words.

## 1. Every idea from the call, verbatim-attributed

**I-1 — Merger-as-lock (the lifetime-run question).** Skyler:
*"On that lifetime run we're seeing if it fully merges — what if
the phase lock, that oscillation we're seeing, what if that is
what merger looks like?"*
Claim: the end state the programme keeps calling "mid-merger" may
already BE the merged state, in the form of a stably phase-locked
oscillating system.

**I-2 — Cloudiness = internal locked oscillation.** Same turn:
*"when we look at inside molecule particles today it's cloudy, it
looks fuzzy, we're not sure what's going on. What if it is just a
bunch of oscillating things going on and that is merger?"*
Claim (in-model form): a locked oscillating composite, seen
time-averaged / unresolved, presents as a fuzzy cloud rather than
as separate sharp parts. (Real-world form: see QC ruling, §5.)

**I-3 — Is the lock real, or a mirror artefact?** Skyler: *"And is
the phase lock real or is it just a mirror image of each other?"*

**I-4 — Asymmetry: does it RETURN to lock?** Skyler: *"have we
introduced asymmetry to the equation to see if it gets back to
that phase lock, or [is it] the fact that we're starting at two
exact same position with the exact same knots and they end up
locking because they're just doing the exact same thing?"*

**I-5 — The definition of "merged" may be wrong (in his universe).**
Skyler: *"Is that actually merged? Are we — is our definition of
what merged is wrong? … Based on my universe."*

**I-6 — Merger = becoming the same tune.** Skyler: *"once they're
frequencies or their sound waves or whatever it is, their noise,
their tune, once it becomes the same tune and interlocks and that
phase lock is done, maybe that is what merger is. Once they become
the same tune."*

**I-7 — A fully merged locked pair is an oscillon.** Skyler: *"And
isn't this an oscillon then? An oscillon — a fully merged?"*
Precedent in his own record: FL-341 (Nov 13, 2026) already carried
his hypothesis *"It looks merged on the outside but inside it's
still oscillating"* as the OSCILLATING-SINGLE class K3. FL-341's
instrument bake-off ended NO SURVIVOR (VB-R99) — the class exists
in the record; no certified instrument yet reads it.

**I-8 — Does his space need a dampener?** Skyler (same call,
~13:41 CST): *"Oh, and does my space need a dampener?"* — damping
so oscillations settle into lock instead of ringing forever.
Treated as a MODEL-CHANGE proposal in §6 (FL-363): the frozen v2
core is unchanged; any dampener is a named variant only.

## 2. What already exists — duplicates, NOT re-registered

**FL-337 — ALREADY QUEUED (covers I-3 and the phase-only core of
I-4).** Leg-E asymmetric-perturbation run, design FROZEN Nov 12,
2026 (`DESIGN-fl337-leg-e-asymmetric-perturbation-2026-11-12.md`):
inject δ = 0.50 rad phase offset into the second lump only; grammar
— Δφ returns to ~0 ⇒ dynamical lock; stays at offset ⇒ FL-335's
zero was symmetry; drifts/winds ⇒ no lock. Bars FROZEN and PRICED:
Δφ recovery error ≤ 0.0218 rad (FL-335 licence; re-measured
0.02175 in FL-337's licence); LOCK_TOL 0.11 (= 5× noise),
OFFSET_MIN 0.25, WIND_BAR 0.5, SCATTER_BAR 0.35.
**Status:** package built and verified (smoke gates passed);
attempts 1–3 died (attempt 3 SIGKILL, Nov 13, no checkpoint loss —
221 MB smoke checkpoint kept); attempt 4 awaits its real gate,
host MemAvailable ≈ 3,022 MB. **It has NOT run. No result about
dynamical locking exists yet.**

**FL-336 — ALREADY RUN + JUDGED (the leg-E longer-T follow-up).**
Same leg-E configuration to T=180, window [150,180]: **UNCLEAR
(VB-R95)** — no persistent position in the final window; charge
centres still converging (sep_CoC 7.76 → min 2.985 at t=164 →
rebound 4.63 by t=176, per FL-341 Stage A pricing); energy still
draining at T=180. Covers "let the merger finish, then read" for
leg E. Not re-registered.

**P-10 — ALREADY RUNNING (a different lifetime question).** Q = 0
anti-phase pair lifetime, Colab, target T = 2000, §5 bar τ ≥ 4200 t
(`DESIGN-p10-q0-lifetime.md`). Last verified check (Nov 20, 2026,
~05:45 CST): resumed from checkpoint step 25,000, PROGRESS to step
25,050 (t = 1878.75). P-10 is **not** leg E and **not** a
phase-lock test — its design carries no phase-relation read. The
phase-lock question on P-10's own output is therefore a genuine
gap, carried as a measurement arm of FL-355 (§4), judged only
after P-10 completes and only from its harvested files (FL-146).

**FL-335 — JUDGED (the evidence base).** UNCLEAR (VB-R90) on
connectivity: median saddle ratio 0.9442, inside the frozen
unresolved band (0.80, 0.95); saddle filled 0.075 (t=120) →
0.94–0.99 (t=130–150). Arm 2 measurements: Δφ = 0.0 to machine
precision (|Δφ| ≤ 1e-16, all 9 blocks, [70,150]); each lump
independently confirmed carrying the same tone (SEG-W 0.87965 →
SEG-F 0.83449, drifting down together); **fence on its face: the
configuration is exactly mirror-symmetric (Q_L = Q_R every print),
so symmetry alone forces Δφ = 0 — dynamical vs symmetry was NOT
separated by FL-335.**

**FL-341 — JUDGED, instrument gap named.** Core-read bake-off:
NO SURVIVOR (VB-R99); its revival needs a design amendment with a
combined classifier frozen up front (Skyler's stage-2 call, still
open). FL-356 below is designed to NOT depend on FL-341's failed
classifier (measurement first, §4).

## 3. Professional-theorist standard tests Skyler asked to add

A theorist handed a claimed phase lock would, before believing it:
measure the locking range in detuning (Arnold tongue); reduce the
phase dynamics to an equation and fit it (Adler/Kuramoto); kick it
and find the break threshold; scan the coupling's control
parameter (separation); order the events in time (lock vs saddle
vs tone convergence); test identity against the single-object
spectrum; extend to N > 2; add noise; ramp the detuning both ways
(hysteresis); and price the locked state's lifetime/radiation
against the unlocked one. Each is a numbered item in §4.

## 4. The new tests (FL-351…FL-363)

Common instrument base, unless a line says otherwise: the leg-E
lineage machinery (FL-323/335 windowed per-window spectra + Δφ
read, licence noise Δφ ≤ 0.0218 rad PRICED; FL-337's `fl337_dphi.py`
primary read; tracker-independent prints first). Every new
*quantity* named below carries its own noise status. Venue
estimates use leg-E precedents: a T=150 leg-E-class Kaggle run
measured 31,594 s ≈ 8.8 h (FL-336's T=180 run: 31,889 s); desk
reads of harvested output: minutes-to-hours (FL-335/341 precedents).

---

**FL-351 — Detuning scan / Arnold tongue (I-6).**
(a) Asks: starting the pair at DIFFERENT tones (ω_L = 0.80 fixed,
ω_R stepped over a registered Δω ladder), over what Δω range does
the system still pull to one tune, and where does it fail to lock
(beats / winding)? The locking range IS the "same tune" claim
made measurable.
(b) Instrument: leg-E pair construction with per-lump ω (the
construction already builds each ball from its own profile);
FL-337 Δφ read + per-window tones.
(c) Bars PROPOSED: LOCKED at a rung iff final-window |Δφ| ≤ 0.11
(FL-337 LOCK_TOL, PRICED) AND tone difference ≤ FL-335 PITCH_TOL
0.1 (PRICED lineage); tongue boundary = first rung failing either,
confirmed by the next rung out. The tongue WIDTH as a number is a
measurement; no width bar is frozen (no width noise exists —
width precision UNPRICED until the ladder's replicate scatter is
measured in-build).
(d) Extends FL-337 (δ-phase offset at Δω = 0) into the frequency
sector FL-337 does not touch. Not a duplicate.
ESTIMATE build 3–5 h (basis: FL-337 package fork + ladder
staging), run ~9 h per rung Kaggle-class — ladder must be staged
across slots/resumes; total campaign days-class. Venue: Kaggle.

**FL-352 — Adler/Kuramoto phase-dynamics fit (professional
instrument item).**
(a) Asks: does the measured Δφ(t) obey dΔφ/dt = Δω − K·sin(Δφ),
with one coupling K per configuration — i.e. is the lock the
standard entrainment mechanism, and what is K(d, ω)?
(b) Instrument: desk fit over Δφ(t) series from FL-337 (first),
then FL-351/353/362 outputs as they land. No new runs of its own.
(c) Bars: Δφ series noise PRICED (0.0218 rad). **K is UNPRICED** —
no K-noise measurement exists; this item reports K with fit
residuals as MEASUREMENTS ONLY until a replicate/perturbation
licence prices K's scatter (FL-128). A sin-form failure (residuals
≫ Δφ noise, structured) is reportable as a measurement, not a
verdict, until then.
(d) New instrument layer over FL-337+; duplicates nothing.
ESTIMATE build 2–4 h desk (basis: FL-341 Stage A desk pricing),
run < 1 h per dataset local.

**FL-353 — Kick robustness + break threshold (I-4, professional).**
(a) Asks: once locked (or in FL-337's perturbed start), hit ONE
lump mid-run — a phase kick, an amplitude kick, a velocity kick,
each on a strength ladder — does the lock restore, how fast, and
at what kick strength does it break for good?
(b) Instrument: FL-337 variant driver (kick = registered
mid-run modification of one ball's contribution, asserted
transform, gate: kick-off control reproduces the unkicked run).
(c) Bars PROPOSED: RESTORES iff |Δφ| returns ≤ 0.11 (PRICED
LOCK_TOL) within the post-kick window and stays; BREAK = first
ladder rung that does not restore, confirmed by the next rung.
Return-time and break-threshold numbers are measurements;
threshold scatter UNPRICED until replicates price it.
(d) Extends FL-337 (t = 0, phase-only, single δ) to mid-run and
to amplitude/velocity sectors. Not a duplicate.
ESTIMATE build 4–6 h (basis: FL-337 fork + mid-run transform),
run ~9 h per kick arm Kaggle-class. Venue: Kaggle.

**FL-354 — Asymmetry battery beyond phase (I-4 generalised).**
(a) Asks: with the mirror broken in the OTHER sectors — unequal
amplitudes, unequal charges, offset starting positions, unequal
tone (cross-ref FL-351) — does the system still fall to one tune
/ one lock, or was phase the only forgiving sector?
(b) Instrument: FL-337 driver pattern, one asserted transform
per arm, each arm's t = 0 gate reproducing its own asymmetric
statics before any evolution counts.
(c) Bars PROPOSED: per arm, LOCKED iff final-window |Δφ| ≤ 0.11
(PRICED) and tone difference ≤ 0.1 (PRICED lineage); arms judged
separately, never averaged into one word. Initial-asymmetry
magnitudes are scanned, never fitted.
(d) FL-337 covers phase asymmetry ONLY and stays the frozen
single-δ item; this battery is the rest of I-4. Not a duplicate.
ESTIMATE build 4–8 h, run ~9 h per arm Kaggle-class. Venue:
Kaggle.

**FL-355 — Event ordering: lock vs saddle vs tone (I-1, I-5;
desk).**
(a) Asks, on EXISTING harvests only: in time order, which happens
first — Δφ lock (already exact at window start in FL-335), tone
convergence, saddle filling (0.075 → 0.94–0.99 across [120,150]),
centre-crest appearance, charge-centre convergence (FL-336/341
series)? If lock precedes connectivity, "merged" in the
connectivity sense is the LAST thing to arrive, not the first —
the factual core of Skyler's definition question. Includes a
Δφ / tone measurement arm on P-10's harvest when P-10 completes
(first phase read on that species; measurements only).
(b) Instrument: FL-335/336 harvested outputs (FL-146-verified
files), FL-341 Stage A pricing series, existing analysers.
(c) Bars: all inputs PRICED lineage quantities (Δφ noise 0.0218;
saddle constants 0.80/0.95 lineage). Event TIMES are read off
registered thresholds, not fitted. This item produces an ordering
MEASUREMENT; adopting "lock = merged" from it is Skyler's
definition decision (§0 fence), not this item's verdict.
(d) New desk question over judged data; FL-335 reported the
quantities but no ordering test was registered. Not a duplicate,
and it re-judges nothing.
ESTIMATE build 1–2 h desk, run < 1 h local (basis: FL-335/341
desk precedents).

**FL-356 — Oscillon identity: locked pair vs single (I-7, I-2).**
(a) Asks: is the locked pair INDISTINGUISHABLE from a single
oscillon/lump on the observables the programme trusts — one tone
or two (per-window spectra), radial profile, E/Q, interior
oscillation amplitude (FL-341 K3 descriptive series)? If every
read says "one object," the oscillon reading of I-7 stands as a
measurement; any read that still says "two" names the surviving
difference.
(b) Instrument: measurement-first design — spectral distance,
profile distance, E/Q — computed identically on (i) FL-335/336
pair harvests, (ii) a judged single-lump record at matched tone,
(iii) FL-341's K3 oscillating-single synthetics. Deliberately
NOT FL-341's failed classifier; no classification verdict is
taken by this item.
(c) Bars: **UNPRICED** — no noise measurement exists for the
distance quantities; measurements only until an in-build licence
(synthetic replicates, FL-341 Stage B pattern) prices them.
(d) Extends FL-341 (instrument hunt, NO SURVIVOR) with a
different, narrower question; does not revive FL-341's classifier
and does not spend Skyler's FL-341 revival decision.
ESTIMATE build 3–5 h desk, run ~1–2 h local (basis: FL-341
Stage B desk scale).

**FL-357 — Cloudiness: the time-averaged face of a locked pair
(I-2, in-model form).**
(a) Asks: time-average the locked pair's field over registered
windows — does the average lose the two-lump structure (one
smooth fuzzy cloud, no persistent two-peak signature) while
snapshots keep it? A "fuzziness" quantity (peak-count and
contrast of the averaged profile vs snapshot) is defined on the
design's face before any data is read.
(b) Instrument: desk, on FL-335/336 complex-slice harvests and
FL-356's matched single.
(c) Bars: **UNPRICED** — fuzziness is a new quantity; its noise
must be measured on synthetic locked/unlocked controls in-build
before any verdict word. Measurements only until then.
(d) New observable, no duplicate. The REAL-WORLD form of I-2
("this is why particles look fuzzy") died at QC — §5.
ESTIMATE build 2–3 h desk, run < 1 h local.

**FL-358 — Three-lump common tune (professional, I-6 extended).**
(a) Asks: three lumps (triangle, groove-class separations) —
do all three pull to ONE shared tone / mutual lock, lock in
pairs only, or fail? The N > 2 step a theorist takes before
calling entrainment a property of the system rather than a pair
accident.
(b) Instrument: triple construction (FL-241 statics lineage,
dynamics from the leg-E driver family); per-window tones + all
three pairwise Δφ reads.
(c) Bars PROPOSED: COMMON TUNE iff every pairwise final-window
|Δφ| ≤ 0.11 (PRICED) and all tone differences ≤ 0.1 (PRICED
lineage); PAIRWISE-ONLY and NO LOCK are distinct named landings.
(d) FL-241 was statics-only additivity; no dynamics phase read
exists for triples. Not a duplicate.
ESTIMATE build 5–8 h (basis: FL-241 package + leg-E dynamics),
run Kaggle-class ~9–12 h. Venue: Kaggle.

**FL-359 — Settling without a dampener: energy-exchange decay
in the undamped model (I-8's control question; professional).**
(a) Asks: in the model AS FROZEN (no dampener), does the
internal energy-exchange oscillation between the lumps decay
after lock — and if so, into what (radiation out of the pair
region, saddle/centre structure, numerical drain priced against
the family's drift scale)? This is the control FL-363's variant
is meaningless without: a dampener is only *needed* if the
undamped system demonstrably does not settle.
(b) Instrument: desk + targeted re-read of FL-335/336 prints
(E, E_m, per-share series — FL-341 Stage A pattern), plus the
P-10 design §1 lesson carried as a fence: whole-box E decline in
a reflecting box prices numerics, not the pair — masked/pair
quantities only, drift scale stated beside every decay number.
(c) Bars: exchange-amplitude decay is a NEW quantity —
**UNPRICED** until a licence on synthetic exchange series prices
it; measurements only until then. The numerical-drift scale
(~1% family tolerance, P-10 §1) is a PRICED fence, stated, not a
bar.
(d) New; FL-341 priced drain descriptively but registered no
exchange-decay test. Not a duplicate.
ESTIMATE build 2–4 h desk, run < 1 h local on existing harvests.

**FL-360 — Noise robustness of the lock (professional).**
(a) Asks: inject registered noise (field noise at priced
amplitudes, several seeds) into the locked/perturbed
configuration — does the lock survive, degrade gracefully, or
shatter? Survival boundary in noise amplitude is the read.
(b) Instrument: FL-337 driver + noise injection transform,
seeded and recorded; δ = 0 + noise-only controls.
(c) Bars PROPOSED: SURVIVES at an amplitude iff final-window
|Δφ| ≤ 0.11 (PRICED) in a registered majority of seeds (seed
count frozen at build, before any run). Boundary amplitude is a
measurement; its seed-scatter is priced by the design's own
replicates in-build or the item stays measurements-only.
(d) New sector (no noise-injection run exists in the leg-E
record). Not a duplicate.
ESTIMATE build 4–6 h, run ~9 h per amplitude Kaggle-class.
Venue: Kaggle.

**FL-361 — Hysteresis: capture vs release (professional).**
(a) Asks: ramp Δω up through the tongue boundary (FL-351) and
back down — is the capture detuning the same as the release
detuning, or does the lock hold past where it could form
(hysteresis, the signature of a genuinely nonlinear lock)?
(b) Instrument: FL-351's ladder run as a two-direction sweep;
Δφ + tone reads per step.
(c) Bars PROPOSED: per-step LOCKED by FL-351's bars (PRICED
components); capture/release boundary DIFFERENCE is a
measurement — UNPRICED until FL-351's ladder scatter exists to
price it. Gated on FL-351 landing first (dependency named, not
a blocker on the rest of the suite).
(d) New; depends on FL-351. Not a duplicate.
ESTIMATE build 1–2 h (reuses FL-351 package), run ~9 h per ramp
direction Kaggle-class. Venue: Kaggle.

**FL-362 — Separation scan: where does the lock live? (I-6,
professional).**
(a) Asks: at d = 6, 7, 9, 11, 14 (registered ladder spanning the
groove d* ≈ 7.25 and outside it), with FL-337's δ = 0.50
injected — does Δφ restore at every d, only near the groove,
or nowhere? Lock strength (return rate, via FL-352's K where
priced) vs d is the shape of the coupling.
(b) Instrument: FL-337 package with d as the ladder variable;
all other argv frozen.
(c) Bars PROPOSED: per-rung RESTORES / STAYS / WINDS on
FL-337's FROZEN grammar verbatim (LOCK_TOL 0.11, OFFSET_MIN
0.25, WIND_BAR 0.5 — PRICED). K(d) itself stays a measurement
under FL-352's UNPRICED status.
(d) FL-337 is d = 7 only, by design. This is its registered
ladder extension, not a re-run.
ESTIMATE build 2–3 h (FL-337 fork), run ~9 h per rung
Kaggle-class. Venue: Kaggle.

**FL-363 — The dampener variant (I-8). MODEL-CHANGE, fenced —
see §6.**

## 5. QC rulings (deaths recorded, not silent)

- **I-2, real-world form — QC-DEAD.** "Particles/molecules look
  fuzzy because they are locked oscillators inside" as a claim
  about real matter: the frozen model has no coupling to ordinary
  matter (Route B unbuilt), no instrument reads real particles,
  and no outcome of an in-model run could teach anything about
  real molecular appearance. The in-model form survives as
  FL-357. If Skyler ever reopens Route B, this question may be
  re-registered then — not before.
- **Re-judging FL-335/FL-336 under a "lock = merged" definition —
  QC-DEAD as a judging move.** Verdicts are read under the bars
  frozen before their runs. The definition proposal survives as
  Skyler's adoption decision (§0) and as the measurement items
  FL-355/FL-356; it rewrites no filed verdict.
- **A dampener inside the frozen v2 core — QC-DEAD.** The freeze
  is the freeze. The dampener survives only as the FL-363 variant
  (§6), in a forked construction, never touching validated driver
  modules of the frozen model.

## 6. FL-363 — the dampener, as a variant skeleton (I-8)

**What Skyler asked:** "does my space need a dampener?" — i.e. is
there (or should there be) something in his space that bleeds
oscillation energy away so systems settle into lock instead of
ringing forever?

**Fences (hard):**
1. The frozen STTAZ v2 model is NOT modified. FL-363 is a
   variant construction in its own fork, labelled VARIANT in
   every output, and no FL-363 number may ever be quoted as a
   frozen-model result.
2. **The dampening term is a named placeholder: 𝒟[φ].** This
   design does NOT invent Skyler's term. A separate archive dig
   (Task 2, running in parallel) is searching his ChatGPT / Grok /
   Gemini / notebook / ledger record for his own earlier damping
   wording — candidate forms already visible in the record's
   margins include a Hubble-friction-style term (his Paper 1
   lineage was described as a Klein–Gordon simulation with Hubble
   friction) and his Nov 1, 2026 background-resistance idea (the
   field's resistance varying with the region's potential energy).
   **Neither is adopted here.** FL-363 cannot freeze until Skyler
   names or approves the form of 𝒟[φ] — that is his stage-2 call,
   and it is the item's named gate.
3. The necessity control comes first in logic: FL-359 asks
   whether the UNDAMPED system already settles (radiative /
   structural channels). FL-363's question only has teeth if
   FL-359's answer is "not enough" — or FL-363 must state, on its
   face, which observed ringing it exists to explain.

**Skeleton test (to be completed when 𝒟[φ] is named):**
(a) Asks: with 𝒟[φ] at a registered ladder of strengths
(including 0 = the frozen model, reproduced exactly as the
gate), does the leg-E-class pair (i) reach lock faster, (ii)
settle its exchange oscillation (FL-359's quantity) faster,
(iii) keep its judged statics (E, Q, tone, binding curve) inside
priced lineage tolerances — or does the dampener buy settling at
the price of breaking what the frozen model already gets right?
(b) Instrument: forked variant driver; Gate 0 = 𝒟-strength 0
reproduces the frozen configuration's freeze energies to the
digit (FL-337 gate pattern).
(c) Bars: **ALL UNPRICED at skeleton stage.** No bar may freeze
until 𝒟[φ] is named AND the variant's own licence prices the
noise of every read it uses (Δφ noise may carry from FL-335's
licence only if the variant licence re-measures it — a model
change voids inherited noise pricing until re-measured, FL-128).
(d) Relation: extends nothing; stands beside FL-359 (its
control) and FL-337 (its lock grammar, as precedent only).
ESTIMATE (labelled, rough): build 6–10 h once the term is named
(basis: variant-driver forks of record, FL-337 pattern), run
~9 h per strength rung Kaggle-class. Venue: Kaggle.
**Status: DESIGN SKELETON — NEEDS SKYLER'S DECISION on the form
of 𝒟[φ] before any freeze, build, or run.**

## 7. Suite order (proposed, pipeline governs)

1. FL-355 (desk, existing files — first; it frames the definition
   question with facts) and FL-359 (desk control for the dampener
   question) — both local, no slot, no memory gate of FL-337's
   class.
2. FL-337 (already queued; its verdict gates the dynamical-lock
   reading of FL-352/353/362/354 — those items' designs stand
   regardless, but their first data source is FL-337's output).
3. FL-352 (desk, on FL-337's output), FL-356, FL-357 (desk).
4. FL-351 (tongue) → FL-361 (hysteresis, gated on FL-351).
5. FL-362, FL-353, FL-354, FL-358, FL-360 (Kaggle-class arms, in
   pipeline importance order at build time).
6. FL-363 — only after Skyler names 𝒟[φ] and FL-359 reports.

*End of design. Registration lines for FL-351…FL-363 were added
to the Master Flush List §5 (Physics) on Nov 20, 2026, directly
after FL-350, each marked Skyler-designed Nov 20, 2026 with its
ESTIMATE. FL-337 / FL-336 / P-10 were NOT re-registered.*

---

## ADDENDUM (Nov 20, 2026, finalization pass) — FL-363's term NAMED by Skyler

Skyler, live call Nov 20, 2026 (~14:30–14:33 CST), in his own words:
**"the dampening is basically the resistance of the stretch of the
space fabric."** Confirmed YES to the bend-weighted form: the damping
strength scales with the stretch/bending of the field and is zero
where the field is unstretched/flat. The implementation candidate is
the 𝒟_ST η·∇²φ̇-shaped form; the archive uniform friction ladder
(−Γφ̇, Γ ∈ {0, 0.03, 0.06, 0.12}) stands as the named COMPARISON arm,
not the term. Constraints any implementation must reproduce: FL-365's
slope evidence (VB-R126), FL-364's unnamed drain (VB-R127 — the term
may not claim that drain), and FL-366's measured asymmetry
(R = 4.53 at d=8 rising to 3045 at d=20; VB-R128). The mirrored
time-side extension Skyler stated in the same exchange is registered
separately as FL-374 — it is NOT part of FL-363's named (space-side)
term. FL-363 remains a VARIANT-only item (never inside the frozen
core), unchanged.
