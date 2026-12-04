# DESIGN — Mutual-damping extensions: the squared relationship + singularity prevention (FL-370…FL-373)

Registered Nov 20, 2026. PHYSICS (STTAZ v2). Extension of
`DESIGN-space-time-mutual-damping-2026-11-20.md` (FL-364…FL-369),
which this document cross-links and does not alter.
**Status: DESIGN + REGISTRATION ONLY for FL-370…FL-373.** Per
FL-128, every bar whose noise is not yet measured is marked
**UNPRICED** — an UNPRICED item reports measurements only, never a
science verdict, until its in-build licence prices the noise.

## 0. Commission — Skyler's words, verbatim-attributed

Skyler, Fri Nov 20, 2026, ~13:56–13:58 CST, voice call (main chat),
extending the space↔time mutual-damping hypothesis (FL-364…FL-369)
and ordering the launch of the study:

- *"If they're trading energy like that to keep the knot like that
  wouldn't you expect a squared relationship?"*
- *"Wouldn't that also be what prevents prevents singularities in
  my model?"*
- *"Well, launch a big study figure all that out."*

**Hypothesis H1 (squared relationship), stated plainly:** if two
lumps (or the space and time sectors of one lump) trade energy to
hold their locked/shared-tune state, the cost of holding it — or
the rate at which the traded energy settles — should scale as the
SQUARE of the thing being traded against, not linearly.

**Hypothesis H2 (singularity prevention), stated plainly, IN-MODEL
ONLY:** if that pushback cost rises superlinearly as things are
driven tighter, collapse inside Skyler's model should halt at a
finite size / finite separation — the system pays ever more to
squeeze and stops, re-expands, or radiates the excess — instead of
shrinking to a point or blowing up. **Hard fence: H2 is a claim
about behaviour inside the frozen model. No item here may state or
imply anything about real-world singularities or general
relativity.**

## 1. H1 — squared in WHAT? (run-all-paths: every defensible reading gets an arm)

Skyler's sentence does not name the variable, and picking one
silently would be Jarvis choosing his theory for him. The readings
a professional theorist would defend, each with its confirm/kill:

| Reading | Squared in… | Where it lands |
|---|---|---|
| H1-a | separation d — the coupling that holds the pair falls/rises as a power of d; is the power 2? | FL-370 Arm A (desk, priced inputs) |
| H1-b | the excess energy itself — settling obeys a quadratic damping law, dE/dt ∝ −(E−E∞)², vs the linear (exponential) law | FL-370 Arm B (desk, FL-336 series) |
| H1-c | oscillation amplitude — the masked exchange energy E_m swings scale as amplitude² (the ordinary oscillator expectation; the control reading the others must beat) | FL-370 Arm C (desk, FL-336 prints) |
| H1-d | detuning Δω and coupling strength K — settling rate of a detuned pair scales as Δω² or K² | FL-371 (run; gated) |
| H1-e | amplitude as a standalone ladder | **QC-DEAD** — §4 |

**Fitting discipline (all H1 arms):** the exponent is FITTED, never
assumed; fitted exponent is compared against 1, 2, and the fitted
value's own scatter. Exponent consistent with 2 (and not with 1)
supports that reading; exponent consistent with 1, or clearly ≠ 2
beyond scatter, KILLS that reading. Where the input noise is priced
(FL-306/FL-319 tables), the exponent carries priced errors; where
it is not, the exponent is a measurement only (FL-128).

## 2. The new tests

---

