# STTAZ — the November 21, 2026 numerical notes: production code

**Author:** Skyler Ian Karash Krieger (ORCID 0009-0008-5886-9872)

This repository holds the producing code and the design/results records
for the seven scalar-field notes published on Zenodo on
November 21, 2026. Each folder is one paper: `code/` holds the code
that produced the paper's numbers, `faces/` holds the paper text and
its design/results/build records, and `MANIFEST.md` lists every file
with its size and SHA-256, the verification basis for the mapping,
and the run instructions as recorded on the faces.

| Folder | Paper | DOI |
|---|---|---|
| `gamma-crossing/` | An Exact-Rung Einstein Crossing in the Space Sector of a Frozen Scalar-Field Model | [10.5281/zenodo.24427032](https://doi.org/10.5281/zenodo.24427032) |
| `two-tone-exchange/` | Static Reads Misprice a Dynamical Coupling: A Two-Tone Exchange in a Classical Scalar-Field Lump | [10.5281/zenodo.24427118](https://doi.org/10.5281/zenodo.24427118) |
| `saddle-value/` | A Recurrent Saddle Value in Scalar-Field Pair Mergers: A Measurement Report | [10.5281/zenodo.24427166](https://doi.org/10.5281/zenodo.24427166) |
| `merger-chronology/` | Merger Chronology of a Scalar-Field Lump Pair: Lock First, Saddle Last, and a Halt at Finite Separation | [10.5281/zenodo.24427193](https://doi.org/10.5281/zenodo.24427193) |
| `shell-disagreement/` | Shell Disagreement Is Not a Resolution Artefact: A Convergence Diagnostic in a Scalar-Field Model | [10.5281/zenodo.24427233](https://doi.org/10.5281/zenodo.24427233) |
| `tick-bend-back-reaction/` | Back-Reaction Does Not Repair the Tick–Bend Map, and the Coupling Is Not Reciprocal: Two Measurements in a Scalar-Field Model | [10.5281/zenodo.24427272](https://doi.org/10.5281/zenodo.24427272) |
| `profile-construction/` | Profile-Construction Agreement Fails at High Tone: A Numerical Note | [10.5281/zenodo.24427330](https://doi.org/10.5281/zenodo.24427330) |

Code and small text records only — no simulation data files are
included. Several pair drivers read the shared
`phaseB2_matter_reduction.py` module from beside the driver; a copy
sits in each folder that needs it (see the manifests).

Companion repositories: `sttaz-qball-binding` (the November 4, 2026
papers) and `sttaz-einstein-house` (the Einstein-house papers).
