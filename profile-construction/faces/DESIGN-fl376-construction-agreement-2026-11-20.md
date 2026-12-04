# FL-376 — W-10 successor: 1.4131 profile-construction agreement test

**Origin:** Reciprocal re-read R-3 (Nov 20, 2026), which attributed
the Gate R0 bracket. Judged facts: record E(ω=0.95) = 116.7762573234668;
extended-solve construction reads 116.79257159061851 (+1.397e-4 rel);
frozen-spline construction reads 116.77038668079182 (−5.03e-5 rel,
this re-read; judged harvest recorded 116.7712). R-3 measurements:
the L=15 box corner tail (rr>20) carries only 2.06e-6 of the box
energy — the tail is EXONERATED; mesh is EXONERATED (Amendment 5,
<5.4e-10). The offset lives in the CORE profile representation:
re-solving the profile on the extended domain [0,45] shifts the
r≤20 profile enough to move E by +1.4e-4 relative, while the record's
own construction (solve on [0,20], frozen spline) reproduces the
record to ~5e-5.

**Question:** do the two profile constructions agree at R0 precision
(5e-5 relative) when compared like-for-like — same boxes, same
meshes, three frequencies — and if not, what is the priced
construction spread that any future 1.4131-class gate must carry as
instrument noise?

**Design (frozen-proposed):** constructions A4reg (extended solve)
and B4 (frozen spline), both from the judged Amendment-4 machinery,
unmodified. Grid: ω ∈ {0.85, 0.90, 0.95} × box L = 15 (registered)
× mesh dx ∈ {0.30, 0.15}. Reads: E per construction; ΔE/E per cell;
core (rr≤20) / tail (rr>20) split per R-3's method.

**Proposed bars (noise basis stated, FL-128):** AGREEMENT iff
|ΔE|/E ≤ 5e-5 in every cell on the finer mesh. The R-3 desk numbers
already price the construction spread at dx=0.30, L=15 (extended vs
frozen-spline, from r3_tail.json): ω=0.85: 8.7e-9 rel; ω=0.90:
2.39e-6 rel; ω=0.95: 1.90e-4 rel — i.e. the spread is strongly
ω-dependent and at ω=0.95 already exceeds the R0 bar by ~3.8×;
AGREEMENT at ω=0.95 is therefore not the expected landing, and the
test's product is the priced spread table either way. DISAGREEMENT
landing: no future 1.4131-class gate may be frozen tighter than the
measured spread at its ω.

**What this test does NOT do:** it does not re-judge Gate R0, does
not move the record value, and does not pick a canonical construction
for the programme — that choice, if the spread confirms, is a design
ruling for the next 1.4131-class registration.

**ESTIMATE:** build 2–3 h (basis: R-3 desk script ran the dx=0.30
cells in ~23 s total; the work is the dx=0.15 harness + checkpointing);
run <1 h desk (dx=0.15 box sums are the heavy part; measured in-process
at build). Venue: local desk.
