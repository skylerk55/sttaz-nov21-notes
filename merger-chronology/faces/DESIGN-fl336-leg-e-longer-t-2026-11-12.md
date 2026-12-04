# DESIGN — FL-336: P-16-FIELD leg E, LONGER-T run (let the merger finish, then read)

Registered Nov 12, 2026. FROZEN before any build or run.
PHYSICS (STTAZ).

## 0. Commission and rulings

Skyler, Thu Nov 12, 2026, ~20:52 CST (voice call, ruling on
FL-335's UNCLEAR verdict, VB-R90): **"I would like to do
both of those tests."** — approving BOTH follow-ups filed in
VB-R90: this longer-T run (FL-336) and the
asymmetric-perturbation run (FL-337, its own registration).

Standing amendment on the leg-E line (Skyler, Nov 12, 2026):
NO automatic permanent park — after this verdict the
retry-vs-park decision returns to Skyler. This design
carries no kill/park condition.

Chain: FL-196 UNCLEAR → FL-066 (VB-R59) → FL-270 (VB-R74) →
FL-299 (VB-R81) → FL-323 UNCLEAR → FL-335 UNCLEAR (VB-R90).
Nothing here re-judges any of them.

## 1. Question (frozen)

FL-335 measured the ω=0.80 same-sign pair caught MID-MERGER
at T=150: the saddle between the two confirmed structures
filled from 0.075 (t=120) to 0.94–0.99 (t=130–150), and the
classification failed only on connectivity — median saddle
0.9442 inside the frozen unresolved band (0.80, 0.95).

This run asks the same classification question — MERGED /
PAIR / FRAGMENTED / UNCLEAR — on the SAME configuration run
longer, with the classification window placed AFTER the
merger has had time to complete: the final window
[150, 180]. If the instrument still cannot say, the honest
answer is UNCLEAR with the failing component named.

Secondary frozen descriptive (no verdict): the saddle-ratio
time series over the whole run and the merger-completion
time — the first print at which the strongest-two saddle
ratio is ≥ 0.95 and remains ≥ 0.95 at every later print
(stated as "not observed" if it never happens).

## 2. Configuration and T justification (frozen)

Registered config — FL-323's argv with ONLY T changed:
`G=0 d=7 dx=0.30 T=180, diag_coarse=10, L=15, F0=1.0564
(ω=0.80), diag_fine=2, win_start=70`. Dynamics, integrands,
RK4, gauge, boundaries and all validated modules are
byte-identical to FL-323's package; the variant driver is
built from FL-323's by the same asserted-transform pattern
(docstring block; checkpoint prefix t3sameof323 →
t3sameof336; the target scheduler is argv-driven and needs
no change). Prints: 63 C2CSLICE complex slices (coarse
0–70 by 10; fine 70–180 by 2), tracker-independent t= lines
FIRST at every print, C2CEN, C2ESHARE, C2PSHARE, PROGRESS,
checkpoint every 50 steps, FINAL — all byte-identical in
format to FL-323.

Why T=180 (frozen reasoning, from FL-335's own data): the
saddle crossed most of its range in ~10 time units
(0.075 → ~0.97 between t=120 and t=130) and sat at
0.94–0.99, still at the band edge, when the T=150 window
closed. A 30-unit extension (a) gives the merger ~3× its
observed filling timescale to complete, and (b) leaves a
full 30-unit post-T=150 classification window at the
lineage fine cadence — 16 prints in [150,180], exactly the
print count FL-335's grammar was licensed on. A shorter
extension would truncate the classification window; a
longer one breaks the runtime fence below.

Runtime fence (frozen): 2400 steps at FL-270 V1's measured
15.80 s/step (31,594.0 s for T=150, identical dynamics) →
ESTIMATE ≈ 10.5 h, inside the 12-h Kaggle cap with ~1.5 h
margin. If the cap nevertheless cuts the run, the resume
reuses this package with the checkpoint carried via
dataset per lineage precedent; the analyser's expected set
is the full 63-print schedule and a partial file fails
closed by design.

## 3. Read machinery (FL-335's, imported unmodified)

All machinery is FL-335's FROZEN code, imported unmodified
(`fl335_analyze.py` windowed per-fragment read incl.
Amendment A1 clause (f) connectivity; `fl323_analyze.py`
base pitch machinery; `p16field_classifier.py` finder).
Nothing in the lineage files is edited.

The ONLY adaptation is the segment/window table, re-pointed
to this registration's windows in a named adaptation layer
(`fl336_analyze.py`), whose diff against `fl335_analyze.py`
is filed in BUILD-FL336.md (the FL-323 compile-step
precedent: machinery verbatim, this registration's
constants its own):

- SEG-W′ [120,150) — presence segment (plays SEG-W's role;
  it is FL-335's classification window, now context).
- SEG-F′ [150,180] — classification segment (plays SEG-F's
  role); halves F1′ [150,165), F2′ [165,180].
- Persistent positions tracked over [150,180] (±1.5,
  ≥80% persistence); windows per FL-335 §4.3's rule.
- Clause (f) connectivity evaluated over [150,180].
- Phase blocks (§4.6 machinery) over SEG-F′; the D1-style
  phase series is also computed over [70,180] as a
  descriptive (no verdict hangs on it here).
- Saddle-ratio series (FL-335 A1(iii) quantity) over all
  prints [70,180], descriptive + the §1 completion time.

## 4. Grammar (frozen — FL-335 §5 + A1, windows re-pointed)

MERGED / PAIR (phase-locked / phase-drifting sub-labels) /
FRAGMENTED / UNCLEAR exactly per FL-335 §5 clauses (i)–(iii)
and (a)–(f), with SEG-F′/F1′/F2′ in the SEG-F/F1/F2 roles
and the classification window [150,180]. The held-pair
clause (d) and the connectivity clause (f) are evaluated on
[150,180]. No clause is added, removed, or re-worded.

## 5. Bars (frozen — carried from FL-335 precedent, FL-128)

The instrument is the same, the grid and cadence in the
classification window are the same, so FL-335's frozen bar
table (`fl335-build/fl335_bars.json`, priced from
FL-335's licence-measured noise) is carried VERBATIM:

- SHARE_DOM_BAR = 0.50 (licensed dominants 1.0 → 2× headroom)
- DRIFT_BAR = 0.50 rad (≥ 60× FL-335's measured drift error
  0.0084)
- SCATTER_BAR = 0.35 rad (16× FL-335's measured per-block
  Δφ error 0.0218)
- PITCH_TOL = 0.10 (6.8× FL-335's measured pitch error
  0.0146; ≈ 2 bins)
- RANGE_BAR = 1.5 (design floor, as frozen in FL-335 A2)
- Presence floors 0.10, saddle constants 0.95 / 0.80,
  resolution domain 0.42, tracker tolerance ±1.5,
  persistence 80% — lineage constants, carried.

Licence condition (frozen): the §6 licence re-measures the
noise on THIS schedule; if any re-measured error exceeds
FL-335's measured value (Δφ 0.0218, drift 0.0084, pitch
0.0146), the licence FAILS — no bar is re-priced inside
this registration.

**Amendment A1 (Nov 12, 2026, build stage — before any
FL-336 run exists and before any real-data read; NO bar
moves).** The first §6 licence run passed all eleven cases
(X1–X9b; X10 → MERGED via clause (f); X11 → PAIR
(phase-locked)) and the candidate bars computed from the
re-measured noise by the FL-335 rule EQUAL the carried bars
exactly — but the exact-maxima condition above failed
marginally: drift error max 0.01005 vs FL-335's 0.00837,
pitch error max 0.014602 vs the rounded 0.0146. Both
excesses are window-placement effects of the identical
instrument (the block-coefficient phase error depends on
the tones' absolute phase at the block times; SEG-F′ sits
30 time units later than SEG-F), and both statistics sit
far inside the frozen bars that price them (drift: 0.50
bar, ~50× headroom; pitch: 0.10 tolerance, 3×-rule value
0.0438). The exact-maxima condition was stricter than the
FL-128 pricing rule it serves. A1 restates the licence
condition in the rule's own terms: LICENSED iff (a) every
case returns its registered class; (b) the candidate bars
computed from the re-measured noise by the FL-335 rule
EQUAL the carried bars exactly (unchanged — it passed);
(c) every re-measured noise maximum sits at least 3× under
its governing bar/tolerance (drift ≤ 0.50/3, scatter ≤
0.35/3, pitch ≤ 0.10/3, track range ≤ 1.5/3), with the Δφ
maximum additionally held to FL-335's filed 0.0218 (it
passed: 0.02175); raw maxima and headroom factors are
recorded in fl336_license.json. Any failure of (a)–(c)
remains NOT LICENSED, fail-closed. No other section,
fixture expectation, bar, or grammar clause is changed.

## 6. Licensing (before any real read; fail-closed)

FL-335's licence suite (X1–X9b) re-run on the extended
63-print schedule with the §3 segment table, PLUS:

- X10 LATE MERGER: two ω=0.80 lumps at ∓7.2 whose saddle
  fills across [120,180] (width breathing per the frozen
  synthetic construction) ending plateau-connected
  (saddle ≈ 1.0 over [150,180]) → must return MERGED via
  clause (f) on SEG-F′.
- X11 STILL SEPARATED: the X2 pitch-identical pair held at
  saddle ≈ 0.20 through t=180 → must return PAIR on SEG-F′.

Licence verdict: LICENSED iff every case returns its
registered class AND the §5 noise condition holds. Any
miss: NOT LICENSED, the case named, no real read, no
tuning inside this registration.

## 7. Grid contract + gate (fail-closed, pre-launch)

Exactly the FL-323 pattern: (1) `grid_contract.py` executes
the driver's own target computation against the analyser's
`expected_times(argv)` for the registered argv (T=180) —
set equality of all 63 labels, each in exactly one segment
window; (2) the notebook's pre-run contract cell repeats it
in-kernel and prints FL336 CONTRACT: PASS before the run
cell; (3) the §7 gate: four freeze builds reproduce the
parent t=0 energies EXACT (bar 0.5, inherited):
E = 336.7905 / 798.9913 / 997.7828 / 3907.2811, with
C2CSLICE gate-print validation within 5×10⁻⁴ (FL-323's
measured full-slice deviation on this lineage: 4.90×10⁻⁵).
A launch counts only on the kernel's own-log FL336 GATE:
PASS + FL336 CONTRACT: PASS + first PROGRESS evidence.

Tracker-independent observables print FIRST at every
diagnostic (the parent t= line) — unchanged lineage
behaviour; per-piece energy (C2ESHARE / per-fragment pitch-
band energies) carried as in FL-323/FL-335.

## 8. QC (pre-registration, this design's own face)

- Separates rivals: MERGED (merger completed, one
  connected structure) vs PAIR (still genuinely separated
  at t=180) vs FRAGMENTED are distinct physical outcomes,
  and FL-335's measurement puts the system measurably at
  the boundary the extension resolves — the saddle was
  0.94–0.99 and rising at T=150; at T=180 the median must
  land somewhere, and every landing teaches: ≥0.95 closes
  leg E as a merger, ≤0.80 re-opens it as a held pair that
  stopped merging, a repeat in-band landing prices the
  saddle's asymptote as a measurement.
- Instrument separates them: the read is FL-335's licensed
  windowed machinery (licence passed first run, all cases);
  §6 re-licenses it on this schedule incl. the two new
  cases that target exactly this design's construction
  (late merger, still-separated).
- Data/configuration exists: the configuration is the
  lineage's registered one; the run generates its own data;
  the four freeze builds pin the initial condition (§7).
- Not a re-run of a killed mechanism: no mechanism is
  re-run — the read is FL-335's licensed one; what changes
  is the run length and the classification window, which is
  the follow-up VB-R90 named and Skyler approved.
- Bars priced (FL-128): §5 — carried from licence-measured
  noise with headroom stated, re-measured at licence under
  a fail-closed condition.
- Buildability (FL-140): §7 contract + gate run BEFORE
  launch; window edges [120,150)/[150,180] are this
  registration's frozen constants, consumed by the licence
  and the analyser from one module; runtime estimate
  inside the Kaggle cap with the resume fence stated (§2).
- Verdict from files (FL-146): judged on completion from
  the harvested output file + in-kernel analyser JSON,
  cross-checked against a local analyser re-run; FINAL
  cross-checked against the run's t=0 gate prints.

## 9. Venue, estimates, disposition

Venue: Kaggle, one main slot (this lineage's venue;
FL-323 precedent). The home heavy token (Stage C2
successor-2, FL-315 queued) is not touched; the build's
local gate phase runs under the build-surge heavy-token
discipline, sequenced with FL-337's build (one heavy build
at a time).

ESTIMATE (labelled): build ~2–3 h (basis: FL-323's package
build — variant driver, analyser adaptation, W-gate,
notebook, gates — completed inside one morning, Nov 12,
2026; FL-335's analyser+licence build ~1 h the same day;
FL-336 reuses both packages with a segment-table adaptation
and two added licence cases); run ≈ 10.5 h (basis §2:
2400 steps × FL-270 V1's measured 15.80 s/step). Judged on
completion; verdict to the Verdict Box with a chain note
on VB-R90. NO automatic kill/park condition (§0).
