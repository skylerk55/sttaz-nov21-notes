# MANIFEST — two-tone-exchange

**Paper:** Static Reads Misprice a Dynamical Coupling: A Two-Tone Exchange in a Classical Scalar-Field Lump
**DOI:** 10.5281/zenodo.24427119
**Date of record:** Nov 21, 2026 (Zenodo deposit)
**Staged:** Dec 3, 2026 — staging only, NOT pushed to GitHub.

## Verification basis
RESULTS-fl377 (filed VB-R137) was judged from fl377-build/fl377_numbers.json + fl377_spectral_supplement.json, and BUILD-FL377 names fl377_dynamic.py as the runner; its numbers (G_stat=-0.0697, |G_dyn|=0.321, tones 0.1093/0.0900, zero-lag r=0.058) match the paper exactly.

## Run instructions
See design face (DESIGN-fl377 in faces/). Runner fl377_dynamic.py: arms CTRL / PERT+ (1.05f) / PERT- (0.95f) / RES (dr=0.10), T=160, checkpointed per arm in fl377_state.json (not staged - output state).

## Code files staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `code/fl377_dynamic.py` | `/home/hatch/workspace/research/sttaz-v2/fl377-build/fl377_dynamic.py` | 10668 | `6b963c307dc4d2428949990c3a6910719bee7b6b89862bd3d7fa4c9dd5ea581e` |

## Design / results faces staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `faces/paper-fl377-dynamic-instrument-2026-11-21.md` | `/home/hatch/workspace/your_files/paper-fl377-dynamic-instrument-2026-11-21.md` | 6273 | `8ccd96c7338f8154de02fa5b6714871af41677669a656a1c7003eae98cc16332` |
| `faces/DESIGN-fl377-dynamic-instrument-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-fl377-dynamic-instrument-2026-11-20.md` | 8263 | `687b33e2666844a3b7f61ad927706209272dbe5c5b2169afc11602d7909f947f` |
| `faces/RESULTS-fl377-dynamic-instrument-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl377-dynamic-instrument-2026-11-20.md` | 4551 | `85422abff47a5533ce78d47196d38e147b1cd8f5c23f28253085f35574d4632f` |
| `faces/BUILD-FL377.md` | `/home/hatch/workspace/research/sttaz-v2/fl377-build/BUILD-FL377.md` | 1326 | `0ad349644087832e295c362ec54bf95f6ba8e8d6ecd40e52ca8f5737f3fa8b65` |

## Secret scan
Every staged file was scanned for KEY/TOKEN/SECRET/PASSWORD assignment patterns, bearer/GitHub/AWS token shapes and private-key blocks: **no hits, no files excluded** in this folder. (One benign word match elsewhere in the tree: the phrase 'no heavy token' in saddle-value/faces/BUILD-FL335.md - not a credential.)

## Notes
Single self-contained runner (adapted copy of the step2_time_evolution.py radial machinery, per BUILD-FL377); no separate solver file is imported.
