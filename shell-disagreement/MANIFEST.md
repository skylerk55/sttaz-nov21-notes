# MANIFEST — shell-disagreement

**Paper:** Shell Disagreement Is Not a Resolution Artefact: A Convergence Diagnostic in a Scalar-Field Model
**DOI:** 10.5281/zenodo.24427234
**Date of record:** Nov 21, 2026 (Zenodo deposit)
**Staged:** Dec 3, 2026 — staging only, NOT pushed to GitHub.

## Verification basis
RESULTS-fl261-shell-convergence (filed VB-10) reports dx=0.20 fractions 0.5204/0.3703/0.1758, spread 0.3446, judged from Kaggle kernel fl-261-shell-convergence-diagnostic V7; fl261-build/GATE.md and make_notebook.py name the sha256-asserted payload verbatim: driver phaseB2nbopt_t3shed_ckpt.py + phaseB2_bssn.py / phaseB2nbopt_bssn.py / phaseB2_matter_reduction.py (from kaggle-p32-followup/) and the frozen analyser fl261_analyze.py + p32f_analyze.py (from fl261-build/).

## Run instructions
See faces/GATE.md and faces/RESULTS-fl261-shell-convergence-2026-11-17.md. Build the Kaggle notebook with make_notebook.py (payload base64-embedded, sha-asserted, fail-closed GATE cell; checkpointed resume legs); the frozen analyser is re-run on harvested series by fl261_analyze.py. dx=0.15 legs are feasibility-gated off (peak ~39.6 GiB) as designed.

## Code files staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `code/phaseB2nbopt_t3shed_ckpt.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-p32-followup/phaseB2nbopt_t3shed_ckpt.py` | 21391 | `3e78aa6e38e8f5a7cb1dd97086f098f1e0c3ee1ba92ccf3c15ba75a015b4081d` |
| `code/phaseB2_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-p32-followup/phaseB2_bssn.py` | 29461 | `6c6c80c609ea7496bd8bdceed1a8e6c84c790edd319d9443712c5fdc2454d420` |
| `code/phaseB2nbopt_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-p32-followup/phaseB2nbopt_bssn.py` | 31299 | `4abd3b2784805b680401010dc367988fd914ca164de5a432b3ca6f2a5bef32ee` |
| `code/phaseB2_matter_reduction.py` | `/home/hatch/workspace/research/sttaz-v2/kaggle-p32-followup/phaseB2_matter_reduction.py` | 6818 | `bde22a07d3eebe46cf518ea7c9a04ad9c9f863f9849884d72f99cf04146bbe4d` |
| `code/fl261_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl261-build/fl261_analyze.py` | 6144 | `5398bdbbef0c7578643ff548e50048263405a24609c4b7957618d4e24111f6e2` |
| `code/p32f_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl261-build/p32f_analyze.py` | 8607 | `839aba92db769a1dfdc61366b11ce46957dcdd5c391096061805fe5cd2329c31` |
| `code/fl261_selftest.py` | `/home/hatch/workspace/research/sttaz-v2/fl261-build/fl261_selftest.py` | 2243 | `6500cd11343cff99394fda239c3ebb22969ca1be2f2a61a7996858adf8121abb` |
| `code/make_notebook.py` | `/home/hatch/workspace/research/sttaz-v2/fl261-build/make_notebook.py` | 15711 | `6d8ad9524b53d9174cc57570f28d1c8d6186a59352bc5a9121315266edfd44cc` |

## Design / results faces staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `faces/paper-fl261-shell-convergence-2026-11-21.md` | `/home/hatch/workspace/your_files/paper-fl261-shell-convergence-2026-11-21.md` | 3495 | `19273305eebee22fbab0895764479ff0f209fe2e9f803dd9a61571e76b70a300` |
| `faces/RESULTS-fl261-shell-convergence-2026-11-17.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl261-shell-convergence-2026-11-17.md` | 2399 | `5aafceaa0f025a54afac0eda789566713d9c62b50ed0247fc385de4ad1c425d8` |
| `faces/DESIGN-fl261-multipath-amendment-2026-11-10.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-fl261-multipath-amendment-2026-11-10.md` | 6814 | `faf271192636caabf1098d3958c3f3c87cc58435964f4a1783ce12a78c411e4c` |
| `faces/GATE.md` | `/home/hatch/workspace/research/sttaz-v2/fl261-build/GATE.md` | 22514 | `5bff8d298dbe488fc025e65e7cc3ac10171329b8ce63e3c0f1b8856476b5eaf6` |

## Secret scan
Every staged file was scanned for KEY/TOKEN/SECRET/PASSWORD assignment patterns, bearer/GitHub/AWS token shapes and private-key blocks: **no hits, no files excluded** in this folder. (One benign word match elsewhere in the tree: the phrase 'no heavy token' in saddle-value/faces/BUILD-FL335.md - not a credential.)

## Notes
Input series .npz files (fl261-build/inputs/) are data and are NOT staged, per staging rules.
