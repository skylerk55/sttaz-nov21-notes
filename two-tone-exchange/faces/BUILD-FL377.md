# BUILD — FL-377 dynamic instrument test (Nov 20, 2026)

Design + bars frozen BEFORE any run:
`DESIGN-fl377-dynamic-instrument-2026-11-20.md` (this directory's
parent). Runner: `fl377_dynamic.py` (adapted copy of the
step2_time_evolution.py radial machinery; original read-only,
official-solver convention V(s)=s−s²+0.5s³, ω₀=0.85).

Arms CTRL / PERT+ (1.05f) / PERT− (0.95f) / RES (PERT+ at dr=0.10),
T=160, reads every 0.5, analysis window t∈[5,160]. State
checkpointed per arm (`fl377_state.json`, temp+rename) so a killed
run resumes arm-by-arm. Static comparator (ω∈{0.80,0.85,0.90}
stationary profiles + G_stat) computed in the same build.

Queue discipline: registered Master Flush List §5 as FL-377
(after FL-376) and entered in `kaggle-launch-queue.md` as READY,
staged behind the 1.4131 own-ratio heavy bench (soup14131 bench1,
started ~15:13 CST) for the heavy slot. The FL-377 run starts
only after that bench process clears (verified by process check),
per the one-heavy-job rule. FL-377 itself is LIGHT class
(radial 1-D; peak RSS recorded in fl377_numbers.json).

Equivalence note (design §0): FL-367 (pair ring-exchange,
Kaggle, unpriced, unlaunched) is NOT this test and is untouched;
FL-377 scopes to the single-lump breathing sector and prices the
static-vs-dynamic instrument comparison.
