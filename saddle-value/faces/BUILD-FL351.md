# BUILD — FL-351: detuning scan / Arnold tongue

Design: `../DESIGN-phase-lock-merger-suite-2026-11-20.md` §4 FL-351.
Venue: Kaggle. ESTIMATE (design): build 3–5 h, run ~9 h per rung.

## Package (fl351-build/, FL-337 pattern)

Payloads copied UNMODIFIED from fl337-build (sha-verified in the
notebook staging cell): phaseB2_bssn.py, phaseB2nbopt_bssn.py,
phaseB2_matter_reduction.py, p16field_classifier.py,
fl323_analyze.py, fl335_analyze.py + fl335_bars.json,
grid_contract.py, dryrun_gate.py, fl337_dphi.py (the Δφ read).
Generated here:
- `t3same_omega_field351_ckpt.py` — FL-337 driver + asserted
  transforms (38 diff lines vs the FL-337 driver, audited):
  argv[11] F0R (right ball's own F0), argv[12] WTARG_R (target
  ω steering the right ball's BVP guess — (F0, guess) jointly
  select the branch in this lineage); a second solve_chain
  (`_solve_for`) at F0R; per-ball splines in the metric
  superposition and the matter loop (fb/fpb/Theta/B use the
  ball's own profile and w_phys); FL-337's δ rotation retained
  (registered rungs use δ=0). Checkpoint prefix t3sameof351.
- `fl351_f0cal.py` + `fl351_f0cal.json` — the F0 calibration
  instrument: for each target ω_R, scan F0 with
  guess=_flat_guess(ω_R) over the driver's own static_solution,
  accept |w_phys − ω_R| ≤ 0.005. Anchors must recover
  (0.80→1.0564, 0.85→1.0633, 0.90→1.0118) before any rung is
  cleared; BVP non-convergences are recorded, never retried
  blindly. Calibration results are appended below when the scan
  completes.
- `fl351_bars.json`, `make_notebook351.py`, `fl351-kaggle.ipynb`
  (13 payloads, sha-verified against disk), `fl351_push.req.json`
  (private, Internet OFF, wheels dataset — FL-337 pattern).

## Registered ladder

ω_L = 0.80 fixed (F0=1.0564). ω_R rungs (Δω): 0.80 (0, control),
0.82, 0.84, 0.86, 0.88, 0.90, 0.95, 1.00 (+0.02…+0.20) and
0.78, 0.76, 0.74, 0.72, 0.70, 0.65, 0.60 (−0.02…−0.20). Each rung
runs with its calibrated (F0R, WTARG_R=ω_R). The notebook as
built carries the Δω=0 control rung; other rungs are the same
notebook with the run argv's F0R/WTARG_R replaced (staging
record per push).

## Bars (design §4 FL-351c)

LOCKED at a rung iff final-window |Δφ| ≤ 0.11 (PRICED, FL-337
LOCK_TOL) AND tone difference ≤ 0.1 (PRICED lineage PITCH_TOL).
Tongue boundary = first rung failing either, confirmed by the
next rung out. **Tongue WIDTH is a measurement — UNPRICED**
(no width noise exists until the ladder's replicate scatter is
measured; FL-128). No verdict word on width.

## Gates

- Gate 0 (in-kernel, fail-closed): T=0 build-only at F0R=F0
  must print the frozen configuration (E=3907.2811 lineage) —
  the notebook's gate cell asserts DONE before any run.
- Local heavy selftest (101³ t=0 build) NOT run in this pass:
  host MemAvailable ~1.3 GB vs the family's ~3 GB smoke gate —
  deferred, same class as FL-337's gate; the in-kernel gate is
  the launch gate (FL-336/337 precedent).
- Per-rung F0 calibration (light, 1D) must show status OK for
  that rung's ω_R before its push.

## Calibration results (fl351_f0cal.json, Nov 20, 2026)

