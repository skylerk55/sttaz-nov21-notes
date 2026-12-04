# DESIGN — FL-335: P-16-FIELD leg E, FIFTH attempt (windowed per-fragment pitch read) + WHY-DIAGNOSTIC arm

Registered Nov 12, 2026. FROZEN before any FL-335 read of the
real data (the only pre-freeze contact with the FL-323 record
is through FL-323's own frozen machinery and its judged
verdict, §2). PHYSICS (STTAZ).

## 0. Commission and rulings

Skyler, Thu Nov 12, 2026, ~17:07 CST (expert-flag walk
Item 11), on FL-323's UNCLEAR verdict: **"Try leg E once more
with a new read."** Minutes later, the addition that creates
Arm 2 of this design, verbatim: **"I think we are missing
something in leg e. I have a suspicion that whatever is
messing with that is important to understand."**

Standing amendment on this item (Skyler, Nov 12, 2026): NO
automatic permanent park — after this verdict the
retry-vs-park decision returns to Skyler. This design carries
no kill/park condition.

Chain: FL-196 holds leg E's UNCLEAR (P-16-FIELD, Task 3
same-sign, ω=0.80, judged Nov 5, 2026) → FL-066 STILL
UNCLASSIFIABLE (VB-R59) → FL-270 STILL UNCLASSIFIABLE
(VB-R74) → FL-299 STILL UNCLASSIFIABLE (VB-R81) → FL-323
UNCLEAR (judged Nov 12, 2026, own-log + harvested-file
verified; Verdict Box filing of FL-323's entry was still
outstanding at this registration — its verdict stands on the
kernel log, the in-kernel analyser JSON and the local
FL-146 re-run, §2). Nothing here re-judges any of them.

## 1. Question (Arm 1, unchanged from every leg-E attempt)

At T=150, is the ω=0.80 same-sign pair (the leg where the
binding well is deepest) MERGED (one connected structure), a
held PAIR (two persistent separated structures), or
FRAGMENTED (≥3 persistent structures)? If this instrument
cannot say, the honest answer is UNCLEAR with the failing
component named.

## 2. Data (analysis of existing data — no new run)

FL-323's Kaggle kernel output was harvested Nov 12, 2026 to
`kaggle-harvest-2026-11-12-fl323/fl323_output.txt`
(165,033 B): all 48 C2CSLICE complex-slice prints on the
registered schedule, the tracker-independent t= lines, C2CEN,
C2ESHARE, C2PSHARE, and FINAL t=150.0 Q=1144.84 E=1042.751 —
matching the kernel's own log. The in-kernel verdict JSON was
harvested alongside (`fl323_verdict_kaggle.json`).

FL-146 verification, done at build: FL-323's frozen analyser
re-run locally on the harvested file reproduces the in-kernel
verdict JSON EXACTLY (all fields). FL-335 therefore needs no
new simulation: it is a new READ of verified existing data,
held to fresh-run discipline (bars frozen before the read,
fail-closed, judged from the files).

**Record correction (found during this build, stated
plainly):** the file `fl323-build/fl323_verdict.json` is NOT
the run verdict — it is the build-time W5 smoke analyser
output (identical-ω synthetic: counts all 2, positions
±6.6, pitch π/4 exactly), written beside the smoke log at
build. The genuine run values (in-kernel JSON + kernel log +
local re-run, three-way agreement) are: finder final counts
[2,2,2,2,4,5,5,3,4,5,4,3,3,3,3,3] (unanimous ≥ 2 — the fence
fired correctly), persistent positions ±7.24, segment pitches
SEG-W 0.84823 / SEG-F 0.83449 (F1/F2 0.78540), all count 1,
share 1.0. FL-323's VERDICT (UNCLEAR, same failing read) is
unaffected; only the detail numbers differ from the smoke
file. FL-335 uses the genuine values throughout.

## 3. Why Arm 1 is a new instrument, not a re-run

FL-323's failing read, verbatim: "pitch count 1 against
unanimous spatial count >= 2 over the final window --
pitch-identical fragments not excluded". The global pitch
read sums the spectrum over the WHOLE slice: two lumps
singing the same tone are one component to it, by
construction, and FL-323's §5a fence therefore routed the
case to UNCLEAR. The fence was honest; the instrument's
blind spot is named exactly: it has no per-lump resolution.

