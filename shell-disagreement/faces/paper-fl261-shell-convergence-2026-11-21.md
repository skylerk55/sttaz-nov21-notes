# Shell Disagreement Is Not a Resolution Artefact: A Convergence Diagnostic in a Scalar-Field Model

**Skyler I. K. Krieger**

## Abstract

A shell-resolved excess profile of a scalar-field lump — the fraction of excess field quantity inside successive radii — was measured at two grid resolutions. The disagreement between shells does not shrink under refinement: the spread across shells is 0.3444 at dx = 0.30 and 0.3446 at dx = 0.20, with per-shell fractions moving by at most 0.0019 between the two resolutions. Under the criterion fixed in advance (the disagreement is a resolution artefact only if the finest-resolution spread falls to 0.10 or below), the radial dependence is a property of the solution inside the model, not of the numerics. The deliverable is the profile itself: at dx = 0.20, the excess fractions at r = 8, 10, 12 are 0.5204, 0.3703, and 0.1758.

## 1. Background

An earlier shell-resolved read of this lump found that different shells disagreed about the excess profile, and returned no verdict, because the disagreement might have been a resolution artefact. This diagnostic settles that instrument question: the same frozen read was applied at two resolutions, with the decision criterion fixed before the finer run.

## 2. Method

The lump is the stationary ω = 0.85 solution of the frozen model [1–3] (m = 1, λ = 1, field-damping coefficient 0.5). The finer leg (dx = 0.20) was evolved to t = 120.0 (2400 steps, final E = 336.507) across checkpointed sessions, each resume identity-verified; the analysis read was applied verbatim at both resolutions. Anchor gates passed exactly (dx = 0.30 band fractions 0.5636 and 0.4074 against the frozen anchors; t = 0 energy 336.793 against the gate value 336.7931). A third leg at dx = 0.15 was determined infeasible on the available hardware before launch (peak memory ≈ 39.6 GiB against 31.3 GiB) and was not run; the criterion was applied to the feasible ladder {0.30, 0.20}, as the design provided.

## 3. Results

Excess fractions by shell:

| shell | dx = 0.30 | dx = 0.20 |
|---|---|---|
| r = 8 | 0.5211 | 0.5204 |
| r = 10 | 0.3722 | 0.3703 |
| r = 12 | 0.1767 | 0.1758 |
| spread | 0.3444 | 0.3446 |

Refinement moves each shell fraction by at most 0.0019 and leaves the spread unchanged. The finest-resolution spread, 0.3446, is well above the pre-registered artefact threshold of 0.10.

## 4. Conclusion

The shell disagreement persists under refinement and is therefore a radial property of the solution in this model, not a numerical artefact. Any single-shell summary of this lump's excess profile is resolution-independent and wrong in the same way at both resolutions; the profile must be reported per shell, as tabulated here. This note settles the instrument question only; it makes no claim about the physical interpretation of the profile.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.

[2] T. D. Lee and Y. Pang, "Nontopological solitons," Physics Reports 221 (1992) 251–350.

[3] S. Krieger, binding-well paper (Q-ball identification and the confirmed finite-separation well), Zenodo, doi:10.5281/zenodo.23940829.

## Data availability

The run outputs, checkpoint records, and the frozen analysis read are retained by the author and available on request.

## Code availability

The simulation code behind the runs reported here is publicly available in the repository sttaz-qball-binding on GitHub: https://github.com/skylerk55/sttaz-qball-binding
