# BUILD — FL-355: event ordering — lock vs saddle vs tone (desk)

Design: `../DESIGN-phase-lock-merger-suite-2026-11-20.md` §4 FL-355
(registered Nov 20, 2026). Suite order position 1 (desk, first).
This item produces an ordering MEASUREMENT over existing judged
harvests. It re-judges NOTHING (FL-335 VB-R90 / FL-336 VB-R95 stand),
and adopting "lock = merged" from it is Skyler's definition decision
(suite design §0 fence), not this item's verdict.

## Inputs (FL-146: files on disk, fingerprints recorded in the run)

- `../fl335-build/fl335_diag.json` + `fl335_verdict.json` — FL-335's
  own diagnostic products over `../kaggle-harvest-2026-11-12-fl323/
  fl323_output.txt` (165,031 B; FINAL t=150 Q=1144.84 E=1042.751
  cross-checked at FL-335 judging time).
- `../fl336-build/harvest-v2/fl336_output.txt` — 214,513 B, md5
  11256a3168139ecb5e65998b9f7d12d2 (matches RESULTS-fl336 record).
- P-10 arm: **GATED** — P-10 has NOT completed and NO P-10 harvest
  exists on disk (only build packages `colab-p10-lifetime/`,
  `kaggle-p10-lifetime/`). The Δφ/tone measurement arm on P-10's
  harvest is recorded here as gated on P-10 completion + harvest;
  it is not run and no P-10 number is reported.

## Registered event definitions (frozen on this face BEFORE the run)

All thresholds are PRICED lineage constants, read off, never fitted:
Δφ LOCK_TOL 0.11 rad (FL-337, = 5× the licence Δφ noise 0.0218);
tone PITCH_TOL 0.1 (FL-335); saddle band edges 0.80 / 0.95 (frozen
classifier constants, FL-335 lineage).

- **E-LOCK** — first Δφ block (FL-335 D1, blocks over [70,150]) with
  |Δφ| ≤ 0.11; reported at block-centre time, with the fence that the
  windowed read opens at t=70, so the true lock time is ≤ that.
- **E-TONE** — earliest registered segment (SEG-W [70,120), SEG-F
  [120,150], F1/F2 halves) whose two window dominants differ by
  ≤ 0.1; reported at segment resolution (no finer tone series
  exists in the harvest products).
- **E-CREST** — first print of the central maxima track
  (|track mean| ≤ 1.0) in FL-335 D3's longest-tracks record.
- **E-SADDLE-080 / E-SADDLE-095** — first print in the D3 per-print
  saddle series (two strongest maxima) at which the ratio reaches
  0.80 / 0.95; plus, over the final window [120,150], the first
  print after which the ratio never falls back below the edge.
- **E-COC-MIN** (FL-336 continuation) — time of minimum C2CEN
  sep_CoC over [150,180], and first print with sep_CoC ≤ 3.0.
- **E-PEAK-CO** (FL-336) — driver peak separation at the first
  final-window print (t=150) and its minimum over [150,180].

## Licence

`fl355_ordering.py --selftest` plants synthetic series with known
crossing times and checks the extractors recover them exactly
(`fl355_license.json`). The event quantities themselves are read
off PRICED lineage series; event TIMES inherit the print/block
resolution stated per event — no new unpriced quantity is created.

## Run

`../venv/bin/python fl355_ordering.py` → `fl355_numbers.json`.
Desk-light (programme precedent 16–32 MB peak class).
