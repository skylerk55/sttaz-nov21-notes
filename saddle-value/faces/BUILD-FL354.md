# BUILD — FL-354: asymmetry battery beyond phase

Design: `../DESIGN-phase-lock-merger-suite-2026-11-20.md` §4 FL-354.
Venue: Kaggle. ESTIMATE (design): build 4–8 h, run ~9 h per arm.

## Package (fl354-build/, FL-337 pattern)

Payloads UNMODIFIED from fl337-build; generated:
`t3same_omega_field354_ckpt.py` — FL-337 driver + asserted
transforms (13 diff lines, audited):
- argv[11] AMP_R: right ball's matter contribution
  (p1, p2, dp1, dp2, after its anti flip and any δ rotation)
  scaled by AMP_R before accumulation (1.0 = off).
- argv[12] ZOFF_R: right centre placed at +d/2 + ZOFF_R in both
  the metric superposition (CENTERS) and the matter loop
  (per_ball is built from CENTERS, so both move together).
- δ phase sector remains FL-337's argv[10]; tone sector is
  FL-351's package (cross-ref, not duplicated here).
Checkpoint prefix t3sameof354. `fl354_bars.json`,
`make_notebook354.py`, `fl354-kaggle.ipynb` (13 payloads
sha-verified), `fl354_push.req.json` — notebook carries the
symmetric control rung (AMP_R=1, ZOFF_R=0, δ=0).

## Registered arms (one asserted transform each; magnitudes scanned, never fitted)

- AMP: AMP_R ∈ {0.90, 0.80, 0.70} (charge asymmetry follows
  amplitude in this construction — Q_R/Q_L is read at t=0, not
  assumed).
- POS: ZOFF_R ∈ {+0.3, +0.6, +1.2} (starting separations
  d_eff = 7.3, 7.6, 8.2).
- PHASE: δ ∈ {0.50} is FL-337 itself — NOT re-run here;
  this battery is the sectors FL-337 does not cover.
Each arm's t=0 gate (in-kernel): the arm's own asymmetric
statics print (E, Q_L, Q_R, half-space self-check) is recorded
from the gate cell before evolution counts.

## Bars (design §4 FL-354c)

Per arm, LOCKED iff final-window |Δφ| ≤ 0.11 (PRICED) and tone
difference ≤ 0.1 (PRICED lineage). Arms judged separately,
never averaged into one word.

## Gates / status

In-kernel gates fail-closed; local heavy selftest deferred
(host memory, FL-337 class). **BUILT + READY** (control rung
in-notebook; arms stage per push).

## Packaging fix (Nov 20, 2026, 22:06 CST pipeline check)
- grid_contract.py referenced the FL-337 driver filename — fixed to this package's own driver (one line), the bug that killed FL-362 V1 in-kernel. STILL OWED before any push: this package's notebook staging lacks FL-337's shim (home-path phaseB2_matter_reduction.py) + numba blocks — the bug that killed FL-362 V2. Patch make_notebook in the FL-362 pattern, contract-test locally, then push. Record: goals hidden_files/kaggle-check-2026-11-20-2206.md.

## V3 launch — AMP_R=0.80 arm (Nov 21, 2026, 18:36 CST check)
- Notebook staged for the AMP_R=0.80 arm (δ=0.0, ZOFF_R=0.0; both gate and run cells' argv patched 1.0 → 0.80; control notebook backed up as fl354-kaggle.ipynb.controlbak). Pushed as fl354-kaggle **V3** (kernelId 146334471, hasError false), status `running`. Own-log verification OWED (API running-kernel lag) — recorded UNVERIFIED per the LAUNCH-VERIFICATION RULE. ESTIMATE ≈9 h (design arm estimate).
