# BUILD — FL-342: GAMMA SUCCESSOR READOUT (PHYSICS)

**Design:** `~/workspace/research/sttaz-v2/DESIGN-fl342-gamma-successor-readout-2026-11-13.md`
(FROZEN Nov 13, 2026; QC PASS on its face, design §6).
Design sha256: 824a0840fead63c73b0891cb10a23dfd654190f9a172a048607d2a86c94447bc
**Commissioned:** Skyler, Nov 13, 2026 voice call (successor readout
for FL-316 / VB-R93; FL-294 is NOT re-judged under any outcome).
**Venue:** LOCAL home lane, light. Freeze (unchanged): m = 1, λ = 1,
γ(field) = 0.5; no new background, no dial changed.
**BUILD STARTED: Fri Nov 13, 2026, 18:09 CST** (this record).
This start completes **Stage L0 only** (design §3.3). No V1–V4 real
read has been run, no L1–L3 licence case has been run, no bars have
been priced, and nothing has been judged. Bars remain **UNPRICED**
under FL-128 until the §4.3 pricing stage-gate discharges
(`fl342-build/bars.json` does not exist).

## Package (as of this record)

`~/workspace/research/sttaz-v2/fl342-build/`:

- `BUILD-FL342.md` — this record.
- `fl342_l0.py` — Stage L0 script only (provenance / bias closure).
  It imports FL-316's `fit_gamma` read-only and unmodified from
  `fl316-build/fl316_metric.py` (sha256
  45c39dbfba3a82ffd11b60ad7f408ef2e462fb3b9ca54449b907aa0ab3a8bbe3);
  FL-316's build was not modified.
- `ckpt/l0.json` — L0 checkpoint (atomic tmp+rename), written by
  the run below.

## Consumed assets (provenance, design §3.1 / §3.3)

- `fl316-build/profiles_exc.npz` — sha256
  7bcf220b9fede91092a43c34e41fdae5212569fd871777dc87ca334456367f35;
  arrays r / A_exc / B_exc / D on the 20001-point grid, plus
  ν∞ = 0.011151178729508182 (matches FL-316's filed main
  normalisation ν∞ = +0.01115118).
- FL-316 carried-gate records on disk (hashes recorded here per
  design §3.1; the gates themselves are carried, not re-judged):
  `ckpt/gate.json` sha256 c3fbfdfe4df5e7852b5581eb3041e580dd7a9fb4b6759c27bc2fb252064f6d99;
  `ckpt/controls.json` sha256 f6a89c2fa2fb9fa22aefcc96c8f09c114452723cf3d609a8b7c010c5fa4c40d0;
  `ckpt/read.json` sha256 a100e84fb44d9f85d5e3a5b12a5f2f56a89515b2de66b3af40ef8de20469734c;
  `ckpt/linearise.json` sha256 9553dd140373129ee696d2eb3dd4caf2f1ee741440fc9bca11105babaadf11e6;
  `ckpt/judge.json` sha256 c7d08b0b6f134c5ead3b77da2248fba64780935a065af8fa57b03f8dee1ebc6c.

## Stage L0 — provenance / bias closure (design §3.3) — RUN Nov 13, 2026

**Method.** FL-316's frozen linear estimator exactly as filed
(C-FIT-1: least squares in x = 1/r over the frozen window
W0 = [15, 25], n = 5001 points; A_exc ≈ 1 − 2M_exc·x,
B_exc ≈ 1 + c_B·x, γ_exc := c_B/(2M_exc)), applied to
(a) FL-316's real archived profiles in `profiles_exc.npz`, and
(b) the exact synthetic curve B = (1 − 2M₀x)⁻¹, A = 1 − 2M₀x on
the same radial grid, with the design-frozen M₀ = 0.441225.
Run single-threaded with the programme venv
(`~/workspace/research/sttaz-v2/venv/bin/python`, Python 3.12.3;
OMP/OPENBLAS/MKL/NUMEXPR thread counts all set to 1) — light
memory, no large copies, ~3 s wall.

