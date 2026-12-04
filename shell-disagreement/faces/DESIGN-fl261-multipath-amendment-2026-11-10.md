# DESIGN AMENDMENT — FL-261 (PHYSICS, P-32F shell diagnostic): two-arm multi-path re-run of the dx=0.15 source build gate

**Status: AMENDMENT FROZEN Nov 10, 2026, before any arm value in
this amendment was computed.** Authority: Skyler's ruling Nov 10,
2026 on Needs Help Box item 3, under his standing multi-path rule
(Nov 10, 2026): "Any question waiting on me that has multiple
different ways — run ALL the paths and let the math talk back."
The question as recorded (Needs Help Box item 3; `fl261-build/
GATE.md` V1 harvest): V1's source dx=0.15 build-only gate FAILED
on sep — printed **0.3** vs the frozen bar **0.6 ± 0.01** — while
E (= 678.3759) and max|phi| (= 1.5753) PASS, and dx=0.15
*evolution* is separately INFEASIBLE on Kaggle-class RAM
(estimated peak 39.6 GiB vs kernel RAM 31.3 GiB), so no grammar
word on the shell-convergence question exists. Options put to
Skyler: re-price the separation on the 2·dx tracker, or hold the
bar and rebuild the source. **Ruling: BOTH, as two arms. The arms
are reported separately; no merged verdict is issued.**

**No validated driver is modified by either arm.** All arm
computation is desk analysis of the t=0 initial-data construction
(the driver's own superposition prescription, re-implemented in
the arm script from the recorded profile solve; the driver files
are read, never edited). FL-261's frozen grammar (CONVERGES /
PERSISTS / MIXED, anchor gate, spread bar 0.10) is untouched —
this amendment prices only the build-gate sep defect that stopped
V1 before any run leg executed.

## 1. Record facts the arms are built on (verbatim)

- V1 own-log gates (GATE.md harvest, Nov 7, 2026): source dx=0.30
  PASS (E = 678.3701, sep 0.6); source dx=0.20 PASS (E = 678.3751,
  sep printed 0.4 — no sep bar at that rung); control dx=0.30 PASS
  (E = 336.7905); control dx=0.20 PASS (E = 336.7931); control
  dx=0.15 build-only PASS (E = 336.7936); **source dx=0.15
  build-only FAIL — E = 678.3759 PASS, max|phi| = 1.5753 PASS,
  sep printed 0.3 vs bar 0.6 ± 0.01.**
- The t=0 tracked sep in this family reads 2·dx: 0.6 / 0.4 / 0.3
  at dx = 0.30 / 0.20 / 0.15 (GATE.md triage).
- Construction (driver `phaseB2nbopt_t3shed_ckpt.py`, read-only):
  G = 0, dsep = 6 anti pair, centres z = ∓3 / ±3, v = 0; the t=0
  diagnostics find per-half |phi| peaks over the strict half
  spaces Z < 0 / Z > 0 and print sep = zR − zL. At v = 0 the
  tracked field component is phi1 = f(|x − c_L|) + f(|x − c_R|)
  and phi2 = 0 at t=0, so |phi| on the axis is
  A(z) = f(|z + 3|) + f(|z − 3|) with f the G = 0 static profile.

## 2. Arm A — RE-PRICE on the 2·dx tracker (bars frozen here)

The sep bar at each rung is re-priced to the tracker's own
spacing identity, **sep_bar(dx) = 2·dx ± 0.01**; every other V1
build-gate bar stands verbatim:

| rung | sep bar (Arm A) | E bar | amp bar | Phi_bnd |
|---|---|---|---|---|
| source dx=0.30 | 0.60 ± 0.01 | [678.270, 678.470] | 1.5753 ± 0.01 | 0 |
| source dx=0.20 | 0.40 ± 0.01 | [677.77, 678.97] | 1.5753 ± 0.02 | 0 |
| source dx=0.15 | 0.30 ± 0.01 | [677.77, 678.97] | 1.5753 ± 0.02 | 0 |