**FL-370 — The exponent audit: is anything in the judged record
squared? (H1-a/b/c; desk)**
(a) Asks, on judged data only: (Arm A) fit the power p in
|δω|(d) ∝ d^(−p) on FL-319's certified D1 table (both main arms +
scaling arm, d ∈ [8, 20] / [12.3, 30.7]) — the neighbour-coupling
ladder that any "energy traded to hold the knot" must pass
through; (Arm B) fit FL-336's E(t) drain against the linear law
(E−E∞ ∝ e^(−t/τ)) and the quadratic law (1/(E−E∞) linear in t),
E∞ fitted per law, same prints, and compare residuals — a
quadratic damping law is the literal "squared relationship" in
the settling channel; (Arm C) on FL-336's prints, regress the
masked exchange-energy swing |ΔE_m| between adjacent prints
against the print amplitude max|φ| — exponent vs the oscillator
control value 2.
(b) Instrument: desk; FL-319 `fl319_numbers.json` (PRICED floors),
FL-336 harvest `fl336-build/harvest-v2/fl336_output.txt`
(FL-146-verified, md5 on record in RESULTS-fl336).
(c) Bars: Arm A inputs PRICED (FL-306 floors; σ_β lineage) — the
fitted p is a priced measurement; "p = 2" is SUPPORTED only if 2
lies inside the fit's priced interval and 1 lies outside (and
mirror-image for a kill of the squared reading). Arms B/C:
**UNPRICED** (no law-comparison or swing-exponent noise exists) —
measurements only.
(d) New question over judged data; FL-364 closes the budget,
FL-370 fits its shapes — not a duplicate.
QC: PASS. ESTIMATE build 2–3 h desk, run < 1 h local.

**FL-371 — Settling rate vs detuning and coupling: the exponent
in the dynamical channel (H1-d; run, gated)**
(a) Asks: on FL-351-pattern detuned pairs (Δω ladder) and
FL-362-pattern separation ladder, measure the post-perturbation
settling rate Γ_settle of the exchange oscillation (FL-359's
quantity, when priced) and fit Γ_settle ∝ Δω^p and Γ_settle ∝
K^q (K from FL-352). p ≈ 2 or q ≈ 2 supports the squared reading
in the dynamical channel; p, q ≈ 1 or flat kills it there.
(b) Instrument: leg-E-lineage evolution driver, FL-337 grammar
for lock reads (LOCK_TOL 0.11 PRICED); settling quantity from
FL-359/FL-367 series.
(c) Bars: **exponents UNPRICED** until FL-359's licence prices the
settling quantity's scatter — measurements only until then.
Grammar for lock/restore per rung is FL-337's FROZEN grammar,
inherited as precedent.
(d) Gated on FL-337 + FL-351 outputs existing (its input
configurations) and on the W-14 host-memory gate / a Kaggle slot.
Holds no slot meanwhile. Not a duplicate: FL-368 correlates
settling with coupling *strength at groove separations*; FL-371
fits the *exponent* over detuning and coupling ladders.
QC: PASS as a gated run item. ESTIMATE build 3–5 h (forks
FL-351/362 packages), run ~9 h per rung Kaggle-class.

**FL-372 — Does compression halt? The pair form of singularity
prevention (H2, pair arm; desk)**
(a) Asks, on FL-335/336's own prints: as the leg-E pair is driven
together — charge-centre separation sep_CoC falling from 6.5718 —
(i) what is the smallest separation actually reached, and does
the system rebound / stall there instead of reaching zero?
(FL-341 Stage A pricing already records sep_CoC min ≈ 2.985 at
t ≈ 164 with rebound to 4.63 by t = 176 in its window — this item
recomputes it from the prints, FL-146-style, and extends it over
the full T = 180 series.) (ii) What does compression cost: fit
the masked energy per component and the total E against sep_CoC
— does the cost of the tightest approach rise superlinearly
(fitted exponent > 1, candidate 2) as sep falls? (iii) Does the
centre amplitude blow up at closest approach, or stay bounded
(max|φ| series: 2.0248 at t = 0, ≈ 0.96–1.36 for all t ≥ 20 —
recomputed, not quoted from memory)?
(b) Instrument: desk; FL-336 harvest prints (C2CEN / C2ESHARE /
C2PSHARE / diag lines) + FL-335 verdict record for the [120,150]
window.
(c) Bars: separations and amplitudes are tracker-independent
prints (PRICED lineage as prints); the cost-vs-separation
**exponent is UNPRICED** — measurement only. Named landings,
registered now: HALTS AT FINITE SEPARATION (min sep bounded away
from grid scale 0.3 with rebound/stall and bounded amplitude) /
SHRINKS TO GRID (sep reaches grid scale with amplitude growing) /
UNRESOLVED (prints cannot separate the two — fail-closed).
(d) In-model only (§0 fence). New question: FL-335/336 judged
connectivity/phase, never the compression-cost shape.
QC: PASS. ESTIMATE build 2–3 h desk, run < 1 h local.