FL-335's read removes that blind spot by construction:
the pitch decomposition runs SEPARATELY on a spatial window
centred on each persistent lump. Two pitch-identical lumps
then register as two objects, each carrying its own spectrum
— the exact case FL-323 could not exclude becomes the
licensed centre case (§6, X2). The §5a fence is RETIRED in
this registration, by name: global-pitch-1 vs spatial-≥2 is
no longer a fence trip; it is the expected signature of a
pitch-identical pair, resolved by the windowed read.

## 4. Arm 1 — the windowed read (machinery)

All base machinery is FL-323's FROZEN code, imported
unmodified (`fl323_analyze.py`: parse_log, expected_times,
spectrum, read_pitch, band_share, pitch_segments,
persistent_positions; `p16field_classifier.py`:
find_slice_maxima). Nothing in the lineage files is edited.

1. Parse; if any of the 48 expected times is missing →
   UNCLEAR (parse failure, missing times named).
2. Persistent positions over the final window [120,150] from
   the frozen tracker (finder maxima on |φ|, ±1.5 tracking,
   ≥80% persistence). FL-335 re-implements the same tracking
   to expose per-print tracks and FAILS CLOSED if its
   persistent centres disagree with the frozen function's.
3. Windows: centre c → z ∈ [c − W, c + W],
   W = min(3.6, 0.45 × smallest pairwise centre separation)
   (W = 3.6 for a single centre). Windows never reach the
   neighbouring centre.
4. Per window, per frozen segment (SEG-W [70,120),
   SEG-F [120,150], F1 [120,135), F2 [135,150]): the windowed
   pitch read — FL-323's spectrum/read_pitch on the window's
   columns only (Hann, zero-pad ×4, prominence ≥ 10%,
   separation ≥ 0.3, band shares at inter-peak minima).
5. Per window: slice-power share per print (Σ|φ|² over the
   window ÷ Σ|φ|² over the slice) and per segment.
6. Relative phase (classification input, §5): per SEG-F
   block of 4 consecutive prints, each window's complex
   coefficient at the reference pitch (direct sum
   Σ_t Σ_{z∈win} φ·hann·e^{−iω(t−t_block)}; reference ω =
   mean of the two windows' SEG-F dominant pitches; t_block =
   the block's first time, common to both windows).
   Δφ(block) = arg(C_R · conj(C_L)), wrapped; drift = linear
   fit over block centres, reported as total unwrapped change
   across SEG-F; scatter = circular SD of fit residuals.

## 5. Arm 1 — grammar (frozen)

A persistent position is a CONFIRMED FRAGMENT iff its
window satisfies all of: (i) SEG-F windowed pitch count ≥ 1
with dominant within-window share ≥ SHARE_DOM_BAR; (ii)
SEG-W presence: band share of the windowed SEG-W spectrum
within ±0.30 of the SEG-F dominant pitch ≥ 0.10 (the lineage
presence floor); (iii) half-persistence: F1 and F2 windowed
reads each carry a component within ±0.30 of the SEG-F
dominant with share ≥ 0.10.

- MERGED: exactly 1 persistent position AND it is confirmed.
- PAIR: exactly 2 persistent positions, both confirmed, AND
  the held-pair clause holds (below). Sub-label recorded:
  PAIR (phase-locked) if the §4.6 drift/scatter are inside
  the DRIFT_BAR / SCATTER_BAR, else PAIR (phase-drifting).
- FRAGMENTED: ≥ 3 persistent positions, all confirmed.
- UNCLEAR, with the failing read named, on any of:
  (a) a persistent position that is NOT confirmed (a position
      with no tone of its own — finder artefact route);
  (b) a global SEG-F pitch component with share ≥ 0.10 lying
      > 0.42 (the lineage resolution domain) from every
      confirmed window's dominant pitch (a tone with no
      window home);
  (c) the confirmed count's class differs between the F1 and
      F2 halves (per-half confirmation by clause (iii) counts);
  (d) HELD-PAIR FAILURE: exactly 2 confirmed fragments whose
      tracks separate across the final window (either track's
      range > RANGE_BAR with the pair separation's linear
      slope positive) AND whose Δφ winds beyond DRIFT_BAR —
      a separating, phase-winding pair is not a held pair,
      and the fragment clause needs ≥ 3; this instrument
      will not force it into either;
  (e) parse/licensing failure, or the §4.2 tracker
      consistency check failing.
- The old global §5a fence does NOT exist here (§3). A
  pitch-identical confirmed pair is PAIR, with its coherence
  measured by Arm 2 — never reclassified by it.