**Arm A verdict word:** RE-PRICED GATE PASS iff the desk t=0
peak computation AND the V1 own-log prints both give
sep = 2·dx within ±0.01 at all three rungs with the E/amp bars
above passing on the V1 prints; otherwise RE-PRICED GATE FAIL
(rung named). Scope fence: an Arm A PASS clears the *build gate*
only. The dx=0.15 evolution legs remain INFEASIBLE (memory), the
judged ladder remains {0.30, 0.20}, and the shell grammar word
still requires a successor kernel (V2) that actually executes
ctrl20 — Arm A issues no grammar word.

## 3. Arm B — HOLD THE BAR, rebuild the source (bars frozen here)

Every V1 dx=0.15 source bar stands **verbatim, unmoved**:
**sep = 0.60 ± 0.01, E ∈ [677.77, 678.97], max|phi| = 1.5753
± 0.02, Phi_bnd = 0.** The source pair remains centred at the
origin (translating the pair off-centre to game the half-space
argmax is excluded by name — it changes the frozen FL-012
construction, not the pricing). The rebuild candidates are a
**closed set** of source-construction variants, each a change to
the initial-data superposition only (validated driver untouched),
computed at dx=0.15 on the same t=0 peak convention:

- **B1 — fresh rebuild, identical construction** (G = 0, d = 6
  anti pair, constructive tracked component). The literal
  "rebuild the source" control: does a fresh build move the print?
- **B2 — phase-opposed tracked component** (phi1 = f_L − f_R,
  centres ∓3/±3 unchanged): removes the constructive central
  overlap that produces the centre peak.
- **B3 — pair rebuilt at centres z = ±0.30** (d = 0.6,
  constructive): the pair whose centre separation equals the
  held bar's number.

**Arm B verdict word:** HOLD-BAR PASS iff at least one candidate
in the closed set satisfies ALL held bars at dx=0.15 (a candidate
failing any one bar fails; E is desk-computed only where the
candidate is the identical construction — for B2/B3 the sep and
amp bars are evaluated first and an E value is not claimed);
otherwise **HOLD-BAR FAIL (closed set)** with every candidate's
numbers printed. A HOLD-BAR FAIL is a statement about this closed
set and the centre-peaked family (§4), not a proof that no
source anywhere could print 0.60 at dx=0.15.

## 4. QC self-check (on the face)

**QC: PASS.** (1) The arms teach oppositely: Arm A passing at all
rungs prices the defect as a pure gate-pricing artefact (the bar
was carried from dx=0.30, where 2·dx coincidentally equals 0.60);
Arm B passing would show a centred source rebuild exists that
meets the original bar, making re-pricing unnecessary. Either
arm's failure is equally informative and stops that path
fail-closed. (2) The instrument separates the stories at the
data available: the t=0 peak read is a deterministic function of
the recorded static profile (f monotone decreasing on [0, 12],
verified in the arm run), so the axis computation is exact for
the 3D half-space argmax — off-axis points sit strictly farther
from both centres, and phi2 = 0 at t=0. Separations priced are
O(dx) against a ±0.01 tolerance. (3) The needed data exist: the
profile solve is the driver's own `solve_chain(0)` (seconds,
desk), and the V1 own-log prints are on record in GATE.md.
Named risk, fenced: Arm B's candidate set is closed and small by
design — its FAIL word is scoped to the set (§3), never reported
as a general impossibility.

## 5. Estimates (labelled)

Arm desk runs: minutes (basis: profile solve + axis scans,
executed in this amendment's run). Successor kernel V2 (only if
Arm A's path is taken forward by the pipeline): inherited
FL-261 estimate ~2.5–3 h per full ladder leg set on Kaggle.

*End of amendment. Frozen Nov 10, 2026, before the arm run.*
