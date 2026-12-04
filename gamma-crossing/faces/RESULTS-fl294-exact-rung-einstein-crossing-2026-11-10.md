# RESULTS — FL-294: a rung exactly at the gravity crossing G* = 0.0056214, on a branch-certified ladder (PHYSICS)

**Verdict: AT EINSTEIN** (frozen grammar, DESIGN-fl294 §5).
Filed as **VB-R73**. Run + judged Nov 10, 2026, 17:10 CST
(17:06 hourly check; build completed by that check after the
commissioning lane's build stalled at the ~16:19 CST VM restart
with only the driver landed; smoke PASS, full run completed in
the same check, judged in the same check from
`fl294-build/fl294_numbers.json`).

## The headline number

- **A(G* = 0.0056214) = +6.95×10⁻⁷** — |A| ≤ the frozen
  Einstein-point bar 1.3×10⁻⁴ by a factor of ~187.
  **γ(G*) = 0.99999931.**
- The rung is a full solve at exactly G*, reached by the
  solver's own continuation chaining — no G value interpolated
  anywhere in this item.

## Gates (§3 — all PASS)

- Gate 0 exact: A = 0.061245, γ = 0.942289.
- Gate 1: all seven documented rungs PASS (lapse identity
  incl.); record-free checks PASS at all ten undocumented
  rungs; ω_phys(G*) = 0.773120, monotone between the anchors.
- Gates 2/3 at every scored rung: Gate 2 |ΔA| ≈ 4.6×10⁻⁶
  (bar 0.002); Gate 3 identity residuals ~10⁻¹⁴ (bar 1.0).
- Endpoint identity (§4(d)): A(0.0056) = +0.000278 vs judged
  +0.000278 (|ΔA| = 1.14×10⁻⁷); A(0.0057) = −0.001020 vs
  judged −0.001020 (|ΔA| = 3.18×10⁻⁷); bar 0.002. The anchors
  bracket A = 0 exactly as judged.

## Branch-identity certification (§4 — PASS, all clauses)

- (a) Seed discipline: every scored profile from the §2
  continuation-chained generation.
- (b) Profile continuity: all seven consecutive window pairs
  PASS D_step ≤ 0.05 — honest scale (0.00461–0.00477 per
  0.0001 step; 0.0244 for the 0.0005 step 0.005→0.0055);
  the G* steps read 0.00102 (0.0056→G*) and 0.00372 (G*→0.0057).
- (c) Independent reproduction: a second, fresh-process
  generation reproduces the headline rung exactly —
  A_gen2 = 6.948×10⁻⁷, |ΔA| = 0.0 (bar 0.002), profile
  D = 0.0 (bar 0.02). (Deterministic solver, identical tuple:
  exact reproduction is the expected landing, recorded as-is.)
- (d) Anchor identity: PASS (above).

## The slide cap does not fire

Matched-ω control at G* ADMITTED via the FD route (BVP route
failed on the mesh-node cap, the standing failure mode):
A_flat(ω_phys(G*)) = 0.054097, **Δ_shape = −0.054097** — far
outside the ±0.002 slide band. The movement at G* is gravity's
reshaping, not the frequency slide.

## Full scored table

| G | ω_phys | A | γ | Δ_shape | status |
|---|--------|---|---|---------|--------|
| 0.0056 | 0.773328 | +0.000278 | 0.999722 | −0.053910 | PRICED (anchor) |
| **0.0056214** | **0.773120** | **+0.00000069** | **0.99999931** | **−0.054097** | **PRICED — AT EINSTEIN** |
| 0.0057 | 0.772363 | −0.001020 | 1.001021 | −0.054786 | PRICED (anchor) |

## Claim scope (design §5, inherited verbatim)

This is a statement about the γ read on gravity-shaped
profiles inside this model — not a claim that the model's
gravity is correct, not a PPN γ, not a statement about
nature. Read B caveat attached, per the programme's standing
candidate-hit rules.

## Pattern label

**UNEXPECTED at full strength, in the direction the line
predicted:** FL-267 §6 stated in advance that AT EINSTEIN was
the unlikely branch (the bar is narrower than the local
A-slope per 0.0001 step). The interpolated zero, when actually
solved as a rung on a certified branch, lands at
|A| = 6.9×10⁻⁷ — the interpolation was accurate to ~10⁻⁷ in
A. What would kill it: an independent-code reproduction
failing to land inside the bar at G*, or a branch-identity
failure under a different certification route. What would
confirm it further: the parallel track's J-fabric A(G) ladder
pricing its own crossing, and the deferred light/time-sector
reads (Skyler deferred those Nov 10 — not bundled here).

Parents VB-R41 / VB-R68 stand unaltered. No follow-up is
auto-queued from this verdict; any successor waits for
discussion per the two-box rule.
