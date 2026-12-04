# Static Reads Misprice a Dynamical Coupling: A Two-Tone Exchange in a Classical Scalar-Field Lump

**Skyler I. K. Krieger**

## Abstract

A stationary (static) characterisation of a self-bound lump in a classical scalar field is compared with the lump's actual dynamical response to a small perturbation, in the same numerical model and with the same solver. The static read assigns the coupling between the lump's spatial (bend) sector and its internal oscillation (tick) sector a gain of −0.0697. The dynamical measurement gives a gain magnitude of 0.321 at the bend tone: the static read underprices the coupling by a factor of about 4.6, while agreeing on its sign. The reason is visible only in the time series. The bend and tick sectors oscillate at different dominant tones (0.1093 and 0.0900, respectively), each signal carries both tones, and the zero-lag correlation between the two sectors is 0.058 — there is no instantaneous following for a static read to capture. A static gain for this system is a price of the stationary family only; it is not the dynamical coupling.

## 1. Introduction

Stationary families of scalar-field lumps [1, 2] are routinely characterised by relations between their stationary properties: how the internal frequency changes as the field's spatial energy changes, for example. Such relations are exact statements about the stationary family. They are sometimes also used, implicitly, as statements about dynamics — as if the lump, when perturbed, moves along the stationary family. This paper tests that implicit step in one concrete system, with both reads performed on the same model, the same solver, and the same lump, and with the decision criteria fixed before the dynamical run was performed.

## 2. Model and method

The model is a classical scalar field with mass parameter m = 1, self-coupling λ = 1, and field-damping coefficient 0.5, evolved with a validated radial solver. The stationary lumps of this frozen model are identified as Q-balls in [3]. The reference lump is the stationary solution at internal frequency ω₀ = 0.85, with energy E₀ = 337.6348 and charge Q₀ = 365.4534 at t = 0 (agreement with the stationary solver: relative errors 1.9 × 10⁻⁵ in E and 1 × 10⁻¹² in Q; control-arm drift over the run of 1.2 × 10⁻⁸ in E and 1.7 × 10⁻¹² in Q).

Two reads of the bend–tick coupling were compared. The static read computes G_stat = (Δω/ω)/(ΔE_grad/E_grad) across stationary lumps of the frozen family. The dynamic read applies small perturbations (ε = ±0.05) to the reference lump, evolves the system, and measures the gain G_dyn at the bend sector's dominant tone, together with the spectral content and zero-lag correlation of the bend and tick time series. Control (unperturbed) arms price the noise floors; the criterion for a verdict — |G_dyn − G_stat| exceeding three times the priced gain scatter — was fixed in advance.

## 3. Results

The perturbation produces a genuine exchange between channels. The slosh amplitude is 1.467 × 10⁻³ of the total energy in the positively perturbed arm, 186 times the control floor; the bend spectral peak stands 172 times the control floor. The negatively perturbed arm corroborates (slosh amplitude 1.233 × 10⁻³).

The static read gives G_stat = −0.0697 (centred estimate; the two one-sided pairs give −0.048 and −0.126). The dynamic read gives |G_dyn| = 0.321 at the bend tone f_b = 0.1093. The difference, 0.391, exceeds the pre-registered threshold 3σ_gain = 0.312 (σ_gain = 0.104, priced from half-split scatter and resolution arms). The static price is therefore about 4.6 times too small against the centred static gain, and about 2.5 times too small against even the largest one-sided static gain. The phase at f_b is approximately π: the direction (anti-phase) agrees with the static gain's negative sign. The size is wrong, not the direction.

The time series show why. The zero-lag correlation between bend deviation and tick deviation is 0.058 in the positively perturbed arm (0.061 and 0.125 in the resolution and negatively perturbed arms): the tick does not follow the bend cycle by cycle. The two sectors oscillate at different dominant tones — bend at f = 0.1093, tick at f = 0.0900 (FFT resolution 0.00645; the separation is about three bins, and both tones are reproduced in the resolution arm with control floors near 10⁻⁶). Both signals carry both tones (cross-amplitudes 0.0019 and 0.00076): the system is two coupled tones beating, not one quantity tracking another. A static read has no frequency axis and no time axis, and structurally cannot represent this.

## 4. Scope and limitations

The result is established for the single-lump breathing sector of this model, at ω₀ = 0.85 with ε = ±0.05 perturbations, under the radial instrument. It is a statement about this model, not about any physical clock. One arm of the study is unresolved: the phase lag between the sectors could not be priced (the lag scatter, 3.50 rad, is large precisely because the tick's power sits at its own tone rather than at the bend tone), and no lag value is claimed. Any lag measurement in this system must fit each sector at its own tone first.

## 5. Conclusion

For this system, the static and dynamical reads of the same coupling disagree by a factor of about 4.6, beyond the priced scatter, and the disagreement has an identified mechanism: two distinct coupled tones with no instantaneous following. Static gains in this model family should be reported as prices of the stationary family only, never as the dynamical coupling.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.

[2] T. D. Lee and Y. Pang, "Nontopological solitons," Physics Reports 221 (1992) 251–350.

[3] S. Krieger, binding-well paper (Q-ball identification and the confirmed finite-separation well), Zenodo, doi:10.5281/zenodo.23940829.

## Data availability

The run code, full time series, and numerical records for this study are retained by the author and available on request.

## Code availability

The simulation code behind the runs reported here is publicly available in the repository sttaz-qball-binding on GitHub: https://github.com/skylerk55/sttaz-qball-binding
