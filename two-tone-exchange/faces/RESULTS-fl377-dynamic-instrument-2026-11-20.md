# RESULTS — FL-377: the dynamic instrument test (desk) — YES:
# the dynamic read shows an exchange the static read of the same
# system misprices; the lag arm is UNRESOLVED

**Run:** Nov 20, 2026, after the 1.4131 own-ratio heavy bench
cleared the slot (MemAvailable ~5.2 GB at launch; FL-377 peak
RSS 96.8 MB — light class). Judged from the item's own output
files per FL-146 (`fl377-build/fl377_numbers.json`,
`fl377_spectral_supplement.json`; bars frozen in
`DESIGN-fl377-dynamic-instrument-2026-11-20.md` before the run).
Filed as **VB-R137**.

## Validity (all gates PASS)

t=0 cross-check vs the official solver's stationary ω=0.85 lump:
ω_inst(0) = 0.850000 (err 1e-16), E₀ = 337.6348 vs record
337.6412 (rel err 1.9e-05), Q₀ = 365.4534 (rel err 1e-12).
CTRL drift: E 1.2e-08, Q 1.7e-12. PERT arms' E change over the
analysis window ≤ 9e-07. The instrument is the validated radial
evolution; nothing here is a machinery artefact at these levels.

## The exchange (frozen bar: PASSES)

A perturbed lump's channels genuinely trade in time: slosh
amplitude A_slosh = 1.467e-03 of E_tot on PERT+, **186× CTRL**
(7.9e-06); bend spectral peak at f_b **172× CTRL** floor.
(Priced honesty: r(E_kin, E_space) = −1.000 in every arm
including CTRL — with E_tot conserved to ~1e-07 that
anti-correlation is a tautology and carried NO weight in the
judgement; the bar stands on the two amplitude ratios.)
PERT− corroborates (A_slosh 1.233e-03, exchange grammar met).

## The core judgement — YES, and the mechanism is visible

Static read of the same system (same build): G_stat =
(Δω/ω)/(ΔE_grad/E_grad) across frozen lumps = **−0.0697**
(centred; side pairs −0.048 / −0.126), with the static
assumption that tone follows bend *instantaneously*.
Dynamic read at the bend tone f_b = 0.1093: G_dyn (magnitude)
= **0.321**, |G_dyn − G_stat| = 0.391 > 3σ_gain = 0.312
(σ_gain = 0.104, priced from half-split scatter 0.104 +
resolution difference 0.005). Per the frozen grammar: **YES —
the static read misprices this system's dynamical coupling,
by ~4.6× against the centred static gain (and ~2.5× against
even the largest side-pair gain), with the phase at f_b
sitting at ≈ π (anti-phase tendency, the static gain's
negative sign) — the size is wrong, not the direction.**

**Why, in the time series (the part no static read can see):**
the tick does not follow the bend cycle-by-cycle at all.
Zero-lag correlation between bend deviation x(t) and tick
deviation y(t) is **0.058** (PERT+; 0.061 RES, 0.125 PERT−) —
no instantaneous following. The two sides oscillate at
*different dominant tones*: bend at **f = 0.1093**, tick at
**f = 0.0900** (FFT resolution 0.00645; separation ≈ 3 bins;
RES reproduces both: bend 0.1096, tick amplitude at 0.0900 =
0.00128 vs PERT+ 0.00131, CTRL floor ~1e-06). Both signals
carry both tones (cross-amplitudes 0.0019 / 0.00076) — two
coupled tones beating, not one quantity tracking another.
A static snapshot, or any static gain, structurally cannot
represent that: it has no frequency axis and no time axis.

## What is NOT claimed (fences, on the face)

- **Lag arm: UNRESOLVED.** σ_lag priced at 3.50 rad (half-split
  phases at f_b are unstable exactly because the tick's power
  sits at its own tone, not at f_b) — the frozen lag line
  (max(0.30, 3σ) = 10.5 rad) is not crossed and NO lag value is
  reported as measured. The lag question transfers to FL-378's
  dynamic arm (crowd stations, cross-correlation in the time
  domain) and FL-367, with this result as their warning: fit
  each side at its own tone first.
- Scope: single-lump breathing sector, radial instrument,
  ω₀ = 0.85, ε = ±0.05 kicks. The pair/crowd dynamical sector
  (FL-367, FL-378) is untouched by this verdict.
- In-model only (FL-319 fence). No real-world clock claim.

## Consequence for the programme

Skyler's question is answered in his favour *for this sector*:
the static instruments were not merely imprecise here — the
dynamical coupling lives at two tones and zero instantaneous
correlation, a shape a static read cannot express, and its
effective size is ~4.6× the static price. Every static gain in
the FL-319/365/366 family should be read as a statics price
only, never as the dynamical coupling. FL-378's design already
carries the corrected method (own-tone fits, time-domain lag).

*Files: `fl377-build/fl377_dynamic.py`, `fl377_state.json`
(full time series, checkpointed per arm), `fl377_numbers.json`,
`fl377_spectral_supplement.json`, `BUILD-FL377.md`.*
