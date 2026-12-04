# An Exact-Rung Einstein Crossing in the Space Sector of a Frozen Scalar-Field Model

**Skyler Ian Karash Krieger**
Independent Researcher, El Reno, Oklahoma, USA
November 20, 2026

## Abstract

A frozen scalar-field model (STTAZ v2: a complex scalar field with mass m = 1, quartic coupling λ = 1, sextic coupling 0.5, and no adjustable parameters in the gravity sector beyond a single coupling G) is examined for the value of the space-curvature read γ on its gravity-shaped soliton profiles. The read γ = 1/(1 + A) is built from the profile's energy and deficit integrals and is not a parametrized post-Newtonian extraction. In the bracketing analysis that preceded this computation, the read crossed zero in the bracket G ∈ (0.0056, 0.0057), and an interpolated zero at G* = 0.0056214 was recorded without a full solve at that value. Here the rung at exactly G* is solved in full, on a branch-certified continuation ladder, under acceptance bars frozen before the run. The result is A(G*) = +6.95×10⁻⁷ and γ(G*) = 0.99999931, inside the frozen Einstein-point bar |A| ≤ 1.3×10⁻⁴ by a factor of about 187, with all precision, bookkeeping, and branch-identity gates passing and the frequency-slide control far outside its confound band (Δ_shape = −0.054097 against a ±0.002 band). An independent excitation-metric readout first failed to agree (γ_exc = 1.04957117, outside its frozen band of 0.0370); a licensed successor analysis then showed that the failure was an artefact of that readout's frozen linear fit form, and every estimator licensed on known-γ exact curves recovered γ ≈ 1.000 on the same extracted data. The scope of the result is the space sector only: a separate test shows that the model's tick (time-side) profile does not track its space curve (β ≈ 0.53–0.56, a shape break certified at roughly 10³ times the instrument noise). The result is therefore a statement about one read inside one frozen model — not a claim that the model's gravity is correct, not a PPN γ, and not a statement about nature.

**Keywords:** Q-balls; complex scalar field; non-topological solitons; space-curvature read; weak-field gravity; pre-registered numerical analysis

## 1. Introduction

The model studied here — referred to as STTAZ — is built around a single question: how much gravitational phenomenology can one frozen scalar-field model generate with no adjustable input? Its elementary objects are Q-balls, non-topological solitons of a complex scalar field carrying a conserved U(1) charge. Published work on the same frozen parameter set has established, under pre-registered numerical bars, that the model's lumps are Q-balls in the sense of Coleman, that pairs of lumps bind in a finite-separation well, and that scattering and collision phenomenology follow from the same parameter set; those results are published with code [5–8].

A natural next question is what the model says about curvature. When the model's own weak-field gravity coupling G is switched on, a lump's profile is reshaped. A read of the space curvature carried by that reshaped profile can be constructed from the profile's energy density and a deficit integral (Section 2). That read, expressed as γ = 1/(1 + A), equals 1 exactly when the deficit integral A vanishes. The value γ = 1 is the Einstein value in the parametrized post-Newtonian sense; here it is used only as a named target for the model's internal read, and no PPN claim is made.

The line of work leading to the present result proceeded by brackets. An initial bracket showed the read moving toward zero as G increased; a refined bracket localised the crossing to G ∈ (0.0056, 0.0057), with A = +0.000278 at G = 0.0056 and A = −0.001020 at G = 0.0057, and recorded an interpolated zero at G* = 0.0056214 as an interpolation only, carrying no result weight. The design of the refined bracket stated in advance that a rung landing inside the Einstein-point bar was the unlikely branch, because the bar (1.3×10⁻⁴) is narrower than the local slope of A per 0.0001 step in G (about 0.0013).

The present paper reports the decisive rung: G* solved exactly, as a full rung on a branch-certified ladder, together with the complete readout history that followed it — a first independent cross-check that was not adopted, and the licensed successor readout that was — and the time-sector limitation that bounds the claim. Section 2 defines the frozen model, the read, its gates, its branch certification, and the pre-registration discipline under which every number in this paper was produced. Section 3 gives the results, including the time-sector test. Section 4 discusses what the result does and does not establish, and Section 5 lists the limitations a referee should weigh first.

## 2. Model and Methods