Anchors RECOVERED (the licence check): ω=0.80 → F0R 1.0565
(expected 1.0564, err in w 0.0002); ω=0.85 → 1.0635 (expected
1.0633, err 0.0005); ω=0.90 → 1.0120 (expected 1.0118, err
0.0001). Ladder rows cleared so far: ω_R=0.84 → F0R 1.0650
(err 0.0020, OK); ω_R=0.86 → F0R 1.0590 (err 0.0004, OK).
Full ladder scan COMPLETE (all 16 targets, fl351_f0cal.json):
**cleared OK (8):** 0.78 → 1.0460, 0.80 → 1.0565, 0.82 →
1.0635, 0.84 → 1.0650, 0.85 → 1.0635, 0.86 → 1.0590, 0.88 →
1.0425, 0.90 → 1.0120. **NOT cleared, fail-closed (8):**
0.95 (best F0R 0.998, err > 0.005) and 0.70 (best F0R 1.058,
err > 0.005) — best-effort only, rungs not cleared; 1.00,
0.76, 0.74, 0.72, 0.65, 0.60 — NO F0 FOUND in the scanned
range [1.00, 1.09] with guess steering at the target ω.
Pattern on the face: the guess-steered branch is reachable
for ω_R ∈ [0.78, 0.90] inside this F0 window and not outside
it; widening the scan (F0 range / guess strategy) for the
outer rungs is a separate build decision, not a silent retry.
The tongue campaign as cleared covers Δω ∈ [−0.02, +0.10]
plus the +0.06/+0.08 rows — enough to find a boundary if one
lies in that span; if every cleared rung locks, the boundary
statement waits on the outer-rung calibration decision.
BVP non-convergences during scans: 10–21 per target, recorded
in the json.

## Status

BUILT + READY (control rung; ladder rungs clear individually
as their calibration rows land). FL-361 is gated on this item's
measured tongue boundary.

## Packaging fix (Nov 20, 2026, 22:06 CST pipeline check)
- grid_contract.py referenced the FL-337 driver filename — fixed to this package's own driver (one line), the bug that killed FL-362 V1 in-kernel. STILL OWED before any push: this package's notebook staging lacks FL-337's shim (home-path phaseB2_matter_reduction.py) + numba blocks — the bug that killed FL-362 V2. Patch make_notebook in the FL-362 pattern, contract-test locally, then push. Record: goals hidden_files/kaggle-check-2026-11-20-2206.md.

## Gate-fail fix (Nov 21, 2026, 02:06 CST check)
V1 (kernelId 146366577) GATE FAILED closed in-kernel: NameError:
name 'fsd' is not defined at driver line 316 — `fsd = fs.derivative()`
sat one line AFTER the SPL_L tuple that uses it. Fix: the definition
line moved before SPL_L (one-line reorder; no physics, bar, or
validated-module byte changed; SPL_R already used fs2.derivative()
inline). Notebook rebuilt, local grid_contract PASS, V2 pushed and
RUNNING VERIFIED from its own log (GATE PASS, t=0 Q=3286.2835
E=3907.2811). V1's failure is recorded, not hidden.

## Δω ladder build fix (Dec 2, 2026, full-pipeline pass)
Driver `_WTARG_R` map in `t3same_omega_field351_ckpt.py` (this package's
build copy) extended with the cleared ladder rungs from
`fl351_f0cal.json` (status OK rows only): 1.046→0.78, 1.0635→0.82,
1.065→0.84, 1.059→0.86, 1.0425→0.88. Rung 0.95 NOT cleared and
0.76/1.0 have no F0 — excluded. Face note: rung 0.82's calibrated
F0R 1.0635 sits 2e-4 from rung 0.85's key 1.0633 — distinct at the
map's 4-decimal rounding. The control rung is COMPLETE (kernel
COMPLETE via API, Dec 2 04:38 keeper; RESULTS-fl351-dw0-control-
2026-11-21.md); this face's older "BUILT + READY" line refers to the
control only. Ladder arms remain unlaunched, sequenced behind the
FL-633 campaign; the notebook must be regenerated with
make_notebook351.py before any ladder push (the built .ipynb embeds
the pre-fix driver).

