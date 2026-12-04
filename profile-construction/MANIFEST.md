# MANIFEST — profile-construction

**Paper:** Profile-Construction Agreement Fails at High Tone: A Numerical Note
**DOI:** 10.5281/zenodo.24427331
**Date of record:** Nov 21, 2026 (Zenodo deposit)
**Staged:** Dec 3, 2026 — staging only, NOT pushed to GitHub.

## Verification basis
BUILD-fl376 names the package as fl376-build/fl376_compute.py (design DESIGN-fl376); RESULTS-fl376 reports spreads 6.94e-9 (w=0.85), 2.370e-6 (w=0.90), 1.890e-4 (w=0.95) at dx=0.15 - matching the paper - and validates the harness against validate14131_amd4.total_energy at <=5.1e-16 before any dx=0.15 cell ran.

## Run instructions
See design face (DESIGN-fl376 in faces/). Runner: fl376_compute.py, local desk, venv python, ~25 s total compute (per RESULTS-fl376). It imports validate14131_amd4 (the A4reg/B4 constructions) unmodified; that module imports validate14131.py and census14131.py - the full dependency chain is staged in code/.

## Code files staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `code/fl376_compute.py` | `/home/hatch/workspace/research/sttaz-v2/fl376-build/fl376_compute.py` | 6616 | `4b69587d80f1524fc6436552be9f9101e28e1c57274fe97a9ecb1056ea998f42` |
| `code/validate14131_amd4.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-14131-check/validate14131_amd4.py` | 13116 | `476c6a640e75a30fcdffb188e968c3ddb95c9f4bdf418db5d22b04de8f962d1b` |
| `code/validate14131.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-14131-check/validate14131.py` | 11274 | `386b1f48a721383a9fc12211d244ab2a5f5254ae22fac26df97faa5cf88169f9` |
| `code/census14131.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-14131-check/census14131.py` | 5179 | `8254ec9e0b7c69fb9a735e09d21cc46446b965b17ccee576de92e1ae3cafc367` |

## Design / results faces staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `faces/paper-fl376-construction-agreement-2026-11-21.md` | `/home/hatch/workspace/your_files/paper-fl376-construction-agreement-2026-11-21.md` | 2994 | `1890c5a869d8ec3a3830ad92eaaf5fc131581cb9f913b03ebcd403a568e56e2f` |
| `faces/DESIGN-fl376-construction-agreement-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-fl376-construction-agreement-2026-11-20.md` | 2579 | `bf15de1ff5707439e92ec34d848fe8069253eb6afb3ac857ded9c2957b88146b` |
| `faces/RESULTS-fl376-construction-agreement-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl376-construction-agreement-2026-11-20.md` | 3717 | `b401d5eed4bbbb5db8e0fc956cd4e6d8d5f669347f3e4d56793326600ec04e13` |
| `faces/BUILD-fl376-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/BUILD-fl376-2026-11-20.md` | 961 | `9a2fe366e9dd3e319a1f8acdf9eca4bc46b8930576a244c575650d94f2f39802` |

## Secret scan
Every staged file was scanned for KEY/TOKEN/SECRET/PASSWORD assignment patterns, bearer/GitHub/AWS token shapes and private-key blocks: **no hits, no files excluded** in this folder. (One benign word match elsewhere in the tree: the phrase 'no heavy token' in saddle-value/faces/BUILD-FL335.md - not a credential.)

## Notes
The validate14131*/census14131 files are STTAZ-model 1.4131-check machinery (the frozen construction family for this model), NOT Yang-Mills files; no Yang-Mills code is staged anywhere in this tree.
