# GATE — FL-261 shell-convergence diagnostic (P-32F / VB-R36 follow-up)

**BUILD STARTED Nov 7, 2026, 08:56 CST pipeline check** (BUILD-START
RULE: third consecutive check naming FL-261 — 04:56 blocked by the
FL-219 build, 06:56 blocked by molres V7 staging; both blockers now
closed, so the build starts this run).

Design frozen on FL-261's master-flush-list line (Nov 7, 2026):
shells r in {8,10,12} x dx in {0.30,0.20,0.15}; ANCHOR GATE dx=0.30
excess fractions r=8 0.5636 / r=10 0.4074 within +-0.01 else VOID
(BUILD); grammar CONVERGES / PERSISTS / MIXED/VOID frozen there.

## Built this run
- `fl261_analyze.py` — multi-shell/multi-dx excess-fraction analyzer
  built on the parent's validated readout (`p32f_analyze.py`,
  copied byte-identical; shell_spectra / excess_fraction reused
  verbatim — no readout change). Spread(dx) = max-min excess
  fraction across the three shells; grammar per the frozen line.
- `fl261_selftest.py` — **4/4 PASS** (CONVERGES / PERSISTS /
  VOID-anchor / MIXED branches all fire correctly).

## BUILD COMPLETED — Nov 7, 2026 (build worker, Skyler's build-queue order). Status: READY.

