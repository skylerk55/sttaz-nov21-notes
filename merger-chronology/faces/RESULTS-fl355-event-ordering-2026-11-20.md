# RESULTS — FL-355: event ordering — lock vs saddle vs tone (desk)

**Run:** Nov 20, 2026, STTAZ build lane B. MEASUREMENT ONLY —
this item re-judges nothing (FL-335 VB-R90, FL-336 VB-R95 stand);
adopting "lock = merged" is Skyler's definition decision (suite
design §0 fence). Judged-from-files per FL-146: FL-335's own
diagnostic products (`fl335-build/fl335_diag.json`,
`fl335_verdict.json`, over the FL-323 harvest) and the FL-336
harvest `fl336-build/harvest-v2/fl336_output.txt` (md5
11256a3168139ecb5e65998b9f7d12d2, matches RESULTS-fl336).
Cross-check: both read t=0 Q=3286.28, E=3907.281 (the frozen
configuration). Runner peak memory 11.8 MB (measured). Event
definitions + thresholds were frozen on `fl355-build/
BUILD-FL355.md` before the run; extractor selftest PASS
(`fl355_license.json`). Numbers: `fl355-build/fl355_numbers.json`.

## The ordering (measured)

| order | event | time | resolution / fence |
|---|---|---|---|
| 1 | **Phase lock (Δφ)** | already exact at first block, centre **t=74** (max \|Δφ\| over all 9 blocks = 8.9e-17, vs priced noise 0.0218) | windowed read opens t=70 — true lock time ≤74, unresolvable earlier |
| 1 (tie) | **Tone identity** | holds over the whole earliest segment **SEG-W [70,120)**, abs diff 0.0 ≤ PITCH_TOL 0.1 (also SEG-F, F1, F2) | segment resolution — no finer tone series exists; convergence ≤70 at that resolution |
| 2 | **Central crest appears** | first print **t=76** (track: 25 prints, mean −0.05, range 1.2, STATIONARY) | per-print, [70,150] |
| 3 | **Saddle filling (final window)** | ratio **0.075 at t=120** → sustained ≥0.80 from **t=130** → sustained ≥0.95 from **t=144** (final-window median 0.9439, max 0.9936) | per-print; sustained = never falls back below the edge afterwards |
| 4 | **Charge-centre convergence** | still running at T=150 (sep_CoC 7.7631); FL-336 continuation reaches its minimum **2.985 at t=164**, first ≤3.0 also t=164, then rebounds — **not finished at T=180** | per-print C2CEN |
| — | Driver peaks co-located | peak sep already 0.60 at t=150 and never below 0.60 in [150,180] (grid-scale double peak at centre) | per-print diag |

## Caveat carried on the face

The per-print saddle series (two strongest maxima, whichever
they are) shows transient crossings of 0.80/0.95 as early as
t=74, during the breathing era when the strongest pair is not
always the two side lumps. Those transients are NOT the
connectivity event: the registered connectivity read is the
final-window filling (row 3), which starts from a deeply
separated 0.075 at t=120. Both facts are in the numbers file;
neither is hidden.

## What the ordering says (measurement language only)

Lock and tone identity are the FIRST things in the record —
present from the moment the windowed read opens — while
connectivity (saddle filling) arrives a full window later and
charge-centre convergence is still unfinished at T=180. In the
factual core of Skyler's definition question: if "merged" is
read by connectivity, merger is the LAST event to arrive, not
the first; the lock precedes it by ≥56 t (t≤74 vs sustained
filling from t=130) on this configuration. Whether that makes
the lock the merger is Skyler's adoption call, not this item's.

**Fence (symmetry):** FL-335's configuration is exactly
mirror-symmetric, so Δφ=0 and tone identity are forced by
symmetry in this data; the ordering over connectivity is
unaffected by that fence, but the lock's *dynamical* nature
awaits FL-337 (not run; host-memory gated).

## P-10 arm — GATED, not run

P-10 has not completed and no P-10 harvest exists on disk
(build packages only). The Δφ/tone arm on P-10's harvest is
recorded as gated on P-10 completion + harvest in
`fl355-build/BUILD-FL355.md`; no P-10 number is reported here.
