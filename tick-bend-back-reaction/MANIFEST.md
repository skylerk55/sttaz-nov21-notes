# MANIFEST — tick-bend-back-reaction

**Paper:** Back-Reaction Does Not Repair the Tick-Bend Map, and the Coupling Is Not Reciprocal: Two Measurements in a Scalar-Field Model
**DOI:** 10.5281/zenodo.24427272
**Date of record:** Nov 21, 2026 (Zenodo deposit)
**Staged:** Dec 3, 2026 — staging only, NOT pushed to GitHub.

## Verification basis
RESULTS-fl365 (VB-R126) and RESULTS-fl366 (VB-R128) were judged from fl365-build/fl365_numbers.json and fl366-build/fl366_numbers.json; their BUILD faces (written before any fit) name fl365_fit.py and fl366_reciprocity.py as the runners and freeze the forms. Paper values match exactly: beta2 = 1.00457 / 1.00062 (in-sample), 1.00228 / 0.99718 (out-of-sample); g_tb = -0.4997; g_bt = 0.110420 at d=8 falling to 0.000164 at d=20, ratio 4.53 -> 3045.

## Run instructions
See design face (DESIGN-space-time-mutual-damping §4 FL-365/FL-366 in faces/) and BUILD-FL365 / BUILD-FL366. Both are desk fits consuming FL-319's archived numbers (fl319_numbers.json / fl319_desk_numbers.json - data outputs, not staged); the FL-319 code that produced those inputs is staged under code/upstream-fl319/.

## Code files staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `code/fl365_fit.py` | `/home/hatch/workspace/research/sttaz-v2/fl365-build/fl365_fit.py` | 3958 | `d8f77ac0f8f2cf2c8edbca3cc38a10191629fe95088dc83d02d65359b507ddb4` |
| `code/fl366_reciprocity.py` | `/home/hatch/workspace/research/sttaz-v2/fl366-build/fl366_reciprocity.py` | 2324 | `67f6786ff5d616ab535d3c929cf7b622c32bf7f43816a8663d85ed31176b824a` |
| `code/upstream-fl319/fl319_domega.py` | `/home/hatch/workspace/research/sttaz-v2/fl319-build/fl319_domega.py` | 33805 | `4f9ab4a0c1ed3192655faee9a821eb6b3424a19e25dcd22df8f4b46e31ae686a` |
| `code/upstream-fl319/fl319_desk.py` | `/home/hatch/workspace/research/sttaz-v2/fl319-build/fl319_desk.py` | 6973 | `b8625875749bb02d6efdafc627fa1e844e3be2b1c6f645b32799630086675137` |
| `code/upstream-fl319/branch_scan.py` | `/home/hatch/workspace/research/sttaz-v2/branch_scan/branch_scan.py` | 8104 | `73a4aa58fe09d0726e80238d49f17755d67d01a4218c2c9184bc5cdcf6c8e582` |
| `code/upstream-fl319/deficit_geometry_compute.py` | `/home/hatch/workspace/research/sttaz-v2/deficit_geometry_compute.py` | 5292 | `3184488f47f5ccc6d841a0cfe1e6c44b64c01e0365eed2f71a589b51494db1c5` |

## Design / results faces staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `faces/paper-fl365-fl366-backreaction-reciprocity-2026-11-21.md` | `/home/hatch/workspace/your_files/paper-fl365-fl366-backreaction-reciprocity-2026-11-21.md` | 5313 | `228e8833f7756f0e897b7522ad787320820b51e81d50419a2cfe2658d2d15eb5` |
| `faces/DESIGN-space-time-mutual-damping-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-space-time-mutual-damping-2026-11-20.md` | 24915 | `7cade99d3db828359fb09da97503da479a0e4e6d13ab413380f6ba23b7421c88` |
| `faces/RESULTS-fl365-back-reaction-conversion-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl365-back-reaction-conversion-2026-11-20.md` | 3183 | `6753c15af7fbe36365df299e64361bce1e7d654dd9ffb2936bf4c869c53683d4` |
| `faces/BUILD-FL365.md` | `/home/hatch/workspace/research/sttaz-v2/fl365-build/BUILD-FL365.md` | 3088 | `95f12542df16147aa2a97ce52d44c1d1a54c2fcd725a8d62212074a3cb5b3bda` |
| `faces/RESULTS-fl366-reciprocity-audit-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl366-reciprocity-audit-2026-11-20.md` | 2293 | `18e39e191698297fd4ce0656d89769fe7288a26e69ce742f112e616723b94f97` |
| `faces/BUILD-FL366.md` | `/home/hatch/workspace/research/sttaz-v2/fl366-build/BUILD-FL366.md` | 2100 | `2ea51f055d7533d7365437f8baee9ce2decca133508f983d2e5a0e44cba489a9` |
| `faces/RESULTS-fl319-clocks-down-the-curvature-2026-11-16.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl319-clocks-down-the-curvature-2026-11-16.md` | 8224 | `03406a8d1bb75eed7e09a2290fa386535552e0492c83f5e7aac538b924dfb9f1` |

## Secret scan
Every staged file was scanned for KEY/TOKEN/SECRET/PASSWORD assignment patterns, bearer/GitHub/AWS token shapes and private-key blocks: **no hits, no files excluded** in this folder. (One benign word match elsewhere in the tree: the phrase 'no heavy token' in saddle-value/faces/BUILD-FL335.md - not a credential.)

## Notes
Upstream FL-319 set: fl319_domega.py (runner named in RESULTS-fl319) + fl319_desk.py (produced the desk source profiles used for g_tb; imports deficit_geometry_compute.py and branch_scan.solve_profile, both staged).
