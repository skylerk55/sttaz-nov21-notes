# MANIFEST — merger-chronology

**Paper:** Merger Chronology of a Scalar-Field Lump Pair: Lock First, Saddle Last, and a Halt at Finite Separation
**DOI:** 10.5281/zenodo.24427194
**Date of record:** Nov 21, 2026 (Zenodo deposit)
**Staged:** Dec 3, 2026 — staging only, NOT pushed to GitHub.

## Verification basis
RESULTS-fl355-event-ordering (extractor fl355_ordering.py, thresholds frozen in BUILD-FL355) reproduces the paper's ordering verbatim: lock/tone exact at first block centre t=74, crest t=76, saddle 0.075 at t=120 -> >=0.80 sustained from t=130 -> >=0.95 from t=144, charge-centre minimum 2.985 at t=164 from the FL-336 continuation. RESULTS-fl372-compression-halts (FL-372 section of reread-2026-11-20/desk_light.py) gives the halt: min sep 2.985 at t~164, rebound 4.6311 by t=176, t=0 E=3907.281 / final E=993.471 - all matching the paper.

## Run instructions
See design faces (BUILD-FL355, DESIGN-mutual-damping-extensions §FL-372, DESIGN-fl336 in faces/). fl355_ordering.py reads FL-335's diagnostic products + the FL-336 harvest; desk_light.py's FL372 section re-reads FL-336's harvested prints. The underlying FL-336 Kaggle run's driver set and the FL-335 diagnostic set that produced those prints are staged under code/underlying-*/.

## Code files staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `code/fl355_ordering.py` | `/home/hatch/workspace/research/sttaz-v2/fl355-build/fl355_ordering.py` | 6825 | `412bc1d0d41c870a086f02cf5fca75d4c99f7394e120d961329f65514edf14b8` |
| `code/desk_light.py` | `/home/hatch/workspace/research/sttaz-v2/reread-2026-11-20/desk_light.py` | 10704 | `30d78a6d5547f0ca65cd8c4b1be25610897e3c212102495223d3f6c63c811515` |
| `code/underlying-fl336-run/t3same_omega_field336_ckpt.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/t3same_omega_field336_ckpt.py` | 27738 | `caa40a4e5a258a2ae20acdb98df0725c48094ca4b77941e90ae970deefa23909` |
| `code/underlying-fl336-run/phaseB2_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/phaseB2_bssn.py` | 29461 | `6c6c80c609ea7496bd8bdceed1a8e6c84c790edd319d9443712c5fdc2454d420` |
| `code/underlying-fl336-run/phaseB2nbopt_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/phaseB2nbopt_bssn.py` | 31299 | `4abd3b2784805b680401010dc367988fd914ca164de5a432b3ca6f2a5bef32ee` |
| `code/underlying-fl336-run/phaseB2_matter_reduction.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/phaseB2_matter_reduction.py` | 6818 | `bde22a07d3eebe46cf518ea7c9a04ad9c9f863f9849884d72f99cf04146bbe4d` |
| `code/underlying-fl336-run/p16field_classifier.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/p16field_classifier.py` | 4559 | `492f6bb1f37371d47c3dcfe3f9c4783e24f5d2aee5c8870f547ea81667a88bf1` |
| `code/underlying-fl336-run/fl336_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/fl336_analyze.py` | 18681 | `b54488de7892b65fce3ad6ceb86bb47a78781211f48fc99c76d1a3884a8084f5` |
| `code/underlying-fl336-run/make_notebook.py` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/make_notebook.py` | 11619 | `e11c86c753906bafd5ae0dc5deb27086350ab1524dd562496b52b84c97c46bd0` |
| `code/underlying-fl335-diagnostic/fl335_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl335-build/fl335_analyze.py` | 17637 | `d3547bfcc863fc3683e647415717b187dcea3a05e9edc6b8b1dea6e58c94618f` |
| `code/underlying-fl335-diagnostic/fl335_diagnostic.py` | `/home/hatch/workspace/research/sttaz-v2/fl335-build/fl335_diagnostic.py` | 7546 | `0c81a73823ff9137ec8f95ee41d08e41fb309866385abaef104108f760eb4a71` |

## Design / results faces staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `faces/paper-merger-chronology-halt-2026-11-21.md` | `/home/hatch/workspace/your_files/paper-merger-chronology-halt-2026-11-21.md` | 4999 | `e6c2a44b346084ed5b606b557de07db68622e7347b34ef7a8b841f5ed987908f` |
| `faces/RESULTS-fl355-event-ordering-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl355-event-ordering-2026-11-20.md` | 3797 | `040a696b6fa414a9a8d130f6aee902c631732a3f528cea0feaa9e5699b08c375` |
| `faces/BUILD-FL355.md` | `/home/hatch/workspace/research/sttaz-v2/fl355-build/BUILD-FL355.md` | 3084 | `4a3fdd99ca86c2d19cdb56afff3274eba475ac0acdd367f4182b65861b8ad90c` |
| `faces/RESULTS-fl372-compression-halts-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl372-compression-halts-2026-11-20.md` | 1883 | `5b3154ba1799e4d8c047d9de1c95a51aecfdf207d0e372a49b0e0aed5b699085` |
| `faces/DESIGN-mutual-damping-extensions-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-mutual-damping-extensions-2026-11-20.md` | 11723 | `114b59817e05670efd53c81eec473d788ddfbbb68db316ecf7c6230cb713d6ac` |
| `faces/DESIGN-fl336-leg-e-longer-t-2026-11-12.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-fl336-leg-e-longer-t-2026-11-12.md` | 12505 | `6fdd86e17b60775ba38ca324cf11e35f21146734db65e06352a0169d84e13041` |
| `faces/RESULTS-fl336-leg-e-longer-t-2026-11-13.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl336-leg-e-longer-t-2026-11-13.md` | 3580 | `299a15fc34bb09a31386f5f953690517bc33bf398ee8582eca60c89c7e6d114d` |
| `faces/BUILD-FL336.md` | `/home/hatch/workspace/research/sttaz-v2/fl336-build/BUILD-FL336.md` | 3992 | `227463080df0c6dd903bc5716dc082b95379f3109814d1adb2fde5c6f34d64d3` |
| `faces/RESULTS-fl335-leg-e-fifth-attempt-2026-11-12.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl335-leg-e-fifth-attempt-2026-11-12.md` | 7057 | `e6542c157554f4eb7f54b4643e5445d6b5bcc57dfb8048685ded1baa2e5f55c5` |

## Secret scan
Every staged file was scanned for KEY/TOKEN/SECRET/PASSWORD assignment patterns, bearer/GitHub/AWS token shapes and private-key blocks: **no hits, no files excluded** in this folder. (One benign word match elsewhere in the tree: the phrase 'no heavy token' in saddle-value/faces/BUILD-FL335.md - not a credential.)

## Notes
desk_light.py is staged whole: it is the single producing file for the FL-372 halt read, and it also contains other Nov 20 desk re-reads (R-5/R-6/FL-370) - the FL-372 section is the part belonging to this paper. No harvest .txt data files staged.