## 6. Arm 1 — licensing (W-gate analogue; bars priced, FL-128)

Synthetic C2CSLICE-format series on the leg's own schedule
(FL-323 W-gate constructions: sech lumps, width 2.2, on the
101-point z grid), built and run BEFORE the real read:

- X1 single lump, ω=0.80, centre 0 → MERGED.
- X2 THE HARD CASE (the FL-323 killer): two pitch-IDENTICAL
  lumps (ω=0.80) at ∓6.6, equal power, constant phase offset
  Δφ=0.7 → PAIR (phase-locked); both windows' dominants at
  0.80; Δφ recovered inside the priced noise.
- X2b same pair at ∓7.2, Δφ winding linearly by 3.0 rad over
  [70,150] → PAIR (phase-drifting); drift recovered inside
  the priced noise.
- X3 different-tone pair: ω=0.80 (share 0.70) / ω=0.30 at
  ∓6.6 → PAIR; per-window dominants correct (the licensed
  Δω=0.50 operating point, FL-323 W2 precedent).
- X4 three lumps (0.80 at ∓6.6, 0.30 at 0) → FRAGMENTED.
- X5 separating fragments: two ω=0.80 lumps moving apart
  inside the final window (∓5.5 at t=120 → ∓9.5 at t=150)
  with Δφ winding 4.0 rad across SEG-F → UNCLEAR via the
  §5(d) held-pair failure clause.
- X6 lumpy single: one lump at 0 whose width breathes
  (2.2 → 3.4) so |φ| flattens/shoulder-splits on some prints
  → must NOT return PAIR or FRAGMENTED.
- X7 noise battery: X2 re-run at Δφ ∈ {0, 0.7, 2.0, −1.3} ×
  amplitude ratio {1.0, 0.75} — measures the read's Δφ
  recovery error, drift error, per-window pitch error and
  dominant-share error. THESE MEASUREMENTS PRICE THE BARS.
- X8 leakage: X3's construction read per window — the
  cross-window contamination of each window's dominant
  share, priced beside SHARE_DOM_BAR.

Bar-setting rule (frozen here; the measured numbers and the
resulting numeric bar table are appended as Amendment A1
after licensing and BEFORE the real read — the FL-323
build-time amendment pattern; no bar moves after):
- SHARE_DOM_BAR = 0.50, provided every licensed pure-window
  dominant measures ≥ 0.75 (≥ 1.5× headroom); else the
  licence FAILS and the design returns unnamed.
- DRIFT_BAR = max(0.50 rad, 3 × max |drift recovery error|
  over X7/X2b); SCATTER_BAR = max(0.35 rad, 3 × max Δφ
  residual scatter over X7).
- PITCH_TOL (descriptive, Arm 2) = max(0.10, 3 × max
  per-window pitch error over X7) — 0.10 ≈ 2 SEG-F bins.
- RANGE_BAR = max(1.5, 10 × max stationary-track range over
  X1/X2/X3).
- Presence floors 0.10 are the lineage floors (FL-323 §5:
  share tolerance 0.05 measured → 2× headroom), carried.
Licence verdict: LICENSED iff X1–X6 return their registered
classes (X6: not-PAIR and not-FRAGMENTED), X7 completes the
noise table, and X8's contamination leaves SHARE_DOM_BAR its
headroom. Any miss: NOT LICENSED, the case named, no real
read, no tuning inside this registration.

## 7. Arm 2 — WHY-DIAGNOSTIC (Skyler's suspicion; measurements only)

Purpose, in Skyler's words (§0): whatever is messing with
leg E may itself be important to understand. This arm treats
FL-323's disagreement as a MEASUREMENT TARGET. It carries
NO classification verdict, moves NO Arm-1 bar, and anything
that looks like physics is filed as a measurement/pattern
with its method stated — never upgraded to a claim inside
FL-335. Instrument → data → theory order.

Frozen quantities (defined here, before the read; all
computed from the same verified file, windows from Arm 1):

- D1 PHASE RELATION over the whole run: §4.6 coefficients in
  consecutive blocks across [70,150] (SEG-W: 5 blocks of
  5 prints; SEG-F: 4 blocks of 4 prints) at the common
  reference pitch. Reported: the Δφ(t) series (wrapped and
  unwrapped), total winding over [70,150], best-fit drift
  rate (rad per unit t) with residual scatter, per segment.
  Question it prices: are the two lumps phase-locked (one
  system singing), drifting at a steady rate, or wandering?
  Noise: X7's recovery errors, stated beside the numbers.
