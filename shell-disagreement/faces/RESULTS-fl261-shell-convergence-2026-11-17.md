# RESULTS — FL-261 shell-convergence diagnostic (PHYSICS/STTAZ)

**VERDICT: PERSISTS** — judged Nov 17, 2026 (20:06 CST check) in the same
run that harvested the completing kernel, under the grammar frozen on
FL-261's flush-list line (Nov 7, 2026). Filed as Verdict Box VB-10.

## The run
Kernel skykerkrieger/fl-261-shell-convergence-diagnostic V7 (kernelId
143269835), the finishing resume of the ctrl20 leg: V2 reached step
925/2400 (12 h cap), V5 reached step 1875/2400 (12 h cap), V7 resumed
from the verified step-1875 checkpoint and completed step 2400/2400.
V7 own log: RESUME STAGED step=1875, checkpoint identity verified,
GATE resume session, PROGRESS t=95.0 → 120.0, FINAL t=120.0 E=336.507,
series written samples=2401 complete=True, driver exit 0.

## Numbers (analyzer, frozen FL-012 read verbatim)
- dx=0.30: excess fractions r=8 0.5211, r=10 0.3722, r=12 0.1767 — spread 0.3444
- dx=0.20: excess fractions r=8 0.5204, r=10 0.3703, r=12 0.1758 — spread 0.3446
- Anchor gate: PASS (dx=0.30 source band fractions 0.5636 / 0.4074 vs the
  frozen anchors, exact); staging witness vs FL-012's printed excess line:
  max |diff| 0.0000.
- dx=0.15 evolution legs: INFEASIBLE on Kaggle-class RAM by the build's
  preflight determination (peak ~39.6 GiB vs 31.3 GiB), fail-closed as
  designed; grammar judged on the feasible ladder {0.30, 0.20} per the
  design's own delegation.

## Grammar application
PERSISTS iff spread at the finest dx > 0.10. Finest-dx spread = 0.3446.
The shell disagreement does not shrink with resolution — per-shell
fractions move by at most 0.0019 between dx=0.30 and dx=0.20. The radial
dependence is physics inside the model, not numerics.

## What this does and does not show
It settles the instrument question behind VB-R36: FL-012's shell
disagreement was not a resolution artefact. It does NOT re-judge FL-012's
shed-spectrum claim (its UNCLEAR stands unaltered) and it makes no claim
about reality — the deliverable, per the frozen PERSISTS branch, is the
radial excess profile itself (dx=0.20: 0.5204 / 0.3703 / 0.1758), and
FL-012's single-shell claim grammar is retired.

## Verification
Harvest `harvest-fl261-v7-2026-11-17/` (kernel log, driver output, ctrl20
series). The frozen analyzer was re-run locally on the harvested files
and reproduces every number and the verdict exactly. t=0 cross-check:
ctrl t=0 E=336.793 vs gate 336.7931.