### 2.1 The frozen model

The model is a complex scalar field with potential, in units of the scalar mass,

V(s) = s − s² + 0.5 s³,  s = |φ|²,

corresponding to mass m = 1, quartic coupling λ = 1, and sextic coupling γ_sextic = 0.5. The gravity-sector coupling ξ is 0 in the freeze. This parameter set — "the freeze" — is used for every computation reported here and was not altered after any result was seen.

Stationary solitons are sought in the standard form φ = f(r) e^(iωt). The reference soliton of the model is the ω = 0.85 solution with f(0) = 1.0633. Gravity-shaped profiles are generated by the model's validated gravity solver, with tolerance 1×10⁻⁶, maximum 20,000 mesh nodes, and working radius RMAX = 40, unchanged throughout. The coupling G is the model's own coupling, expressed in scalar-mass units; it is the only gravity-sector input, and the headline rung of Section 3 is a full solve at one exact value of G — no value of G, and no value of A, is interpolated anywhere in the decisive computation.

### 2.2 The γ read, its gates, and branch certification

For each admitted gravitating profile at rung G, with ω := ω_phys(G) the profile's physical frequency, the read is defined by

ε(r) = ω²f² + f′² + V(f²),
δ(r) = 2mωf² − ε(r),  m = 1,
D(r) = 4π ∫₀ʳ δ(s) s² ds,
E_read = 4π ∫₀^∞ ε(r) r² dr,
A(∞) = (1/(m·E_read)) [ ∫₀^R D(s)/s² ds + D(R)/R ],  R = 40,

on a dense grid (spacing ≈ 0.002), and γ = 1/(1 + A(∞)). The Einstein-point bar, frozen before the decisive run, is |A| ≤ 1.3×10⁻⁴.

A rung's A is admitted only if all of the following gates pass. Gate 0 is a flat anchor: the G = 0 read must reproduce A = 0.061245 and γ = 0.942289 within 0.002. Gate 1 is regeneration identity against the archived bracketing record, including endpoint identity at the bracketing anchors. Gate 2 is read precision: dense-grid versus decimated-grid reads must agree to |ΔA| ≤ 0.002. Gate 3 is a bookkeeping identity, |D(∞) − (m·Q_read − E_read)| ≤ 1.0.

Because a continuation solver can in principle hop between solution branches, the decisive computation adds a branch-identity certification with four clauses, all frozen in advance: (a) seed discipline — every scored profile comes from the continuation-chained generation, with no fresh-guess solve admitted; (b) profile continuity — consecutive continuation profiles inside the window G ∈ [0.005, 0.006] satisfy a normalised step bound D_step ≤ 0.05, calibrated against the measured honest step scale of 0.00461–0.00477 per 0.0001 step; (c) independent reproduction — a second, fresh-process generation with the identical continuation tuple reproduces the headline rung to |ΔA| ≤ 0.002 with profile distance ≤ 0.02; (d) anchor identity — the bracketing rungs at G = 0.0056 and G = 0.0057 re-price to their recorded values within 0.002.

A final control prices the principal confound. A lump's frequency slides as G changes, and a shape change caused by the slide alone must not be mistaken for gravity's reshaping. At each scored rung a matched-ω flat control is attempted and Δ_shape is priced; if every admitted Δ_shape lay within ±0.002, the movement would be attributed to the slide and no Einstein-crossing claim would be available.

### 2.3 Pre-registration discipline

Every number reported in Section 3 was produced under the same discipline. The design of each test — its read, its gates, its acceptance bars, and its decision rules — was frozen in writing before the corresponding run, and no bar was moved after a result was seen. Results were taken only from the runs' own output files, with headline values cross-checked against the runs' initial-condition prints. Where an instrument's noise scale had not been measured, no acceptance bar was frozen at all; such items report measurements only. This discipline is stated here because the headline result is a candidate hit of exactly the kind that post-hoc freedom manufactures: the reader is entitled to know that the bar (1.3×10⁻⁴), the rung (G* = 0.0056214, fixed by the bracketing interpolation), and the acceptance criteria all predate the run, and that the bracket design named the successful branch the unlikely one in advance.

## 3. Results

### 3.1 The exact rung at G*

The scored ladder of the exact-rung computation is:

