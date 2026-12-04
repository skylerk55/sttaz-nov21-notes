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
| `gamma-crossing/` | An Exact-Rung Einstein Crossing in the Space Sector of a Frozen Scalar-Field Model | [10.5281/zenodo.24427033](https://doi.org/10.5281/zenodo.24427033) |
| `two-tone-exchange/` | Static Reads Misprice a Dynamical Coupling: A Two-Tone Exchange in a Classical Scalar-Field Lump | [10.5281/zenodo.24427119](https://doi.org/10.5281/zenodo.24427119) |
| `saddle-value/` | A Recurrent Saddle Value in Scalar-Field Pair Mergers: A Measurement Report | [10.5281/zenodo.24427167](https://doi.org/10.5281/zenodo.24427167) |
| `merger-chronology/` | Merger Chronology of a Scalar-Field Lump Pair: Lock First, Saddle Last, and a Halt at Finite Separation | [10.5281/zenodo.24427194](https://doi.org/10.5281/zenodo.24427194) |
| `shell-disagreement/` | Shell Disagreement Is Not a Resolution Artefact: A Convergence Diagnostic in a Scalar-Field Model | [10.5281/zenodo.24427234](https://doi.org/10.5281/zenodo.24427234) |
| `tick-bend-back-reaction/` | Back-Reaction Does Not Repair the Tick–Bend Map, and the Coupling Is Not Reciprocal: Two Measurements in a Scalar-Field Model | [10.5281/zenodo.24427273](https://doi.org/10.5281/zenodo.24427273) |
| `profile-construction/` | Profile-Construction Agreement Fails at High Tone: A Numerical Note | [10.5281/zenodo.24427331](https://doi.org/10.5281/zenodo.24427331) |

Code and small text records only — no simulation data files are
included. Several pair drivers read the shared
`phaseB2_matter_reduction.py` module from beside the driver; a copy
sits in each folder that needs it (see the manifests).

Companion repositories: `sttaz-qball-binding` (the November 4, 2026
papers) and `sttaz-einstein-house` (the Einstein-house papers).
