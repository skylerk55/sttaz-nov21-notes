# Merger Chronology of a Scalar-Field Lump Pair: Lock First, Saddle Last, and a Halt at Finite Separation

**Skyler I. K. Krieger**

## Abstract

The approach and merger of a mirror pair of scalar-field lumps is reconstructed from the run's diagnostic prints, in the order events actually occur. Phase lock and tone identity between the two lumps are already exact at the earliest analysed block (centre t = 74). The central crest appears at t = 76. Saddle filling — the field between the lumps rising toward the lumps' level — is the last event: it begins late (0.075 at t = 120), passes 0.80 sustained from t = 130, and 0.95 sustained only from t = 144. The lumps' charge centres reach a minimum separation of 2.985 at t ≈ 164 — about ten times the grid spacing — and then rebound, reaching 4.63 by t = 176, with the field amplitude bounded throughout. In this configuration, compression does not proceed to a point: it halts at finite separation and reverses.

## 1. Introduction

When two self-bound field lumps merge, several distinct things happen: their internal oscillations can synchronise, a shared crest can form between them, the intervening field can fill in, and their centres can converge. These events are often treated as one process. The diagnostic record of a single well-instrumented run allows them to be separated in time, and this paper reports that ordering, together with the closest-approach behaviour of the pair.

## 2. Data and method

The analysis uses the diagnostic prints of a mirror-pair run in a frozen classical scalar-field model [1, 2] (m = 1, λ = 1, field-damping coefficient 0.5; grid spacing dx = 0.3), cross-checked at t = 0 (total energy E = 3907.281, charge-centre separation 6.5718, maximum field amplitude 2.0248) and at the final print (E = 993.471). All quantities below are read from those prints by an extractor validated on synthetic cases; no quantity was re-simulated for this analysis.

## 3. The ordering

**Lock and tone identity are first.** At the earliest analysed block (centre t = 74), the phase difference between the lumps is already zero to within 8.9 × 10⁻¹⁷, and the two lumps share one tone across the whole earliest segment. Synchronisation is not a late stage of the merger; it precedes every structural event measured here.

**The central crest appears at t = 76**, shortly after the first analysed block.

**Saddle filling is last.** The saddle read is 0.075 at t = 120, reaches 0.80 sustained from t = 130, and 0.95 sustained only from t = 144. Transient saddle crossings near t = 74 are not the connectivity event; the sustained filling belongs to the final window of the run.

**Centre convergence is unfinished at the run's end — because it reversed.** The charge-centre separation falls to a minimum of 2.985 at t ≈ 164 and then increases: 4.6311 by t = 176 and 4.4375 at t = 180.

## 4. The halt

The minimum separation, 2.985, is about ten times the grid spacing (dx = 0.3), so the halt is not a grid artefact. The centre amplitude remains bounded for the whole post-approach record: max|φ| lies in [0.87, 1.3571] for all t ≥ 20, against 2.0248 at t = 0 — no amplitude blow-up accompanies the closest approach. Under the criteria registered before this analysis, the landing is: compression halts at finite separation, and the pair rebounds.

One quantity could not be extracted. On the approach segment, total and masked energies both fall as separation falls — a monotonic drain dominates every segment — so no compression-cost exponent can be separated from the drain in these prints. A naive log–log slope (0.022) was computed and rejected as meaningless under that confound; pricing the cost of compression requires a drain-subtracted instrument, which these prints do not provide.

## 5. Scope

These results describe one configuration — the mirror pair studied here — read from its diagnostic prints. The halt is not a general singularity theorem for the model, and no claim is made about other configurations or about the corresponding single-lump question, which is a separate measurement.

## 6. Conclusion

In this merger, synchronisation is the first event and structural filling the last, and the pair's approach stops at a finite separation roughly ten grid units wide and reverses, with bounded amplitude throughout. The chronology, not any single end-state, is the result: the events that constitute a merger in this model are separated in time by most of the run's duration.

## References

[1] S. Coleman, "Q-balls," Nuclear Physics B 262 (1985) 263–283.

[2] S. Krieger, collision paper, Zenodo, doi:10.5281/zenodo.23940888.

## Data availability

The diagnostic prints, extractor, and analysis records for this study are retained by the author and available on request.

## Code availability

The simulation code behind the runs reported here is publicly available in the repository sttaz-qball-binding on GitHub: https://github.com/skylerk55/sttaz-qball-binding