| G | ω_phys | A | γ | Δ_shape | Status |
|---|---|---|---|---|---|
| 0.0056 | 0.773328 | +0.000278 | 0.999722 | −0.053910 | Anchor |
| **0.0056214** | **0.773120** | **+0.00000069** | **0.99999931** | **−0.054097** | **At Einstein** |
| 0.0057 | 0.772363 | −0.001020 | 1.001021 | −0.054786 | Anchor |

At the headline rung, A(G*) = +6.95×10⁻⁷, inside the frozen bar |A| ≤ 1.3×10⁻⁴ by a factor of about 187. All gates passed: Gate 0 returned A = 0.061245, γ = 0.942289; Gate 2 precision at the scored rungs was |ΔA| ≈ 4.6×10⁻⁶ against the 0.002 bar; Gate 3 identity residuals were of order 10⁻¹⁴ against a bar of 1.0. Endpoint identity held at both anchors (|ΔA| = 1.14×10⁻⁷ at G = 0.0056 and 3.18×10⁻⁷ at G = 0.0057, against the 0.002 bar). Branch certification passed on every clause: the consecutive-step distances inside the window were 0.00461–0.00477 per 0.0001 step (0.0244 for the single 0.0005 step), with the steps adjacent to G* reading 0.00102 and 0.00372, all far below the 0.05 bound; and the independent second generation reproduced the headline rung exactly (A_gen2 = 6.948×10⁻⁷, |ΔA| = 0.0, profile distance 0.0 — the solver is deterministic, so exact reproduction is the expected landing and is recorded as such, not as independent-code confirmation). The matched-ω control at G* was admitted and returned Δ_shape = −0.054097, far outside the ±0.002 slide band: the movement at G* is the gravity coupling's reshaping of the profile, not the frequency slide.

Under the pre-registered acceptance criteria, the rung meets the Einstein-point condition: on a branch-certified ladder, the model's space-sector γ read at the exactly solved crossing rung lands on the Einstein value to within the frozen resolution.

### 3.2 First cross-check: the excitation-metric readout is not adopted

An independent readout was constructed to cross-check the headline value by a different route: linearising the full nonlinear field equation about the archived G* background, extracting the metric experienced by excitations, and fitting its radial coefficients over r ∈ [15, 25]. The instrument passed its licence: the linearisation's principal symbol was verified numerically against the analytic coefficients (maximum relative deviation 8.0×10⁻⁶), a vanishing background returned Minkowski exactly, and a gravity-off (G = 0) background priced no γ at all. The extraction also re-read the archived background with the exact-rung computation's own read and reproduced A(G*) to |ΔA| = 1.7×10⁻¹⁰ and γ to |Δγ| = 4.8×10⁻⁹.