- D2 TONE IDENTITY over the whole run: each window's
  dominant pitch per segment (SEG-W, SEG-F, F1, F2);
  |ω_L − ω_R| per segment against PITCH_TOL. Question: is
  each lump's own tone identical to the other's, within
  priced noise, across the whole run — not just the final
  window? (FL-323's global read showed SEG-W 0.84823 vs
  SEG-F 0.83449 — a global drift the windows can localise.)
- D3 POSITIONS AND SHARES over time: per-print track
  positions over [70,150] (Arm 1's tracker, descriptive
  extension); per-window slice-power share per print;
  the driver-carried C2CEN series (zbar_L/R, Q_L/Q_R) and
  C2PSHARE per-peak table over the whole run, as printed.
  Characterisation per track with frozen descriptive
  thresholds: STATIONARY if range ≤ RANGE_BAR and
  |slope| × 80 ≤ 1.0; BREATHING if range > RANGE_BAR with
  |slope| × 80 ≤ range/2; DRIFTING otherwise. (Labels are
  descriptive conventions, stated as such.)
- D4 FAILURE-HISTORY TABLE across all leg-E attempts —
  each attempt, the stage it failed at, and the
  common-feature check on the underlying data:
  FL-066 — READ stage (grammar needed a per-fragment share;
  the record carried only a per-half split; blocker met at
  t=133.7, final window). FL-270 — READ stage (driver vs
  analyser peak-count disagreement at t=149.8, final
  window). FL-299 — PACKAGING stage (slice time-grid
  mismatch; no read at all, failure from t=20 onward).
  FL-323 — READ stage (the §5a fence: global pitch vs
  spatial count, final window).
  Frozen checks: (i) all four attempts read the SAME
  configuration (ω=0.80 same-sign pair, d=7, T=150) — they
  are successive reads of one system, not four independent
  datasets; (ii) three of four failures were met in the
  FINAL window; FL-299's is the exception and is purely
  packaging; (iii) the data feature, measured here from the
  FL-323 file: the C2PSHARE per-print peak count and peak
  table over the run — how often the driver's own 3D peak
  read carries ≥ 3 components, and what the final window's
  three components are (positions/shares). The table states
  whether the failures share a data feature or are
  independent instrument faults; the instrument faults are
  already known to be mechanistically independent (four
  different mechanisms, each verified at its own build).

## 8. QC (pre-registration, this design's own face)

- Separates rivals: the windowed read resolves exactly the
  construction that fenced FL-323 (pitch-identical lumps),
  and §6 licenses that resolution on synthetic truth before
  any real read — the separation is demonstrated, not
  asserted. MERGED / PAIR / FRAGMENTED remain distinct
  physical outcomes.
- Data exist: verified on disk (§2) — all 48 complex slices,
  FINAL cross-checked, FL-146 re-run reproduction exact.
- Not a re-run of a killed mechanism: the killed item is the
  GLOBAL pitch count as structural carrier (FL-299/FL-323's
  read). The windowed read is a different instrument with
  its own licence; the classification question is unchanged
  and still open (FL-196).
- Bars priced (FL-128): §6's rule — every Arm-1 bar is set
  from licence-measured noise with its headroom stated, in
  Amendment A1, before the real read. Arm 2 reports
  measurements with their noise beside them and carries no
  verdict bars at all.
- Buildability (FL-140): pure analysis of a 165 KB file;
  every window edge is computed from the frozen tracker by
  one rule (§4.3) consumed by both arms; the §4.2
  consistency check fails closed on any tracker divergence.
- Verdict from files (FL-146): judged from the harvested
  file on disk; FINAL cross-checked against the run's t=0
  gate prints (E=3907.2811 at t=0, the §7 freeze value).
- Tracker-independent observables print first: Arm 1's JSON
  carries the t= line series (Q, E) before any windowed
  product; the classification never depends on them.

## Amendment A1 (build-time, Nov 12, 2026 — before any FL-335 read; no bar moved)

Record examination with the lineage's FROZEN per-print
classifier (`p16field_classifier.classify_print`, the prior
record's own machinery — not an FL-335 read) shows the
final-window axial slice is a near-flat-topped structure:
maxima amplitudes within ~5% of each other, saddle ratios
frequently in the classifier's plateau band, maxima
wandering. Persistent maxima on such a plateau can be ripple
crests of ONE connected structure, and §5 as frozen would
call two confirmed crests PAIR. That is a separation this
instrument must not fake. Two additions, both importing the
programme's OWN frozen constants (SADDLE_PLATEAU = 0.95,
SADDLE_GENUINE = 0.80 — inherited, not tuned):