### CORRECTION RECORDED — anchor-gate observable (build defect found and fixed)
The design line (and this file's header) named the anchor values
0.5636 / 0.4074 as "excess fractions". On the genuine staged
FL-012 data those numbers are the SOURCE (raw) band fractions —
mechanical proof on the staged files: raw source fractions =
[0.5636, 0.4074, 0.1990]; excess fractions = [0.5211, 0.3722,
0.1767] = VB-R36's printed excess line; control raw =
[0.9588, 0.9585, 0.9577]; separation ratio 0.05994 (record
exact). As first built, the analyzer compared EXCESS fractions
to 0.5636/0.4074 and printed VOID (BUILD) on the genuine data —
a build defect in the observable choice, caught before any run.
FIX: the anchor gate compares the dx=0.30 SOURCE band fractions
to the unchanged frozen values 0.5636 / 0.4074 at the unchanged
+-0.01 tolerance; the spread/grammar still runs on excess
fractions (the frozen grammar's quantity). A descriptive
staging witness prints staged excess vs VB-R36's printed
excess line (max |diff| = 0.0000 on the staged files). No bar,
tolerance, or frozen value was moved — the correction is which
printed FL-012 quantity the frozen numbers name, and the data
answers it unambiguously.

### Step (a) — dx=0.15 memory preflight: DONE
Driver grid n = round(2L/dx)+1; dx=0.15, L=15 -> n=201
(8,120,601 points; one float64 grid = 61.96 MiB). Integrator
workspace (code-counted at n=151): NB stages = 425 full grids
~ 27.6 GB at n=201; state 28 grids ~ 1.73 GiB; per-step
copies ~ 3.47 GiB; step diagnostics temporaries >~ 9.5 GB at
n=201 (scaled from the n=151 measurement). EVOLUTION PEAK
~ 33-42 GB > Kaggle-class RAM (~30 GB). Empirical (local,
payload staged in preflight/, results PREFLIGHT-RESULTS.txt):
ctrl20 (dx=0.20, T=0) build completed, E = 336.7931, then
SIGKILL in post-self-check diagnostics at peak RSS 6.01 GB
(the parent package's documented 151^3 pattern — diagnostics
temporaries, not the build); src15 and ctrl15 (dx=0.15) were
killed at ~6.01 GB RSS within ~20 s during the BUILD itself,
before any t=0 print (this VM's effective ceiling ~6.01 GB).
DETERMINATION (the design delegates the finest feasible rung
set to this preflight): feasible ladder = {0.30, 0.20};
dx=0.15 EVOLUTION is infeasible with the validated driver on
Kaggle-class memory; dx=0.15 BUILD-ONLY gates (est. peak
8-11 GB) remain feasible and run in-kernel; the dx=0.15 run
cells are feasibility-gated in-kernel against the kernel's
actual RAM (GATE-cell computation, fail-closed).

### Step (b) — leg staging: DONE
The three finished FL-012 legs were staged as the private
dataset **skykerkrieger/fl261-inputs** BEFORE any kernel push
(the molres lesson): p32_series_d6_dx030.npz (1,437,229 B),
p32_series_d6_dx020.npz (2,154,029 B), p32_series_d0_dx030.npz
(1,437,229 B); CreateDataset status Ok (staging/stage_state.json;
staging/stage_dataset.py). Local copies in inputs/, all
complete=True.

### Step (c) — notebook assembly + smoke: DONE
`fl261-shell-convergence.ipynb` (157,841 B) built by
make_notebook.py on the parent pattern: sha256-asserted payload
staging (driver + modules from the parent package, hashes
verified identical to the parent record), GATE cell = parent's
three gates verbatim + ctrl20 gate (E in [336.19, 337.39] —
parent cross-resolution construction; preflight measured
336.7931, inside) + dx=0.15 build gates (src15 E in
[677.77, 678.97], sep 0.60 +- 0.01, amp 1.5753 +- 0.02; ctrl15
E in [336.19, 337.39]; Phi_bnd = 0 throughout) + the dx=0.15
feasibility computation; run cells: ctrl20 (new), src15/ctrl15
(feasibility-gated, subprocess driver so an OOM lands as exit
137 / incomplete leg, never a false complete); analyzer cell
runs fl261_analyze.py on all six series paths.
Smoke (local, /tmp/fl261smoke): staging cell staged all six
payload files sha256 OK; GATE cell against a stub driver —
ALL SIX GATES PASS, feasibility printed peak 39.6 GiB ->
INFEASIBLE on 7.7 GiB (correct behaviour); analyze cell on the
staged real legs — anchor PASS, witness max |diff| 0.0000,
grammar correctly withheld (dx=0.20 control leg not yet run).
Analyzer selftest: **5/5 PASS** (CONVERGES / PERSISTS /
VOID-anchor / MIXED / feasible-ladder-2-rung branches).
Resume predicate note: the GATE cell's resume check keys on a
t3shed CHECKPOINT file, not series files — the staged inputs
are series files and the new legs' gates must run on the first
FL-261 session; parent resume semantics preserved for true
resume sessions.

READY for launch by the two-hourly check (attach the
fl261-inputs dataset). No kernel was pushed by this build.

## Superseded build plan (kept for the record)
1. Memory preflight for the dx=0.15 legs (L=15 at dx=0.15 ->
   201^3-class grid per the driver's L/dx sizing; the parent
   package's dx=0.20 diagnostics SIGKILL on this VM is the warning —
   the dx=0.15 gate/build legs are enforced fail-closed in-kernel,
   molres precedent). Record the feasible rung set here.
2. Leg set: source+control at dx=0.20 and dx=0.15 (dx=0.30 legs are
   FL-012's judged run — their series files must be staged from the
   V5 kernel output as a dataset, BEFORE any new version push on
   that kernel lineage, per the Nov 7 molres staging lesson).
3. Notebook assembly on the p32-followup pattern (checkpointed
   driver byte-identical), smoke, QC pass -> READY.

ESTIMATE (unchanged from the flush line): build ~1 h total
(analyzer portion landed this run); run ~2.5-3 h per full ladder
leg set on Kaggle across resume rounds.

## Launch record

- **V1 PUSHED Nov 7, 2026 (~11:04 CST, kaggle-overnight-advance check)** via the Kaggle API (`kernels/push`, payload `push_fl261.json` built by this check from the READY notebook): new kernel **skykerkrieger/fl-261-shell-convergence-diagnostic** (kernelId 143269835; Kaggle slugified the requested slug), versionNumber 1, invalidDatasetSources [] — datasets run9conv-wheels-cp313 + fl261-inputs attached, packagemanager kernel source as in the parent pattern. API kernels/status: running.
- Own-log verification (staging sha256, dataset inputs copied, GATE lines, dx=0.15 feasibility computation, first leg) OWED — browser verification dispatched this check; recorded LAUNCHED/RUNNING per API status with log verification outstanding until the own-log read lands.

## V1 harvest — GATE FAIL (Nov 7, 2026, 11:11 CST own-log read, kaggle-overnight-advance check)

V1 (kernelId 143269835) FINISHED in 428.0s, Output 5.24 MB. Staging: all six payload files sha256 OK; the three fl261-inputs series files copied. DX15 FEASIBILITY printed as designed: estimated evolution peak 39.6 GiB vs kernel RAM 31.3 GiB -> INFEASIBLE (dx=0.15 evolution legs correctly withheld). Build gates: source dx=0.30 PASS (E=678.3701, sep 0.6), source dx=0.20 PASS (E=678.3751, sep printed 0.4 — no sep bar at this rung), control dx=0.30 PASS (E=336.7905), control dx=0.20 PASS (E=336.7931), control dx=0.15 build-only PASS (E=336.7936). **source dx=0.15 build-only: FAIL — E=678.3759 PASS and max|phi|=1.5753 PASS, but sep printed 0.3 vs the frozen bar 0.6 +- 0.01.** Overall: "GATE: FAIL - main run cells will not execute"; ctrl20/src15/ctrl15 all SKIPPED. Analyzer on the staged legs: anchor gate PASS; staging witness max |diff| = 0.0000 vs FL-012's excess line; dx=0.30 excess fractions 0.5211/0.3722/0.1767, spread 0.3444 (descriptive only); "feasible ladder incomplete - no grammar word issued". **No verdict on the shell-convergence question.**

TRIAGE (instrument -> data order): the t=0 tracked sep reads 2*dx in this family — 0.6 at dx=0.30, 0.4 at dx=0.20, 0.3 at dx=0.15 (peaks at z=+-dx) — in gates that otherwise PASS on E and amplitude at every rung. The src15 sep bar (0.60 +- 0.01, carried from the dx=0.30 parent gate) is therefore mechanically unsatisfiable at dx=0.15: a gate-pricing defect in the build, not a physics result and not a data failure. Per the FL-221 gate-integrity precedent, re-pricing that bar is a successor registration / Skyler ruling — NOT a silent fix and NOT a blind relaunch. Disposition recorded on FL-261's flush-list line and in the loose-ends register.

## V2 build + launch — Nov 16, 2026 (BUILD SURGE)

- **Built:** `make_notebook.py` (V1 kept as `make_notebook.py.v1.bak`) re-prices ONLY the source build-gate sep bars per the frozen multi-path amendment Arm A (`DESIGN-fl261-multipath-amendment-2026-11-10.md`): sep = 2·dx ± 0.01 → 0.60 (dx=0.30, unchanged) / 0.40 (dx=0.20, new bar) / 0.30 (dx=0.15 build-only, was 0.60). Cell diff V1→V2 confirms nothing else moved: payload, run legs, analyzer, anchor gate (0.5636 / 0.4074 ± 0.01 or VOID), E/amp/Phi_bnd bars and grammar verbatim. Notebook 158,857 B.
- **Smoke (local, light):** selftest 5/5 PASS; all code cells compile; analyzer on staged legs — anchor PASS, witness max |diff| 0.0000, grammar withheld (ctrl20 not yet run).
- **PUSHED Nov 16, 2026 (~11:55 CST)** as **version 2** of kernel **skykerkrieger/fl-261-shell-convergence-diagnostic** (kernelId 143269835) via `kernels/push`, payload `push_fl261_v2.json` (real slug, `newTitle` dropped per the p48s V2 precedent): versionNumber 2, invalidDatasetSources [] — datasets run9conv-wheels-cp313 + fl261-inputs (verified Ready, id 13162106) attached, Internet OFF. Slot SLOT-main1-FL261 claimed before the push.
- **Verification: LAUNCHED-UNVERIFIED.** API `kernels/status` reported running, but the `kernels/output` own log stayed empty through ~15 min of polling, so no GATE PASS + PROGRESS lines can be quoted. Own-log verification (six GATE PASS lines with sep 0.6/0.4/0.3, DX15 INFEASIBLE print, first `PROGRESS fl261 ctrl20`) is handed to the 30-min checker. Full record: `hidden_files/surge-status/fl261-v2.md` in the goal workspace.

## V2 harvest — TIMEOUT AT THE 12 h CAP, NO VERDICT (Nov 17, 2026, 00:06 CST check)

V2 (pushed Nov 16, 2026 ~11:55 CST, LAUNCHED-UNVERIFIED at handoff) is
**VERIFIED + HARVESTED** this check from its own log (Kaggle API
kernels/output, full log 8,132 clean chars; kernels/status =
"cancelAcknowledged" — the 12 h cap cancel):

- Staging: all payload files sha256 OK. DX15 FEASIBILITY printed as
  designed: peak 39.6 GiB vs kernel RAM 31.3 GiB -> INFEASIBLE.
- **GATE: PASS — all six build gates** (source dx=0.30 E=678.3701
  sep=0.6; source dx=0.20 E=678.3751 sep=0.4; control dx=0.30
  E=336.7905; control dx=0.20 E=336.7931; source dx=0.15 build-only
  E=678.3759 sep=0.3; control dx=0.15 build-only E=336.7936). The
  Arm A re-priced sep bars (0.6/0.4/0.3) all PASS in-kernel — the
  LAUNCHED-UNVERIFIED debt is discharged: GATE PASS + first PROGRESS
  both stand in V2's own log.
- Run: only the ctrl20 leg was new (dx=0.30 legs + dx=0.20 source
  series were staged complete from FL-012). PROGRESS ctrl20
  t=0.0 -> 45.0/120; driver elapsed at the t=45.0 print = 40,683 s
  (~45.2 s/step, 900 steps). The kernel was canceled at the cap with
  the leg at **checkpoint step 925/2400 (t=46.25)**.
- **No FINAL, no analyzer run, NO grammar word.** The shell-
  convergence question (VB-R36) is untouched by this run; FL-012's
  UNCLEAR stands unaltered. This is a TIMEOUT (INCOMPLETE), not a
  verdict — the item stays open, verdict owed on the completed ladder.
- Harvest: `research/sttaz-v2/harvest-fl261-v2-2026-11-17/`
  (kernel-log.txt; tc_fl261_ctrl20_output.txt, 7,468 B, sha256
  ff5855e9...; checkpoint npz 772,046,262 B, sha256 117a5f09...,
  verified FROM THE FILE: step=925, dsep=0.0, dx=0.2, T=120.0,
  L=15.0, PhiShell/Probe 926 samples).
- ESTIMATE MISS (recorded, not hidden): the frozen run estimate
  (~2.5–3 h per full ladder) missed by ~10x — the single ctrl20 leg
  alone projects ~30.2 h at the measured 45.2 s/step. Remaining
  ctrl20 after step 925: 1,475 steps ≈ 18.5 h ≈ 2 further sessions.
  Successor sessions must be estimated from this measured pace.
- TRIAGE: instrument ran exactly as designed (gates, checkpointing
  every 25 steps, fail-closed dx=0.15); the failure is purely the
  session-length vs leg-length mismatch — the molres-class resume
  pattern applies. Do NOT relaunch fresh; resume from step 925.

## V3/V4 resume attempts — STAGING FAILURES, NO PHYSICS RAN (Nov 17, 2026, 00:06 CST check)

- **Dataset staged:** the harvested V2 checkpoint was uploaded as the
  private dataset `skykerkrieger/fl261-v2-resume` (id 13415060;
  CreateDataset status Ok; totalBytes 772,046,262 verified exact
  against the harvested file). Upload was streamed (curl -T through
  the RPC flow) because the rw helper's PUTRAW loads the file into
  memory and host MemAvailable is ~0.5 GB. Staging record:
  `staging-v3/` (upload_resume.py, resumable via upload_state.json).
- **V3 (versionNumber 3, pushed ~00:19 CST): FAILED in ~17 s.** Own
  log: payload staging sha256 OK, then the added resume-staging cell
  asserted — "resume checkpoint not found in
  /kaggle/input/fl261-v2-resume" (hard-coded mount path). No other
  cell ran; no gate, no leg. Kernel status: error.
- **V4 (versionNumber 4): FAILED the same way, and its diagnostic
  print is the real evidence:** `input mounts: ['notebooks']` — NO
  dataset was mounted at all (fl261-inputs and run9conv-wheels-cp313
  also absent), and the payload cell printed none of its V2
  "dataset input copied" lines. ROOT CAUSE (this check's own build
  error, recorded plainly): the V3 push payload — built by this
  check — carried `datasetDataSources` as a STRINGIFIED list
  ("['skykerkrieger/...', ...]") instead of a JSON list; Kaggle's
  push accepted it (invalidDatasetSources []) and attached nothing.
  V4 inherited the same payload. The frozen package cells, bars and
  grammar were never touched; both failures are staging-only.
- **V5 (versionNumber 5, pushed ~00:36 CST): LAUNCHED-UNVERIFIED.**
  Payload corrected: datasetDataSources is a real JSON list
  [run9conv-wheels-cp313, fl261-inputs, fl261-v2-resume]; notebook =
  V4's (recursive-search staging cell; the true mount root per V2's
  own log is /kaggle/input/datasets/skykerkrieger/<slug>/). API
  status running; own log 0 chars at ~3 min — the running-kernel API
  pattern on this account (V2 read 0 chars for hours, then flushed
  complete). Own-log verification OWED to the next check, exact lines:
  "dataset input copied" x3 (payload cell), "RESUME STAGED: step=925
  dsep=0.0 dx=0.2 T=120.0", "RESUME: checkpoint identity verified",
  "GATE: resume session (a t3shed checkpoint is present)", driver
  resume print + first "PROGRESS fl261 ctrl20" at t >= 46.25. If V5
  instead errors at the staging assert, the mount question reopens —
  do not push a V6 without reading V5's own log first.
- Expected V5 course at the measured 45.2 s/step: ~955 steps in the
  12 h cap -> ctrl20 reaches ~step 1880/2400; one further resume
  (V6, from V5's harvested checkpoint) finishes the leg (~6.5 h),
  then the analyzer judges the {0.30, 0.20} ladder in that session.

## V5 harvest — VERIFIED, TIMEOUT AT THE 12 h CAP, NO VERDICT (Nov 17, 2026, 12:36 CST check)

V5 (pushed Nov 17, 2026 ~00:36 CST, LAUNCHED-UNVERIFIED) is **VERIFIED +
HARVESTED** this check from its own log + output files (kernels/status =
"cancelAcknowledged" — the 12 h cap cancel; full log 3,443 clean chars):

- **All owed verification lines stand in V5's own log:** payload staging
  sha256 OK; "dataset input copied" x3 (fl261-inputs) + the resume
  checkpoint copy; "RESUME STAGED: step=925 dsep=0.0 dx=0.2 T=120.0";
  "RESUME: checkpoint identity verified (step 925, ctrl dx=0.20)";
  "GATE: resume session (a t3shed checkpoint is present)"; DX15
  FEASIBILITY INFEASIBLE as designed; first PROGRESS ctrl20 t=47.5
  (>= 46.25 as owed). The LAUNCHED-UNVERIFIED debt is discharged.
- Run: ctrl20 resumed at step 925 and reached **checkpoint step
  1875/2400 (t=93.75)** — driver output file's last diagnostic t=92.5,
  elapsed 41,131 s, then "checkpoint step 1875/2400 saved" is its final
  line before the cap cancel. Kernel-log PROGRESS flushed to t=90.0.
  Measured V5 pace: 950 steps in ~41,131 s driver-elapsed ≈ 43.3 s/step.
- **No FINAL, no analyzer run, NO grammar word.** TIMEOUT (INCOMPLETE),
  not a verdict — VB-10 still owed; FL-012's UNCLEAR stands unaltered.
- Harvest: `research/sttaz-v2/harvest-fl261-v5-2026-11-17/` (kernel-log.txt
  sha256 ad34570f...; tc_fl261_ctrl20_output.txt 8,008 B sha256
  c5418076...; checkpoint npz 772,889,862 B, sha256
  6a30793eecbbfba3f7d3284bbea3246585a99bdaab564c460d64ae4891c4fa4f,
  **verified FROM THE FILE: step=1875, dsep=0.0, dx=0.2, T=120.0,
  L=15.0, NSamp=1876**).
- Remaining ctrl20: 525 steps ≈ 6.3 h at the measured pace — one
  finishing session, then the analyzer judges the {0.30, 0.20} ladder
  in that same session.

## V6 — STAGING ASSERT FAILURE, NO PHYSICS RAN (Nov 17, 2026, 12:36 CST check)

- Dataset staged: the harvested V5 checkpoint was uploaded as the
  private dataset `skykerkrieger/fl261-v5-resume` (CreateDataset status
  Ok; streamed curl -T PUT, 772,889,862 B; staging record `staging-v6/`).
- **V6 (versionNumber 6, pushed ~13:09 CST): FAILED in ~2 min.** Own log:
  staging sha256 OK, all datasets mounted (fl261-v5-resume present),
  "RESUME STAGED: step=1875 dsep=0.0 dx=0.2 T=120.0" — then the
  resume-staging cell's identity assert fired: it hard-codes
  `step == 925` (written for the V5 resume) and the V5 checkpoint is
  step 1875. Kernel status: error. No gate, no leg ran.
- TRIAGE: a staging-cell defect in this check's own resume chain — the
  assert's expected step was never parameterised when the notebook was
  reused for the next resume round. Frozen bars, grammar, analyzer and
  driver were never touched.

## V7 — FINISHING RESUME LAUNCHED-UNVERIFIED (Nov 17, 2026, 12:36 CST check)

- **Built:** `fl261-shell-convergence-v6.ipynb` = the V6 notebook with
  EXACTLY two lines changed (JSON diff verified, 2 lines only): the
  staging assert `step == 925` -> `step == 1875` and its companion
  print "(step 925, ...)" -> "(step 1875, ...)". Payload
  `push_fl261_v7.json` (datasets run9conv-wheels-cp313 + fl261-inputs +
  fl261-v5-resume as a real JSON list).
- **PUSHED Nov 17, 2026 (~13:16 CST)** as **version 7** of kernel
  skykerkrieger/fl-261-shell-convergence-diagnostic (kernelId
  143269835): invalidDatasetSources []. API status: running.
- **Verification: LAUNCHED-UNVERIFIED.** Own log read 0 chars across
  ~10 min of polling (the running-kernel API pattern on this account —
  V2/V5 read 0 for hours, then flushed complete; V6's error flushed
  only because that kernel ended). Owed to the next check, exact lines:
  "RESUME STAGED: step=1875", "RESUME: checkpoint identity verified
  (step 1875, ctrl dx=0.20)", "GATE: resume session", first
  "PROGRESS fl261 ctrl20" at t >= 95.0. If V7 instead errors, read its
  own log before any V8.
- Expected course at 43.3 s/step: 525 steps ≈ 6.3 h, then the analyzer
  runs in-session and VB-10 is judged in the harvest run.

## V7 harvest — COMPLETE + JUDGED: PERSISTS (Nov 17, 2026, 20:06 CST check)

V7 (pushed Nov 17, 2026 ~13:16 CST, LAUNCHED-UNVERIFIED) is **VERIFIED +
HARVESTED + JUDGED** this check from its own log + output files
(kernels/status = "complete", failureMessage empty; full log 8,989 raw
chars):

- **All owed verification lines stand in V7's own log:** "RESUME STAGED:
  step=1875 dsep=0.0 dx=0.2 T=120.0"; "RESUME: checkpoint identity verified
  (step 1875, ctrl dx=0.20)"; "GATE: resume session"; DX15 FEASIBILITY
  INFEASIBLE as designed; first PROGRESS ctrl20 t=95.0 (>= 95.0 as owed).
  The LAUNCHED-UNVERIFIED debt is discharged.
- Run: ctrl20 resumed at step 1875, reached step 2400/2400 — FINAL
  t=120.0 Q=364.12 E=336.507, Phi_bnd=-0.000180, E_m=321.751; "P32 SERIES
  written: samples=2401 complete=True"; driver exit code 0. src15/ctrl15
  SKIPPED as infeasible (recorded as not run, not failed, as designed).
- Analyzer ran in-session and the frozen grammar issued its word:
  dx=0.30 excess fractions r=8 0.5211 / r=10 0.3722 / r=12 0.1767, spread
  0.3444; dx=0.20 excess fractions r=8 0.5204 / r=10 0.3703 / r=12 0.1758,
  spread 0.3446; anchor gate PASS (source fractions 0.5636 / 0.4074 exact);
  staging witness max |diff| 0.0000. **FL-261 VERDICT: PERSISTS — finest-dx
  spread 0.3446 > 0.10; radial dependence is physics in the model.**
- Independent confirmation (verdicts-only-from-real-files rule): the
  harvested ctrl20 series file (2,154,029 B, sha256 1b8d8446...) was
  downloaded in full (Content-Length verified after two truncated
  urllib attempts; curl completed it) and the frozen analyzer was re-run
  locally on the staged dx=0.30 legs + staged src20 + harvested ctrl20 —
  it reproduces the in-kernel verdict and every printed number exactly.
  t=0 cross-check: the ctrl leg's t=0 line (V5 driver output, same
  checkpoint chain) prints E=336.793, matching the gate value 336.7931.
- Harvest: `research/sttaz-v2/harvest-fl261-v7-2026-11-17/` (kernel-log.txt
  sha256 c0adcac2...; tc_fl261_ctrl20_output.txt 5,343 B sha256
  78213fff...; p32_series_d0_dx020.npz complete=True).
- Per the frozen grammar's PERSISTS branch: the deliverable is the radial
  excess profile itself (r=8 0.5204 / r=10 0.3703 / r=12 0.1758 at dx=0.20),
  and FL-012's single-shell claim grammar is retired. FL-012's UNCLEAR
  (VB-R36) stands unaltered — this item judged the instrument question
  only, never the shed claim itself. FL-261 is COMPLETE.