The cross-check itself failed its frozen bar. The readout returned γ_exc = 1.04957117 (with M_exc = 0.441171 against the background's ADM mass 0.441225), a deviation of 0.049572 from 0.99999931 against a frozen band of 0.0370 whose noise floor (7.40×10⁻³) had been measured in advance. Under the pre-registered criteria, the readout was not adopted. The one-way rule of that design is part of the result: the mismatch retired the readout, and the exact-rung result stood unaltered and was not re-assessed. A descriptive anatomy, reported alongside the result and not used as an input to it, localised the mismatch entirely to the readout's B coefficient: B_exc is by construction the exact (1 − 2m(r)/r)⁻¹ with m(r) already constant across the window, and its second-order component was absorbed by the readout's frozen linear fit form into c_B, while the lapse side priced cleanly.

### 3.3 Successor readout: adopted, single mechanism

A successor analysis tested that anatomy directly. Four estimator variants were licensed, before any real read, on synthetic exact curves of known γ: an exact-inverse estimator (V1), a second-order estimator (V2), a wide-window linear estimator of the initial readout's form (V3), and a joint nonlinear estimator (V4). V3 failed its licence on the known-γ curves (errors 0.030156 on the γ = 1 case and 0.025757 / 0.034865 on the γ = 0.90 / 1.10 cases, against bars of 0.005 and 0.01) and was excluded from the read; V1, V2, and V4 were licensed. On the same extracted profiles that the initial readout consumed, the licensed variants returned:

| Variant | γ | \|γ − 0.99999931\| | Priced band | Outcome |
|---|---|---|---|---|
| V1 exact-inverse | 1.00012196 | 0.000123 | 0.03463 | Agrees |
| V2 second-order | 0.99786077 | 0.002139 | 0.07086 | Agrees |
| V3 wide-window linear | — | — | — | Not licensed |
| V4 joint nonlinear | 1.00000232 | 0.000003 | 0.01000 | Agrees |

Mutual consistency passed (maximum pairwise spread 0.002261 against combined floors of 0.021097). Under the pre-registered criteria the successor read is adopted in its weaker, single-mechanism form: every agreeing variant belongs to the one exact-form bias-mechanism class, and the disjoint window class's only variant failed its licence — a licence failure, not a disagreement — so the stronger cross-check-confirmed form was not available. The established conclusion is the narrower one: the initial readout's γ miss was its frozen linear fit form absorbing the exact curve's higher-order terms, and estimators that price the exact radial curve recover γ ≈ 1.000 on the same data. The successor read is kinematic only.

### 3.4 The time sector does not track the space curve

The result of Section 3.1 concerns the space sector. Whether the model's time side follows the same curve was tested separately: a neighbouring lump shifts a probe lump's tick rate, and the resulting tick profile was compared, station by station, against the model's space-bend profile under a frozen shape measure. All calibration gates passed, the tick signal was detected at five of five stations in both arms, and no station was back-reaction limited. The shape test failed in both arms: β = 0.55739 ± 1.92×10⁻⁵ (arm θ = 0) and β = 0.55148 ± 7.05×10⁻⁵ (arm θ = π), with shape breaks at every fitted non-normalisation station at residuals roughly 10³ times the priced noise; a scaling arm returned β = 0.52747 ± 4.19×10⁻⁵. The result is a tick profile that does not track the space curve: inside the frozen model at first order, the tick curve and the space curve are different curves, the tick response falling roughly as the square of the bend. A later analysis found that a single multiplicative back-reaction coefficient absorbs that slope failure almost exactly (β₂ = 1.00457 and 1.00062 in-sample, 1.00228 and 0.99718 out-of-sample) while the shape breaks persist, so the frozen result stands unamended; that analysis is a measurement only, and is recorded here only because it sharpens the open problem.

The consequence for the present paper is a scope limit, stated plainly: the model, as frozen, does not present a complete gravity. Its space sector carries a γ read that lands on the Einstein value at a certified crossing; its time sector does not follow the corresponding curve. No claim about physical clocks, time dilation, or emergent gravity is made anywhere in this paper.

## 4. Discussion

Three features of the headline result carry its weight. First, nothing was tuned: the freeze fixes the field content and couplings, G* was fixed by the bracketing analysis before the decisive design was written, and the acceptance bar pre-dates the run. Second, the branch question — the standard way such a landing is spurious in continuation solvers — was priced in advance and certified on four independent clauses, including endpoint identity against the bracketing anchors. Third, the result survived an adversarial readout history in the open: the first independent readout disagreed, was retired under its own pre-registered criteria without touching the headline result, and its failure was then explained mechanistically by a licensed successor, on the same data, with the stronger form of confirmation explicitly not claimed because the confirming estimators share one bias-mechanism class.

A related instrument lesson from the same model is worth recording because it bears on how static reads — including the read of Section 2 — should be interpreted dynamically. In a separate test, a perturbed single lump's space and time channels were followed in time rather than in snapshots: the channels genuinely exchange energy (slosh amplitude 186 times the control), the zero-lag correlation between bend and tick deviations is 0.058 — no instantaneous following — the two sides oscillate at different dominant tones (0.1093 and 0.0900), and the static gain of the same system (−0.0697) under-prices the dynamical coupling (0.321) by a factor of about 4.6. That test concerns the single-lump breathing sector, not the γ ladder, and it is not evidence for the headline value; it is evidence that in this model static prices and dynamical couplings are different quantities, which is one more reason the time-sector limitation of Section 3.4 is stated as a limitation of the model rather than of the instruments.

What would kill the headline result: an independent-code reproduction failing to land inside the bar at G*, or a branch-identity failure under a different certification route. What would confirm it further: an independent implementation of the solver reproducing the rung, and a second, disjoint readout class — beyond the single mechanism class licensed in the successor readout — agreeing inside its own priced band. Neither has happened yet, and the claim of this paper is sized accordingly.

## 5. Limitations

1. **One model, one freeze.** Every number is a property of the frozen STTAZ v2 model. Nothing here is a measurement of nature.

2. **Not a PPN γ.** The read γ = 1/(1 + A) is constructed from the model's deficit geometry. It is not extracted from a metric in the parametrized post-Newtonian framework and must not be quoted as one.

3. **Space sector only.** The time sector fails its corresponding test (Section 3.4). The model as frozen is not a complete theory of gravity, and this paper does not present it as one.

4. **Deterministic reproduction is not independent reproduction.** The branch certification's second generation is the same solver in a fresh process; its exact agreement is expected by construction. No independent code has yet reproduced the G* rung.

5. **Single-mechanism confirmation.** The successor readout's agreeing estimators share one bias-mechanism class (Section 3.3). The stronger, two-class confirmation was unavailable and is not claimed.

6. **First order in the time sector.** The time-sector result is a first-order, this-freeze statement; second-order and beat-resolved reads remain untested.

## 6. Conclusion

This paper reports a single, narrow result. Inside a frozen scalar-field model with no adjustable gravity-sector input beyond one coupling, the space-curvature read γ, solved exactly at the pre-registered crossing rung G* = 0.0056214, takes the value γ = 0.99999931, inside its frozen Einstein-point bar by a factor of about 187, on a branch-certified ladder with all gates passing. A successor readout analysis attributes the first cross-check's disagreement to that readout's frozen linear fit form and recovers γ ≈ 1.000 on the same data, within a single mechanism class. The model's time sector does not track its space curve, so the result is a property of the model's space sector only: it is not a PPN measurement, not a claim of complete gravity in the model, and not a statement about nature. Independent-code reproduction of the exact rung is the decisive next test.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.
[2] T. D. Lee and Y. Pang, "Nontopological solitons," Physics Reports 221 (1992) 251–350.
[3] C. M. Will, "The confrontation between general relativity and experiment," Living Reviews in Relativity 17 (2014) 4.
[4] R. Friedberg, T. D. Lee, and A. Sirlin, "Class of scalar-field soliton solutions in three space dimensions," Physical Review D 13 (1976) 2739–2761.
[5] S. Krieger, binding-well paper (Q-ball identification and the confirmed finite-separation well), Zenodo, doi:10.5281/zenodo.23940829.
[6] S. Krieger, Mercury note (joint β = 3 fit, with the M-3 failure stated), Zenodo, doi:10.5281/zenodo.23940852.
[7] S. Krieger, scattering paper (Levinson counts and the transparency point), Zenodo, doi:10.5281/zenodo.23940866.
[8] S. Krieger, collision paper (with the P-16 capture claim printed as withdrawn), Zenodo, doi:10.5281/zenodo.23940888.

## Data and Code Availability

The code for the frozen model (STTAZ) is public at https://github.com/skylerk55/sttaz-qball-binding. Related published work by the author on the same model: the binding-well paper [5], the Mercury note [6], the scattering paper [7], and the collision paper [8], each on Zenodo under CC BY 4.0.

The numerical records behind every number in this paper are retained in the author's archive. For reproducibility, the computations are identified there by the following run codes and principal records:

| Computation (this paper) | Run code | Principal archive record |
|---|---|---|
| Initial bracket | FL-260 | — |
| Refined bracket | FL-267 | — |
| Exact-rung computation | FL-294 | RESULTS-fl294-exact-rung-einstein-crossing-2026-11-10.md; fl294-build/fl294_numbers.json |
| Initial excitation-metric readout | FL-316 | RESULTS-fl316-analogue-metric-readout-2026-11-13.md |
| Successor readout | FL-342 | RESULTS-fl342-gamma-successor-readout-2026-11-13.md |
| Time-sector test | FL-319 | RESULTS-fl319-clocks-down-the-curvature-2026-11-16.md |
| Back-reaction analysis | FL-365 | — |
| Dynamic-instrument test | FL-377 | RESULTS-fl377-dynamic-instrument-2026-11-20.md |

## Competing Interests

The author declares no competing interests.