## Ladder rung ω_R = 0.82 LAUNCHED (Dec 2, 2026, repair + keep-moving pass)
Notebook regenerated via make_notebook351.py from the fixed driver;
embedded payload sha verified == disk driver sha; _WTARG_R map (incl.
1.0635→0.82) confirmed inside the embedded payload. Rung variant
`fl351-kaggle-rung082.ipynb`: gate+run argv F0R 1.0564 → 1.0635 (left
ball unchanged). f0cal row 0.82: F0R 1.0635, w_phys 0.82017, status OK.
MAP COLLISION, on the face: the same rounded F0R 1.0635 also calibrates
ω = 0.85 in fl351_f0cal.json (w_phys 0.84946); the driver map resolves
1.0635 → 0.82, so this launch runs the 0.82 arm; the 0.85 arm remains
reachable via its original anchor key 1.0633 → 0.85. First push attempt
with the CLI-shaped req was rejected (HTTP 400 'Invalid value for id');
converted to the connector API shape (slug/newTitle/text/
datasetDataSources) and pushed clean: fl351-kaggle V3, kernelId
146366577, hasError false. LAUNCHED-UNVERIFIED at filing; own-log gate
verification (STAGING OK / CONTRACT DONE / GATE PASS / w_phys_R≈0.82)
owed at first flush.

## Ladder rung ω_R = 0.82 JUDGED (Dec 3, 2026, status-audit gap closure)
V3 COMPLETE on Kaggle; harvested to `harvest-rung082-2026-12-03/` and judged STRICTLY from the harvested files (own log: STAGING OK → CONTRACT PASS → GATE PASS, `w_phys_R=0.8202` → RUN DONE, wall 25,125 s; t=0 Q=2497.2506 E=2598.1869; FINAL Q=1419.88 E=1239.443, dE −52.296%). **VB-R378: Δφ UNCLEAR; CONNECTIVITY UNCLEAR** — both frozen analysers fail their persistence preconditions (dphi: 0 of 2 required persistent lumps in [120,150]; FL-335: no persistent position in the final window), so no LOCK-clause bar margin is statable; Δω=+0.02 is not a boundary point in either direction. Record: `../RESULTS-fl351-rung082-2026-12-03.md`.

## Ladder rung ω_R = 0.78 BUILT + LAUNCHED (Dec 3, 2026, same pass)
Next cleared rung in queue order (Flush List FL-351 line: 0.78 first among the remaining). f0cal row 0.78: F0R 1.046, w_phys 0.77965, err 0.000354, status OK. Notebook `fl351-kaggle-rung078.ipynb` built from the regenerated control notebook (make_notebook351.py) with ONLY the title + gate/run trailing F0R changed 1.0564 → 1.0460 (diff-verified, 3 cells). **Trap (a) checked:** the embedded driver's `_WTARG_R` map carries `1.046: 0.78` — round(1.0460, 4) = 1.046 hits exactly that key; 1.046 is a unique key (no rounded-F0 collision for this rung; the 1.0635 0.82/0.85 collision does not touch it, and 0.85's 1.0633 anchor key remains intact in the map). All 13 embedded payloads sha256 == disk (driver sha a603cb6f…). **Trap (b) reconciled:** the older check records' "staging shim still owed" flag is STALE — the current make_notebook351.py staging cell DOES carry the FL-337 home-path shim for phaseB2_matter_reduction.py (plus the numba wheels route), and the 0.82 V3 kernel's own log proves it in production (`shim: staged phaseB2_matter_reduction.py…` → CONTRACT PASS → GATE PASS → RUN DONE). The self-conflict was Nov 20 face text vs the Nov 20 22:06 packaging fix + V2/V3 practice; V3/V4 practice governs. QC: clean-staging extraction of the rung078 notebook's own payloads → grid_contract FL337 CONTRACT: PASS (rc 0, ~8 s, light). Heavy local T=0 selftest NOT run (Door-2 holds the home heavy slot; in-kernel gate is the launch gate, BUILD precedent). ESTIMATE: build ~0.5 h (actual, light assembly); run ~7 h (basis: rung 0.82 actual wall 25,125 s ≈ 6.98 h). Pushed via push_rung078.py (connector API shape): **fl351-kaggle V4, kernelId 146366577, hasError false**; fresh board read at push: 4/5 running (fl594/fl511resume/fl671/fl633) — this launch fills the 5th slot. Status running, own log EMPTY + files [] at first read (buffering pattern) → **LAUNCHED-UNVERIFIED**; own-log verification owed at first flush (expect STAGING OK → CONTRACT PASS → GATE PASS with `w_phys_R≈0.78` → first PROGRESS).