**Criterion (design §3.3 L0, frozen).** (a) the real profiles must
reproduce FL-316's filed γ_exc = 1.04957117 at print precision
(FL-316's read stage printed γ with %.8f); (b) the synthetic exact
curve must return c_B within 2×10⁻³ of the §1 series prediction
0.92598 and γ within 2×10⁻³ of the 1.04957117-class value.

**Results.**

| Check | Reproduced | Target | Difference | Result |
|---|---|---|---|---|
| (a) real γ_exc | 1.049571166094194 (print: 1.04957117) | 1.04957117 | 0.0 vs FL-316's filed `read.json` γ (exact, all printed digits and full float) | **PASS** |
| (a) real c_B | 0.9260814555742902 | FL-316 filed 0.9260814555742902 | 0.0 | matches filed record |
| (a) real M_exc | 0.44117134954295173 | FL-316 filed 0.44117134954295173 | 0.0 | matches filed record |
| (b) synthetic c_B | 0.926081111730609 | 0.92598 (series) | 1.011×10⁻⁴ (tol 2×10⁻³) | **PASS** |
| (b) synthetic γ | 1.04944315454769 | 1.04957117 class | 1.280×10⁻⁴ (tol 2×10⁻³) | **PASS** |
| (b) synthetic M_exc | 0.441225000000000 (exact recovery of M₀) | 0.441225 | 0.0 | — |

Real-fit residuals reproduced: RMS A = 8.630102635571037×10⁻⁷,
RMS B = 3.4101148375935506×10⁻⁴, n = 5001 — identical to FL-316's
filed main fit.

**L0 VERDICT (machinery provenance only): PASS.** The consumed
archive is FL-316's data (FL-146 cross-check satisfied for this
stage), and the bias-closure arithmetic on the face of the design
(§1) reproduces from the exact curve itself. This is a provenance
check on FL-316's record, **not** a read under FL-342 and not a
γ verdict of any kind (design §4.3).

## What remains (not started)

1. **Licence L1–L3** (design §3.3), per variant V1–V4: L1 exact
   γ = 1 recovery ≤ 0.005; L2 γ_t ∈ {0.90, 1.10} recovery ≤ 0.01;
   L3 m-drift contamination recovered or fail-closed per variant.
   Plus each variant's Gate A1 flat-control floor test (§3.1).
   The four variant routes themselves still need to be built
   (`fl342_readout.py`, modes gate | licence | price | read |
   judge, per design §7) — print-before-read, before the read
   stage is unlocked.
2. **Bars pricing (§4.2 / §4.3 stage-gate):** per-variant floor_V
   = max(window-shift, decimation, ν∞-normalisation, licence-
   recovery) measured on synthetic/partner data only, locked in
   `fl342-build/bars.json` with the consumed profiles hash; the
   read stage must refuse to run without that file and hash match.
3. **Real read of V1–V4** on the archived profiles (only after
   1–2 discharge), then judging under the §5 grammar in the same
   run that harvests, and the results record
   `RESULTS-fl342-gamma-successor-readout-<run date>.md`.

**Estimates (labelled, carried from the design §7):** build
~2–3 h total (L0 consumed minutes of that); run ~30 min.

*BUILD-FL342.md written Nov 13, 2026, at build start; L0 run the
same evening. FAILs and exclusions, if any later stage produces
them, are recorded verbatim here and never erased.*

## Licence + read + judge — RUN Nov 13, 2026 (18:36 CST check)

`fl342_readout.py` built (modes gate | licence | read | judge).
Construction fact recorded BEFORE the licence/read ran (design §8
A1-class, bars unchanged): V4 prices a γ only if both fitted
parameters are strictly interior to their frozen bounds — on flat
data its fit pins M and γ at their lower bounds (rms_B = 5.2×10⁻³),
which is its Gate A1 floor-test failure mode. Gate mode: PASS
(carried A0/controls + ν∞ header re-verify). Licence: V1/V2/V4
LICENSED; **V3 NOT LICENSED** (L1 err 0.030156 > 0.005; L2 errs
0.025757/0.034865 > 0.01; L3 unrecovered, no gate). Bars priced
into `bars.json` (V1 floor 0.006925/band 0.03463; V2 0.014172/
0.07086; V4 2.08×10⁻⁷/0.01000). Read: V1 γ = 1.000122 AGREES;
V2 γ = 0.997861 AGREES; V4 γ = 1.000002 AGREES; mutual consistency
PASS. **HEADLINE: SUCCESSOR READ ADOPTED — SINGLE MECHANISM
(KINEMATIC ONLY)** — filed as VB-R100. Full record:
`RESULTS-fl342-gamma-successor-readout-2026-11-13.md`.
