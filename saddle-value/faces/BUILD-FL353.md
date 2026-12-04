# BUILD — FL-353: kick robustness + break threshold

Design: `../DESIGN-phase-lock-merger-suite-2026-11-20.md` §4 FL-353.
Venue: Kaggle. ESTIMATE (design): build 4–6 h, run ~9 h per arm.

## Package (fl353-build/, FL-337 pattern)

Payloads UNMODIFIED from fl337-build (sha-verified in-notebook);
generated: `t3same_omega_field353_ckpt.py` — FL-337 driver +
asserted transforms (26 diff lines, audited):
- argv[11] KICK_T (−1 = off, the registered control),
  argv[12] KICK_KIND (0 = phase rotation rad, 1 = amplitude
  fraction, 2 = velocity: Pi += amp·phi), argv[13] KICK_AMP.
- The kick fires once, in the evolution loop after the RK4 step
  and boundary pass at the first step with t ≥ KICK_T, applied
  to the z>0 lump's state components (phi S[24..25], Pi
  S[26..27], phaseB2_bssn State layout), and prints
  `FL353 KICK APPLIED t=… kind=… amp=…`. Checkpoint prefix
  t3sameof353.
- `fl353_bars.json`, `make_notebook353.py`, `fl353-kaggle.ipynb`
  (13 payloads sha-verified), `fl353_push.req.json`. The
  notebook as built carries the **kick-off control rung**
  (δ=0.50 injected, KICK_T=−1): per design §4 FL-353b, the
  kick-off control must reproduce the unkicked run — this rung
  IS that gate, judged against FL-337's configuration when
  FL-337 lands (same δ, same config).

## Registered kick ladders (staging, per push)

Kick time T_k = 100 (mid-window, lock era) for all arms.
Phase: amp ∈ {0.1, 0.3, 0.5, 1.0, 1.5} rad. Amplitude:
{0.05, 0.1, 0.2, 0.4}. Velocity: {0.05, 0.1, 0.2, 0.4}.
Starting configuration: FL-337's (δ=0.50 at t=0) so the kick
meets a system that has already answered the return-to-lock
question, plus one δ=0 arm per kind at mid-ladder strength.

## Bars (design §4 FL-353c)

RESTORES iff |Δφ| returns ≤ 0.11 (PRICED LOCK_TOL) within the
post-kick window [T_k, 150] and stays; BREAK = first ladder rung
that does not restore, confirmed by the next rung. Return times
and break thresholds are measurements; **threshold scatter
UNPRICED until replicates price it** (FL-128).

## Gates

In-kernel T=0 gate (fail-closed, notebook gate cell); local
heavy selftest deferred (host MemAvailable ~1.3 GB vs ~3 GB
family smoke gate — FL-337 class). Kick-off control rung is
the pre-ladder gate above.

## Status

BUILT + READY (control rung in-notebook; kick arms stage per
push with the ladders above).

## Packaging fix (Nov 20, 2026, 22:06 CST pipeline check)
- grid_contract.py referenced the FL-337 driver filename — fixed to this package's own driver (one line), the bug that killed FL-362 V1 in-kernel. STILL OWED before any push: this package's notebook staging lacks FL-337's shim (home-path phaseB2_matter_reduction.py) + numba blocks — the bug that killed FL-362 V2. Patch make_notebook in the FL-362 pattern, contract-test locally, then push. Record: goals hidden_files/kaggle-check-2026-11-20-2206.md.

## Face reconciliation (Dec 2, 2026, full-pipeline pass)
This face's "BUILT + READY" status is STALE for the control rung:
fl353-kaggle is COMPLETE via API (Dec 2 04:38 keeper) with results on
file (RESULTS-fl353-control-2026-11-21.md). Reconciled state:
control rung COMPLETE; the kick arms are the remaining READY work,
staging per-push, sequenced behind the FL-633 campaign and the
FL-351 Δω ladder per the Dec 1 audit order. The Nov 20 packaging-fix
note below predates the completed control run and is retained as
history.
