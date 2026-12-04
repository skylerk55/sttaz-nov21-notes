# RESULTS — FL-319: Clocks Down the Curvature (PHYSICS)

Run Nov 16, 2026, home lane, under the frozen design
`DESIGN-fl319-clocks-down-the-curvature-2026-11-16.md` (frozen before
the run; no bar moved). Judged from the run's own files only
(`fl319-build/fl319_numbers.json`, logs `fl319_gate.log` /
`fl319_run.log`), per the FL-146 rule. Runner:
`fl319-build/fl319_domega.py` (FL-306's machinery generalised to two
profiles in a new file; `fl306_domega.py` and `branch_scan.py`
unmodified). Filed as **VB-R107**.

## VERDICT (design §6 grammar, first match in the frozen order)

**TICK PROFILE DOES NOT TRACK THE SPACE CURVE — MAP RESULT, THIS
FREEZE**

Riders: main arm θ=0 — DOES NOT TRACK — SHAPE BREAK, β = 0.55739 ±
1.92×10⁻⁵; main arm θ=π — DOES NOT TRACK — SHAPE BREAK, β = 0.55148
± 7.05×10⁻⁵ (direction in both arms: TICKS FALL FASTER THAN THE
BEND, β < 0.95). Scaling shape (S1) — DOES NOT TRACK — SHAPE BREAK,
β = 0.52747 ± 4.19×10⁻⁵ (priced: σ_β ≤ 0.01). Scaling (S2) — DOES
NOT DEEPEN (0 of 5 matched stations in both arms). No arm is
BACK-REACTION LIMITED; no station was excluded anywhere.

**§1 fence, verbatim from the design:** this is a MAP /
confrontation result inside the frozen model — a statement that the
model's tick curve and its space curve are different curves at
first order. It is NOT a time-dilation result, NOT an
emergent-gravity result, and it makes no claim about physical
clocks. FL-306's verdict (VB-R86) is not re-judged; FL-294's γ
(VB-R93/VB-R100) is untouched.

## Gates (all before any judged read)

- **G0 (both sources): PASS.** ω=0.85 regen: diffs ≤ 3.0×10⁻⁵
  against the FL-304 record. ω=0.80 regen: f0 = 1.0564, E =
  997.9093, Q = 1172.3411, R_rms = 4.6875; diffs ≤ 4.7×10⁻⁴.
  S1 dependency: FL-304 S1 passed at both rungs (VB-R82).
- **G1 tail identity (both sources): PASS.** Main: κ_fit = 0.526750
  vs frozen 0.526783, A_t = 18.8890, rel. residual 2.98×10⁻⁴.
  Scaling: κ_fit = 0.599697 vs frozen 0.600000, A_t = 120.7458,
  rel. residual 3.15×10⁻³.
- **G-S stationarity (main): PASS** — max |s(t)−s(0)| = 0.0 (arm +)
  / 8.6×10⁻⁵⁰ (arm −), bar 1×10⁻¹⁰. Scaling pair printed
  descriptively per construction fact C319-1: raw mixed-pair s
  variation over the beat = 0.2559 (no common rotating frame; the
  judged scaling read is the beat-averaged density channel).
- **R1a calibration: PASS** — the generalised two-profile code at
  source = probe = ω 0.85 reproduced FL-306's certified table at
  all 10 (d, arm) points inside max(10×floor₃₀₆, 0.005×|δω₃₀₆|)
  (e.g. d=12: −6.955993×10⁻⁴ vs −6.9560×10⁻⁴; +3.893148×10⁻⁴ vs
  +3.8931×10⁻⁴).
- **R1b anchor: PASS** — (main, d=12) computed first and last in
  the session: bit-identical both arms (drift 0.0; bars
  1.22×10⁻⁶ / 1.01×10⁻⁶).
- **D0 nulls: PASS.** (i) Construction null exactly 0.0 at all 8
  (source, station, arm) controls (bar ≤ 1×10⁻¹²). (ii) Far null,
  main source at d=40: δω = ∓8.30×10⁻¹¹, bar max(5×floor, 1×10⁻⁴)
  = 1×10⁻⁴.

## Bar D1 — detection (all certified, none strained)

Main source (ω_s = 0.85, probe ω_p = 0.85), δω (floor):

| d | arm + | arm − | density-only (avg) |
|---|---|---|---|
| 8 | −1.308497×10⁻² (1.21×10⁻⁶) | −3.443618×10⁻³ (1.19×10⁻⁶) | −8.264296×10⁻³ |
| 10 | −3.075691×10⁻³ (6.16×10⁻⁷) | +5.277865×10⁻⁴ (6.09×10⁻⁷) | −1.273952×10⁻³ |
| 12 | −6.955993×10⁻⁴ (2.45×10⁻⁷) | +3.893148×10⁻⁴ (2.01×10⁻⁷) | −1.531422×10⁻⁴ |
| 14 | −1.797651×10⁻⁴ (6.61×10⁻⁸) | +1.457440×10⁻⁴ (6.00×10⁻⁸) | −1.701054×10⁻⁵ |
| 20 | −4.853673×10⁻⁶ (1.72×10⁻⁹) | +4.810829×10⁻⁶ (1.71×10⁻⁹) | −2.142227×10⁻⁸ |

