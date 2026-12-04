# RESULTS — FL-342: GAMMA SUCCESSOR READOUT (PHYSICS)

**Judged Fri Nov 13, 2026, 18:36 CST check (in the completing run)**
from the build's own files (`fl342-build/ckpt/{gate,licence,read,judge}.json`,
`fl342-build/bars.json`), against the frozen design
`DESIGN-fl342-gamma-successor-readout-2026-11-13.md` (FROZEN Nov 13, 2026;
no bar moved). Data consumed: FL-316's archived
`fl316-build/profiles_exc.npz`, sha256
7bcf220b9fede91092a43c34e41fdae5212569fd871777dc87ca334456367f35 (FL-146).

## HEADLINE — SUCCESSOR READ ADOPTED — SINGLE MECHANISM (KINEMATIC ONLY)

Licensed sentence (design §5): a successor readout of the excitation
metric, by an estimator licensed on exact-curve data, carries γ agreeing
with FL-294's γ inside its priced band — the confirming variants are all
in the one exact-form bias-mechanism class, so the confirmation is the
weaker single-mechanism form and says so. FL-294 (VB-R73) and FL-316
(VB-R93) stand exactly as filed; FL-294 is NOT re-judged.

## Licence (ran BEFORE any real read; bars priced, §4.3 discharged)

- L0 PASS (prior run, 18:09 CST): γ_exc = 1.04957117 reproduced exactly.
- Gate A0 carried PASS; per-variant Gate A1 flat control: no variant
  prices a γ from flat arrays (V4's flat fit pins both parameters at
  their frozen bounds with rms_B = 5.2×10⁻³ — fails its own floor test
  under the interior-solution priceability rule recorded in
  BUILD-FL342.md before the read, design §8 A1-class).
- L1 (γ_true = 1): V1 err 2.2×10⁻¹⁶ PASS; V2 err 0.002391 PASS;
  V4 err 2.1×10⁻⁷ PASS; **V3 err 0.030156 FAIL** (> 0.005).
- L2 (γ_t = 0.90 / 1.10): V1 errs 0.002156 / 0.002627 PASS; V2 errs
  0.001971 / 0.002860 PASS; V4 errs 2.4×10⁻⁸ / 1.5×10⁻⁹ PASS;
  **V3 errs 0.025757 / 0.034865 FAIL** (> 0.01 both).
- L3 (m-drift, drift_rel = 0.152623): V1 recovered (err within tol);
  V2 shifted (γ = 1.021713, err 0.021713) but failed closed via its
  RMS gate (L3 rms_B 3.97×10⁻⁴ > 3× L1 rms_B 6.5×10⁻⁶) PASS;
  V4 shifted to its γ bound (1.5) but failed closed via its RMS gate
  (2.31×10⁻³ > 3× 1.14×10⁻¹⁰) PASS; **V3 neither recovered nor gated
  (partner spread ≤ 0.01) FAIL**.
- **LICENSED: V1, V2, V4. NOT LICENSED: V3** (excluded from the read;
  the exclusion is part of the result — the wide-window linear form
  still carries ~0.03 of linear-fit bias on a known-γ exact curve at
  these radii, so it cannot adjudicate a 0.0496 deviation).

Priced floors / bands (synthetic/partner data only, bars.json):
V1 floor 0.006925 (ν∞-dominated), band 0.03463; V2 floor 0.014172,
band 0.07086; V4 floor 2.08×10⁻⁷, band 0.01000 (form floor).

## Real read (archived profiles, W0 = [15, 25] unless variant-defined)

| Variant | γ_V | \|γ_V − 0.99999931\| | Band | Outcome |
|---|---|---|---|---|
| V1 EXACT-INVERSE | 1.00012196 | 0.000123 | 0.03463 | VARIANT AGREES |
| V2 SECOND-ORDER | 0.99786077 | 0.002139 | 0.07086 | VARIANT AGREES |
| V3 WIDE WINDOW | — | — | — | VARIANT NOT LICENSED |
| V4 JOINT NONLINEAR | 1.00000232 | 0.000003 | 0.01000 | VARIANT AGREES |

Mutual consistency: PASS (max pairwise spread V1−V2 = 0.002261 ≤
floor_V1 + floor_V2 = 0.021097). Supporting prints: V1's pointwise
m(r) drift across W0 is 4.5×10⁻⁸ (m constant, as FL-316's anatomy
said); V1 M_B = 0.44122516 vs ADM M = 0.441225; V4 M_fit = 0.44122416
(interior solution), V4 rms_B = 3.4×10⁻¹⁰, V1 rms_B (inverse fit) =
4.5×10⁻¹⁰ — the exact form prices the real B profile essentially
exactly, where FL-316's linear form left rms_B = 3.4×10⁻⁴.

## Meaning

FL-316's γ miss (1.04957117 vs band 0.0370) was the frozen LINEAR
fit form absorbing the exact curve's higher-order terms — rival R1
of the design's QC. Every licensed estimator that can price the
exact radial curve recovers γ ≈ 1.000 on the same extracted data.
CROSS-CHECK CONFIRMED was not available: it requires agreement from
a second, disjoint bias-mechanism class (the window class), and the
window class's only variant (V3) failed its licence — a licence
failure, not a disagreement. Kinematics only; no emergent-gravity
or time claim is licensed by any of this.