**FL-373 — Single-lump compression: does one lump refuse to
collapse? (H2, single arm; run, gated)**
(a) Asks: drive ONE lump tighter on a registered ladder (initial
amplitude / ω pushed beyond the judged stability band in frozen
steps) — does the energy cost of compression rise superlinearly
with the squeeze, and does the lump re-expand, radiate the
excess, or hold at a finite size — or does it shrink toward the
grid scale / disperse? The single-object form of H2, and the
control FL-372's pair reading needs (pair effects removed).
(b) Instrument: single-lump construction + production evolution
route (FL-271/FL-203 lineage machinery); end-state reads =
R_rms / peak amplitude / E, Q retention on the family's frozen
definitions.
(c) Bars: **ALL UNPRICED** — compression cost and end-state reads
on this ladder are new quantities; in-build licence (unperturbed
control rung reproducing the judged single lump to the digit) is
the gate, measurements only until scatter is priced. Named
landings: HOLDS AT FINITE SIZE / RE-EXPANDS / RADIATES AND
SETTLES / DISPERSES (the FL-271 family's known landing — if every
rung disperses, H2's single form is dead in this freeze and that
is the result) / SHRINKS TO GRID.
(d) FL-271 scanned heavier six-blob ICs (dispersal question,
multi-blob); FL-203 asked hollow-centre persistence. Neither
drove a single lump up a compression ladder. Not a duplicate.
QC: PASS as a gated run item. W-14 memory gate / Kaggle slot
applies; holds no slot meanwhile. ESTIMATE build 4–6 h, run
~9 h per rung Kaggle-class.

## 3. Relation to the parent suite

- FL-370 is the desk companion of FL-364/365/366 and may run in
  the same desk pass family; it is NOT part of the launched trio
  (FL-364/365/366 go first, in suite order).
- FL-371 feeds on FL-351/362/367 outputs; FL-372 is FL-367's desk
  precursor for the compression question; FL-373 is the control
  FL-372 cannot supply for itself.
- Nothing here touches FL-369's fence: 𝒟_ST remains a PROPOSAL
  awaiting Skyler's stage-2 naming of 𝒟[φ]. A squared-law landing
  (or kill) is evidence Skyler can weigh in that ruling; it does
  not adopt anything.

## 4. QC rulings (deaths recorded, not silent)

- **H1-e, amplitude as a standalone ladder — QC-DEAD.** No judged
  amplitude ladder exists anywhere in the record (amplitudes were
  never a scanned variable), so a standalone item would have no
  priced input and no rival separation. The amplitude reading
  survives as FL-370 Arm C (measurement on FL-336 prints) and as
  FL-373's driven ladder, where the ladder is the run itself.
- **H2, real-world form — QC-DEAD.** "This prevents singularities"
  as a statement about nature / general relativity: the freeze is
  a flat-space scalar model with G = 0 in the sector these reads
  live in; no item in this programme can carry that claim. The
  in-model form survives as FL-372/FL-373.
- **H2, "the groove well is the barrier" form — QC-DEAD.** The
  groove/binding well B(d) is a two-lump statics curve already
  judged screened and short-ranged (FL-238; FL-348/349 NO
  FEATURE); it is not a compression barrier and no arm may read
  it as one. The barrier question is dynamical (FL-372/373).

## 5. What remains Skyler's

Nothing new: the only standing decision is still FL-369's —
whether 𝒟_ST (or another named form) is FL-363's 𝒟[φ]. FL-370…
FL-373 need no ruling to proceed in pipeline order; FL-371 and
FL-373 wait on lane/gate conditions, not on Skyler.

*End of extension design. Registration lines for FL-370…FL-373
were added to the Master Flush List §5 (Physics) on Nov 20, 2026,
directly after FL-369, each marked Skyler-designed Nov 20, 2026
with its ESTIMATE. No verdict was re-judged; the frozen v2 core
was not modified.*