5 of 5 certified in both arms → DETECTED, both arms.

Scaling source (ω_s = 0.80), judged read = beat-averaged density
channel δω_avg (floor), all certified:

| d | δω_avg | floor |
|---|---|---|
| 12.3 | −1.053098×10⁻³ | 2.20×10⁻⁶ |
| 15.4 | −3.295759×10⁻⁵ | 9.84×10⁻⁸ |
| 18.4 | −1.044976×10⁻⁶ | 3.47×10⁻⁹ |
| 21.5 | −2.930598×10⁻⁸ | 1.06×10⁻¹⁰ |
| 30.7 | −5.849470×10⁻¹³ | 3.29×10⁻¹⁵ |

5 of 5 certified → DETECTED.

## R2 — back-reaction (ε = 0.02, frozen)

No station flagged in either source, either arm, or the averaged
read. Largest fraction anywhere: main source d=8, arm +, |δω_back|
/ω_s = 0.01539 (the symmetric pair's swapped read equals the
forward read exactly, as it must — an internal consistency check
the run passes at every main station). Scaling back fractions ≤
0.00127. **No arm is BACK-REACTION LIMITED** — the first-order
pairwise reads are self-consistent across both ladders.

## Bar S1 — shape (frozen measure; normalisation at the nearest station)

- Main arm +: β = 0.55739 ± 1.92×10⁻⁵; shape breaks at d = 10, 12,
  14, 20 (every fitted non-normalisation station; residuals exceed
  3×floor_y by ~10³). **DOES NOT TRACK — SHAPE BREAK.**
- Main arm −: β = 0.55148 ± 7.05×10⁻⁵; breaks at the same four
  stations. **DOES NOT TRACK — SHAPE BREAK.**
- Channel decomposition (descriptive, printed by the frozen
  design): β_cross = 0.6253, β_density = 0.5178 — the density
  channel sits near the s²-scaling value 0.5 (δω ∝ f_n² against
  s ∝ f_n); the cross channel falls slower; the judged totals sit
  between their channels.
- Scaling (averaged): β = 0.52747 ± 4.19×10⁻⁵, breaks at 15.4,
  18.4, 21.5, 30.7. **DOES NOT TRACK — SHAPE BREAK**, priced
  (σ_β = 4.2×10⁻⁵ ≤ 0.01).

Desk expectation check: the design's pre-run desk computation from
FL-306's certified table printed β = 0.557386 / 0.551477 with
breaks expected; the run returned 0.557388 / 0.551478. The freeze
knew the main arm's answer in outline; the run's new content is
the certified pricing, the back-reaction clearance, and the
scaling arm.

## Bar S2 — scaling (matched by ladder index, C319-2 conservative form)

| idx | d_main / d_scal | ratio vs arm + | ratio vs arm − |
|---|---|---|---|
| 0 | 8 / 12.3 | 0.0805 | 0.3058 |
| 1 | 10 / 15.4 | 0.0107 | 0.0624 |
| 2 | 12 / 18.4 | 0.00150 | 0.00268 |
| 3 | 14 / 21.5 | 0.000163 | 0.000201 |
| 4 | 20 / 30.7 | 1.21×10⁻⁷ | 1.22×10⁻⁷ |

Deepening at 0 of 5 matched stations against both arms →
**DOES NOT DEEPEN.** The ~3× larger source (E 997.9 vs 337.6)
produces a SMALLER beat-averaged tick shift at every matched
relative station, by factors growing from ~3–12× at the nearest
pair to ~10⁷ at the farthest. Mechanism, on the record: the
scaling pair is mixed-tone, so under the licensed stationary
construction (C319-1) only the density channel survives
beat-averaging, and that channel decays like the SQUARE of the
source's tail — relative to its own bend profile (β_scaling =
0.527) it falls faster than the main source's total does.

## What this establishes, and what it does not

Establishes (inside the frozen model, first order, this freeze):
the model's tick response to a neighbouring lump is a real,
certified, back-reaction-clean profile — and it is a DIFFERENT
curve from the model's space-bend profile, falling roughly as its
square (β ≈ 0.53–0.56 across three independent reads), with the
mismatch certified at ~10³ times the instrument's noise. A
different-size source does not deepen the averaged tick profile
at matched relative stations. Does NOT establish: anything about
physical time, gravity, or clocks outside the model (§1 fence);
anything at second order; anything about a beat-resolved
(non-averaged) mixed-tone read, which this construction does not
license. Any successor question is a new design for Skyler's
ruling — none is registered by this filing.

## Files

- Design (frozen): `DESIGN-fl319-clocks-down-the-curvature-2026-11-16.md`
- Runner + desk: `fl319-build/fl319_domega.py`, `fl319-build/fl319_desk.py`
- Numbers: `fl319-build/fl319_numbers.json`, `fl319-build/fl319_desk_numbers.json`
- Logs: `fl319-build/fl319_gate.log`, `fl319-build/fl319_run.log`
- Verdict filed: Verdict Box **VB-R107**.
