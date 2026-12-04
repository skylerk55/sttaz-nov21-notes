# FL-377 — The dynamic instrument test: does a time-resolved read catch
# a space↔time exchange that the static read of the SAME system misses
# or misprices? (PHYSICS; Skyler-designed Nov 20, 2026, live call)

**Origin:** Skyler, live voice call Fri Nov 20, 2026 ~15:13–15:14 CST.
His question, in substance: if space and time communicate
*dynamically* in his model, are we using static instruments that
can't catch the trade? His order: "find out. Let's get a dynamic
test going." Follow-up seconds later: "once you get it, get it
queued up and ready to run."

**Status of this file:** DESIGN + BARS FROZEN before any FL-377 run
(Nov 20, 2026). Nothing below may be changed after the run starts.

## 0. Relation to FL-367 — equivalence check (required, on the face)

FL-367 (ring-exchange, registered in the mutual-damping suite) asks
whether bend and tick trade energy back and forth in a *perturbed
pair* on the leg-E 3D driver, with ALL bars UNPRICED, ~9 h/arm
Kaggle-class, NOT launched, and its build still owes FL-364's
flux-print requirement. FL-367 is a *dynamics-existence* test on a
pair. FL-377 is a different question on a different system with a
different instrument: an *instrument-comparison* test — static read
vs dynamic read of the SAME single lump, same run — on the
validated radial evolution machinery (`step2_time_evolution.py`
lineage, official-solver convention), desk-scale, with an in-build
control licence that prices its noise. FL-377 does NOT replace,
duplicate, or pre-judge FL-367; a landing here scopes to the
single-lump breathing sector and is one priced input FL-367's
licence can use. FL-367 stays registered and gated exactly as
before. The desk form of the pair question remains QC-dead
(no judged dynamical pair bend+tick series exists — that is
FL-367's reason to exist); the single-lump form survives because
the radial evolution instrument is validated and fast.

## 1. System and instrument

Frozen model, official convention (sttaz_v2_official_solver.py):
V(s) = m²s − λs² + γs³, m = λ = 1, γ = 0.5, φ = f(r)e^{iωt}.
Base lump ω₀ = 0.85. Radial velocity-Verlet evolution exactly as
`step2_time_evolution.py` (read-only; adapted copy in fl377-build):
R = 40, dr = 0.05, dt = 0.4·dr, profile from solve_bvp on [0,40].

Arms (all registered here, run-all):
- **CTRL** — unperturbed start (φ₁ = f, φ̇ = (0, ω₀f)). Prices the
  instrument noise floor for every dynamic quantity below.
- **PERT+** — amplitude-scaled start f → 1.05·f, φ̇ consistent
  (π₂ = ω₀·1.05f). Excites the breathing sector.
- **PERT−** — f → 0.95·f, same construction. Sign-symmetry arm.
- **RES** — PERT+ repeated at dr = 0.10 (dt = 0.4·dr). Prices the
  resolution contribution to every dynamic read.

Run length T = 160, reads every Δt_out = 0.5 (321 samples/arm).
Analysis window t ∈ [5, 160] (initial transient excluded, frozen).

## 2. Quantities read (per sample, per arm)

Channel energies (4π∫·r²dr, official energy density split):
- E_kin(t) = ∫|φ̇|² — the TIME-side channel (field momentum).
- E_grad(t) = ∫|∇φ|² — the SPACE-side / bend channel.
- E_pot(t) = ∫V(|φ|²); E_space ≡ E_grad + E_pot; E_tot, Q(t).
Tone (tick) read, norm-weighted global instantaneous frequency:
- ω_inst(t) = ∫(φ₁φ̇₂ − φ₂φ̇₁)r²dr / ∫|φ|²r²dr.
  t=0 diagnostic (frozen check): CTRL ω_inst(0) must equal ω₀ to
  print precision, and CTRL E, Q must reproduce the official
  solver's stationary E, Q for ω = 0.85 within 0.5% — else the
  build is VOID and nothing is judged (FL-146 cross-check).
Bend proxies: x(t) = E_grad/⟨E_grad⟩ − 1 (primary);
x_R(t) = R_rms/⟨R_rms⟩ − 1 (companion, reported).
Tick deviation: y(t) = ω_inst/⟨ω_inst⟩ − 1.

## 3. The static read of the SAME system (computed in the same build)

(a) Snapshot read: channel fractions and ω_inst at t = 0 only —
what a static instrument sees.
(b) Static gain: from stationary profiles at ω ∈ {0.80, 0.85, 0.90}
(official solver), G_stat = (Δω/ω)/(ΔE_grad/E_grad), centred
0.80–0.90 pair primary, side pairs reported. The static picture
built from frozen lumps predicts: tone follows bend
*instantaneously* (lag ≡ 0) with gain G_stat, and a stationary
lump's channels never trade (exchange amplitude ≡ 0).

## 4. Dynamic reads and noise pricing (in-build licence, frozen)

- Breathing frequency f_b: dominant FFT peak of x(t) on the
  analysis window (Hann, detrended), PERT+ primary.
- At f_b: complex spectral amplitudes x̂, ŷ ⇒ dynamic gain
  G_dyn = |ŷ|/|x̂| and phase lag φ_lag = arg(ŷ·conj(x̂))
  (positive = tick lags bend, stated convention).
- Channel exchange: Pearson r(E_kin, E_space) on the window;
  slosh amplitude A_slosh = std(E_kin)/⟨E_tot⟩; spectral peak
  ratio of x at f_b vs CTRL's spectrum at the same f_b.
- Priced errors (frozen recipe): σ from (i) CTRL values of the
  same statistics (noise floor), (ii) half-split scatter of the
  PERT+ series (two halves' G_dyn / φ_lag difference /√2),
  (iii) |base − RES| differences. σ_gain, σ_lag = quadrature of
  the applicable terms; every bar below is stated against these.

## 5. Frozen bars and landing grammar

Validity gates (fail ⇒ UNRESOLVED, instrument, fail-closed):
CTRL |ΔE|/E and |ΔQ|/Q drift ≤ 1% over the run; PERT arms'
E change over the analysis window ≤ 2%; t=0 diagnostics pass.

EXCHANGE (a real dynamic channel trade exists in this sector):
iff r(E_kin, E_space) ≤ −0.80 AND A_slosh ≥ 10× CTRL A_slosh
AND x-spectrum peak at f_b ≥ 10× CTRL spectral level at f_b,
on PERT+ (PERT− corroboration reported, sign of x/y flipped
expectation noted, not a separate bar).

CORE JUDGEMENT — does the dynamic read show an exchange the
static read of the same system does NOT show or shows wrongly?
- **YES** iff EXCHANGE passes AND ( |G_dyn − G_stat| > 3σ_gain
  OR |φ_lag| > max(0.30 rad, 3σ_lag) ). (A static instrument
  cannot represent a lag at all; a priced non-zero lag is by
  itself a YES on the "misses" half.)
- **NO** iff EXCHANGE fails on both PERT arms (no trade exists
  in this sector for a static read to miss), OR EXCHANGE passes
  and G_dyn sits within 3σ_gain of G_stat AND |φ_lag| ≤
  max(0.30 rad, 3σ_lag) (static prices this sector correctly).
- **UNRESOLVED** iff any validity gate fails, or the priced
  errors are too large for the 3σ lines to separate the rivals
  (stated numerically on the RESULTS face).

Scope fence: in-model only (FL-319 §1 fence). No real-world
time-dilation/gravity claim. Skyler's "time and gravity are the
same thing" is carried as his hypothesis, not a landing.

## 6. QC statement

PASS. (i) Rivals distinct and each teaches: YES ⇒ every static
gain in the record (FL-319/365/366 family) is suspect as a
*dynamical* price and FL-367's licence must carry a lag term;
NO ⇒ the static programme's prices stand for this sector and
the dynamic worry is answered where it was asked. (ii) The
instrument separates them: control + resolution + half-split
pricing against 3σ lines, with the lag channel having no static
counterpart at all. (iii) Everything needed exists: validated
radial evolution + official profiles on disk; no new driver.

## 7. Estimates

ESTIMATE build 1–2 h desk (basis: step2 driver exists and runs
this grid class in minutes; work is the channel/tone reads +
static comparator + judge). ESTIMATE run < 30 min desk total,
all four arms (basis: step2's T=100 / 5000-step run on the same
grid; FL-377 is 4 arms × 8000 steps of the same O(N) update).
Lane: home/desk, LIGHT class (peak RSS expected < 200 MB —
radial 1-D arrays), but CPU-serialised behind the running
1.4131 own-ratio heavy bench per the one-heavy-job rule; it
takes the heavy slot next, ahead of any Kaggle-class item,
because it is minutes-scale. Venue is desk, NOT Kaggle: the
radial instrument prices at minutes on this VM, and a Kaggle
slot would buy nothing (stated per the queueing instruction).

*Design frozen Nov 20, 2026. Registration: Master Flush List
§5 (Physics) as FL-377, directly after FL-376; run-queue entry
in `kaggle-launch-queue.md` (STTAZ launch queue) marked READY,
staged behind the 1.4131 own-ratio measurement for the heavy
slot.*