(i) §5 gains clause (f) CONNECTIVITY, evaluated whenever
≥ 2 fragments are confirmed, before PAIR/FRAGMENTED is
returned. Per final-window print: each confirmed centre's
peak = the finder maximum nearest it within ±1.5 (the
tracker tolerance); the saddle ratio between adjacent
centres = min |φ| strictly between the two peak indices ÷
mean of the two peak amps (the frozen classifier's own
formula). A print with no peak within ±1.5 of a centre is
skipped; if < 80% of final prints yield a ratio for a pair
of neighbours, that adjacency is UNRESOLVED. Take the
MEDIAN ratio per adjacency over the final window:
≥ 0.95 → the neighbours are connected (one structure);
≤ 0.80 → genuinely separated; between → UNRESOLVED.
Classes: all adjacencies connected → the confirmed
fragments are one connected structure → MERGED (connected
plateau, stated as such); all separated → PAIR/FRAGMENTED
proceeds per count; any UNRESOLVED adjacency, or a mix of
connected and separated, → UNCLEAR with the failing read
"saddle ratio in the frozen classifier's unresolved band /
mixed connectivity (median ratios listed)". The §5(d)
held-pair clause is evaluated only for a separated pair.
(ii) §6 gains licence cases X9 (plateau pair: two ω=0.80
sech lumps, width 4.5, at ∓5.5 — saddle ≈ 1.0 by
construction → must return MERGED via clause (f)) and X9b
(the X2 narrow construction re-checked against clause (f):
saddle ≈ 0.20 → PAIR stands).
(iii) §7 D3 gains the saddle-ratio time series (per print,
strongest-two-peaks and per-adjacency, frozen classifier
quantities) — descriptive, frozen here before the
diagnostic runs.
The numeric bar table (§6 rule) is appended as Amendment
A2 after licensing, before the real read, as planned.

## Amendment A2 (Nov 12, 2026 — frozen numeric bar table, after licensing, before the real read)

Licence measurements (`fl335-build/fl335_license.json`,
X7 battery + case recoveries): Δφ recovery error max
0.0218 rad; drift recovery error max 0.0084 rad (X2b drift
0.9084 vs 0.9000 constructed); per-window pitch error max
0.0146 (≈ 0.3 SEG-F bins — the bin floor); phase residual
scatter at machine zero on noiseless synthetics (the bar
below is therefore the design floor, stated as such, and is
16× the measured per-block Δφ error); stationary-track
range 0.0 (grid-quantised); minimum licensed dominant
within-window share 1.0; X8 cross-window leakage 0.0.
FROZEN BARS (`fl335-build/fl335_bars.json`):
- SHARE_DOM_BAR = 0.50 (licensed dominants 1.0 → 2× headroom)
- DRIFT_BAR = 0.50 rad (≥ 60× the measured drift error;
  design floor governs)
- SCATTER_BAR = 0.35 rad (design floor; 16× the measured
  per-block Δφ error)
- PITCH_TOL = 0.10 (6.8× the measured pitch error; ≈ 2 bins)
- RANGE_BAR = 1.5 (design floor; stationary tracks measure
  0.0, breathing/plateau behaviour is what it separates)
Presence floors 0.10, saddle constants 0.95 / 0.80,
resolution domain 0.42, tracker tolerance ±1.5, persistence
80% — lineage constants, carried. No bar moves after this
amendment.

## 9. Venue, estimates, disposition

Venue: home machine, analysis only (FFT-scale work on a
165 KB file — seconds of compute; NOT a heavy job; the home
heavy token held by Stage C2 successor-2 is not touched and
nothing is displaced). No Kaggle run is needed or launched.

ESTIMATE (labelled): design + build + licence ~2 h (basis:
FL-323's analyser adaptation + W-gate took ~1 h of build on
Nov 12, 2026; FL-335's analyser is new code of similar size
plus one diagnostic module); the real read itself < 1 min.
Judged on completion; verdict to the Verdict Box with a
chain note; RESULTS file in `research/sttaz-v2/`. NO
automatic kill/park condition (§0): whatever the verdict,
the next-step decision returns to Skyler.
