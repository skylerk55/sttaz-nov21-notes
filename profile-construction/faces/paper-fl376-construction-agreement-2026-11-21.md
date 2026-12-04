# Profile-Construction Agreement Fails at High Tone: A Numerical Note

**Skyler I. K. Krieger**

## Abstract

Two independent constructions of the same stationary scalar-field lump profile — an extended solve and a frozen-spline construction — are compared across internal frequency ω ∈ {0.85, 0.90, 0.95} and two grid spacings. The constructions agree to 6.94 × 10⁻⁹ at ω = 0.85 and 2.370 × 10⁻⁶ at ω = 0.90 (at dx = 0.15), but disagree by 1.890 × 10⁻⁴ at ω = 0.95 — about 3.8 times the 5 × 10⁻⁵ agreement criterion — on both meshes (1.900 × 10⁻⁴ at dx = 0.30, 1.890 × 10⁻⁴ at dx = 0.15). The disagreement is therefore not a mesh artefact; it lives in the core profile, the tail being exonerated separately at 2.06 × 10⁻⁶. The practical consequence is a floor on numerical hygiene: no agreement criterion tighter than about 1.9 × 10⁻⁴ can be imposed on profile-based measurements at ω = 0.95 in this construction family.

## 1. Method

Profiles of the stationary lump [1–3] were constructed by two routes: an extended-solve route and a frozen-spline route, on the full grid ω ∈ {0.85, 0.90, 0.95} × dx ∈ {0.30, 0.15}. The comparison instrument was validated against the production construction path at agreement ≤ 5.1 × 10⁻¹⁶ before use. The agreement criterion (spread ≤ 5 × 10⁻⁵) was fixed in advance.

## 2. Results

Priced spread between the two constructions at dx = 0.15:

| ω | spread | criterion | word |
|---|---|---|---|
| 0.85 | 6.94 × 10⁻⁹ | 5 × 10⁻⁵ | agreement |
| 0.90 | 2.370 × 10⁻⁶ | 5 × 10⁻⁵ | agreement |
| 0.95 | 1.890 × 10⁻⁴ | 5 × 10⁻⁵ | disagreement |

At ω = 0.95 the spread is essentially unchanged under refinement (1.900 × 10⁻⁴ at dx = 0.30 → 1.890 × 10⁻⁴ at dx = 0.15), which rules out a mesh artefact; a separate tail comparison (2.06 × 10⁻⁶) localises the disagreement to the core profile.

## 3. Conclusion

Profile construction in this family is trustworthy to better than 10⁻⁵ at ω ≤ 0.90 and is not trustworthy at the 5 × 10⁻⁵ level at ω = 0.95, for a reason located in the core profile rather than the mesh or the tail. Measurement criteria at high tone must be set no tighter than about 1.9 × 10⁻⁴, or the construction disagreement will be mistaken for signal.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.

[2] T. D. Lee and Y. Pang, "Nontopological solitons," Physics Reports 221 (1992) 251–350.

[3] S. Krieger, binding-well paper (Q-ball identification and the confirmed finite-separation well), Zenodo, doi:10.5281/zenodo.23940829.

## Data availability

The construction code, comparison records, and checkpointed outputs are retained by the author and available on request.

## Code availability

The simulation code behind the runs reported here is publicly available in the repository sttaz-qball-binding on GitHub: https://github.com/skylerk55/sttaz-qball-binding
