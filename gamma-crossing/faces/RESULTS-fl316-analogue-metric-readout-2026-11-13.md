# RESULTS — FL-316: analogue-gravity excitation-metric readout — an independent γ cross-check of FL-294 (PHYSICS)

**Verdict: READOUT NOT ADOPTED (γ mismatch)** (frozen grammar,
DESIGN-fl316 §5). Filed as **VB-R93**. Run + judged Nov 13, 2026
(ordered by Skyler on the live voice call ~00:35 CST: "Do the
cross check"). Judged from the build's own output files
(`fl316-build/ckpt/{gate,linearise,controls,read,judge}.json`,
`fl316-build/profiles_exc.npz`), FL-146.

**Scope fence (design §1, part of the verdict):** this item
prices KINEMATICS ONLY — the geometry excitations experience.
No emergent-gravity or emergent-time claim is licensed by any
outcome. Per design §2 the judged direction is one-way: the
mismatch kills the READOUT's adoption; **FL-294's verdict
(VB-R73) stands exactly as filed**, and FL-295's UNCLEAR stands
unaltered.

## Gate A0 — background certification: PASS

The archived FL-294 rung background (`fl294-build/profiles/
step9_G0.0056214.npz`), read with FL-294's own `deficit_read`
(copied verbatim, source sha256 on the build record), reproduces
the printed rung values far inside the record's §4 tolerances:

- A_read = +6.9482949726×10⁻⁷ vs printed +6.95×10⁻⁷ —
  |ΔA| = 1.7×10⁻¹⁰ (bar 0.002); identical to FL-294's own §4(c)
  second-generation value 6.948294972633475×10⁻⁷.
- γ_read = 0.9999993052 vs 0.99999931 — |Δγ| = 4.8×10⁻⁹
  (bar 0.002).
- Identity checks: G = 0.0056214 exact; ω_phys = 0.7731198915540378
  matches the numbers record exactly.

## Linearise stage — the instrument's licence: PASS

The printed principal symbol σ = g^μν_bg k_μ k_ν · I was verified
numerically, independently of the hand algebra (C-SYMBOL-1):
finite-difference linearisation of the full nonlinear field
equation about φ_bg on local (t, r) patches at r_c ∈ {2, 5, 10,
18, 22}, both perturbation sectors, quadratic test functions.
Agreement with the analytic coefficients −e^{−2ν} (a_tt) and
1 − 2m/r (a_rr): **max relative deviation 8.0×10⁻⁶** across all
20 extractions (tolerance 0.05); sector spread 4.4×10⁻⁷ — one
Lorentzian cone, both sectors, no birefringence. The single-
metric condition holds. Lower-order terms (V″ mass matrix,
friction) printed in `ckpt/linearise.json`; they do not enter
the metric, per the frozen construction.

## Gate A1 — controls: PASS

- **C-a (vanishing background):** the extraction returns
  Minkowski exactly — max |A_exc − 1| = |B_exc − 1| = |D| =
  0.00 (tolerance 1×10⁻⁹). The pipeline adds no offset.
- **C-b (gravity-OFF lump, the archive's G = 0 rung, ω = 0.85):**
  the excitation arrays are identically flat (m ≡ 0, ν ≡ 0 in
  the G = 0 solution), the fit returns |M_exc| = 0.000 — the
  fit fails its own floor test and **no γ is priceable from a
  G = 0 background** (the design's first branch; printed in
  `ckpt/controls.json`). The readout does not manufacture
  geometry from the extraction.

## Read (i) — γ_exc

Normalisation (C-NORM-1): the archive's nu_phys is zeroed at the
working radius RMAX = 40, not at ∞; the design's frozen
normalisation is at r → ∞. Tail fit of nu_phys on [30, 40]
(ν∞ + c₁/r + c₂/r²): **ν∞ = +0.01115118** (order-2 variants on
[28, 40] / [32, 40] / [35, 40] agree to ~2×10⁻⁶; the order-1
variant gives 0.01132254 and drives the normalisation floor).

Frozen fit over r ∈ [15, 25] (5001 grid points):

- **M_exc = 0.441171** (the background's ADM mass is
  M = 0.441225 from the same archive — agreement 1.2×10⁻⁴
  relative; fit RMS on A: 8.6×10⁻⁷).
- c_B = 0.926081 (fit RMS on B: 3.4×10⁻⁴).
- **γ_exc = c_B / (2 M_exc) = 1.04957117.**
- Floors (FL-128, measured, stated beside the bar): window-shift
  spread 3.14×10⁻³ (partners [14, 24] → 1.05271102, [16, 26] →
  1.04680283); grid-decimation spread 4.2×10⁻⁶; normalisation
  spread 7.40×10⁻³; imported FL-294 regeneration floor 4.6×10⁻⁶.
  **floor_γ = 7.40×10⁻³; Bar A2 band = max(5 × floor_γ, 0.01)
  = 0.0370.**

## Bar A2 — the γ cross-check: FAIL

**|γ_exc − 0.99999931| = 0.049572 > 0.0370 (band).**

The independent excitation-metric readout does **not** agree
with FL-294's γ inside the frozen band. Under the §5 grammar
the verdict is **READOUT NOT ADOPTED (γ mismatch)**. Per §2,
FL-294 is not re-judged by this outcome and stands as filed.

**Descriptive anatomy (not a verdict input; no bar moved):**
the mismatch enters entirely through the B coefficient. By
construction B_exc(r) = (1 − 2m(r)/r)^−1 with m(r) = M already
constant across the window, so B_exc − 1 = 2Mx/(1 − 2Mx)
(x = 1/r) carries its exact second-order component
(+4M²x² ≈ +0.044 in coefficient units at this window, where
2M/r ∈ [0.035, 0.059]); the frozen LINEAR fit form absorbs
that component into c_B (0.926081 vs 2M = 0.882451), while the
lapse side prices cleanly (M_exc vs ADM above, A-fit RMS
8.6×10⁻⁷). γ_exc under this construction therefore prices the
window-averaged curvature of the exact B profile, at radii
where the weak-field linear form is only a ~5%-accurate
description of it. A different fit form or a larger-radius
window would be a NEW design (a stage-2 question), not a
repair of this item; nothing here is re-judged.

## Read (ii) / Bar A3 — clock-candidate shape: FAIL

ν_clock(r) = exp(ν(r) − ν∞); D(r) = 1 − ν_clock(r), at the
FL-295 station radii consumed from `fl295-build/
array_stations.json` plus r = 25 (C-STATION-1: the record's
far station is 12.345274; the bar's far clause is written at
r = 25 and was judged there):

| station | r | D(r) | clause | outcome |
|---|---|---|---|---|
| centre | 0.0 | 0.337806 | \|D − 0.15\| ≤ 0.05 | **FAIL** |
| half-ridge | 1.834 | 0.235767 | — (printed) | — |
| ridge | 3.668 | 0.127651 | \|D − 0.17\| ≤ 0.05 | PASS |
| r_half | 4.92 | 0.094017 | — (printed) | — |
| R_out | 6.172637 | 0.074223 | — (printed) | — |
| far (record) | 12.345274 | 0.036400 | — (printed) | — |
| far (bar) | 25.0 | 0.017805 | D(25) ≤ 0.01 | **FAIL** |
| monotonicity, ridge → 25 | — | max rise 0.0 | ≤ 0.02 | PASS |

The g₀₀ candidate's shape does not match FL-295's raw profile:
it is far deeper at the centre (0.338 vs the raw 0.15), inside
the band at the ridge, and it carries a genuine 1/r tail at
r = 25 (0.0178 ≈ M/25) where the raw profile had already
faded. **The clock candidate is declined on shape** — the
profile is printed in full above and in `profiles_exc.npz`;
per design §2 this neither certifies nor falsifies FL-295's
reads.

## Claim scope

The licensed sentences are the §5 grammar's: the readout is
NOT ADOPTED (γ mismatch), and the g₀₀ clock candidate is
declined on shape. FL-294 (VB-R73) and FL-295 stand exactly as
filed. This item's positive residue is instrument knowledge:
the excitation metric of the frozen model at the certified
rung is extracted and on record (`profiles_exc.npz`), its
lapse side carries the ADM mass to 1.2×10⁻⁴, and the failure
is localised to the frozen linear B-fit at working radii —
any successor readout is a new stage-2 design question for
Skyler, not an auto-follow-up.

*Filed Nov 13, 2026. Build record: `fl316-build/GATE.md`;
checkpoints: `fl316-build/ckpt/`.*
