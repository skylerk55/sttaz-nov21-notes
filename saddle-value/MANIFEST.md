# MANIFEST — saddle-value

**Paper:** A Recurrent Saddle Value in Scalar-Field Pair Mergers: A Measurement Report
**DOI:** 10.5281/zenodo.24427166
**Date of record:** Nov 21, 2026 (Zenodo deposit)
**Staged:** Dec 3, 2026 — staging only, NOT pushed to GitHub.

## Verification basis
Verdict Box VB-R90 (FL-335: saddle 0.9442, UNCLEAR), VB-R157 (FL-354 control: saddle median 0.944, final E=1042.751) and VB-R160 (FL-351 dw0 control: saddle 0.944185, third replication) match the paper's three runs; the contrasting run is FL-353 (RESULTS-fl353-control: MERGED, presence 0.943, final E=1085.03, run 24,342 s). RESULTS faces name the in-kernel analysers fl335_analyze.py / fl337_dphi.py and each build's t3same_omega_field<run>_ckpt.py driver.

## Run instructions
See design faces (DESIGN-fl335 and DESIGN-phase-lock-merger-suite in faces/) and each run's BUILD face. Kaggle notebooks are assembled by each run's make_notebook*.py from the staged driver + phaseB2_bssn.py / phaseB2nbopt_bssn.py / phaseB2_matter_reduction.py / p16field_classifier.py payload. Note: the t3same drivers read phaseB2_matter_reduction.py from an absolute home path at run time (a copy is staged beside each driver).

## Code files staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `code/run1-fl323-simulation/t3same_omega_field323_ckpt.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/t3same_omega_field323_ckpt.py` | 27742 | `fcaa4f6f5b137f16c6483fc1a4eb91cefb13188097c2d9f28a56f23df9325eab` |
| `code/run1-fl323-simulation/phaseB2_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/phaseB2_bssn.py` | 29461 | `6c6c80c609ea7496bd8bdceed1a8e6c84c790edd319d9443712c5fdc2454d420` |
| `code/run1-fl323-simulation/phaseB2nbopt_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/phaseB2nbopt_bssn.py` | 31299 | `4abd3b2784805b680401010dc367988fd914ca164de5a432b3ca6f2a5bef32ee` |
| `code/run1-fl323-simulation/phaseB2_matter_reduction.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/phaseB2_matter_reduction.py` | 6818 | `bde22a07d3eebe46cf518ea7c9a04ad9c9f863f9849884d72f99cf04146bbe4d` |
| `code/run1-fl323-simulation/p16field_classifier.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/p16field_classifier.py` | 4559 | `492f6bb1f37371d47c3dcfe3f9c4783e24f5d2aee5c8870f547ea81667a88bf1` |
| `code/run1-fl323-simulation/fl323_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/fl323_analyze.py` | 14452 | `dc3754cfce6184c1c3f428617c60d5c59b6b79f33f6a405ad3017c9d98abd4c9` |
| `code/run1-fl323-simulation/make_notebook.py` | `/home/hatch/workspace/research/sttaz-v2/fl323-build/make_notebook.py` | 11165 | `f03d2486af4a6a4d3f6fed8a86c71b3d9aef5809bdd6a70ecbe6013afe8af0e7` |
| `code/run1-fl335-analyser/fl335_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl335-build/fl335_analyze.py` | 17637 | `d3547bfcc863fc3683e647415717b187dcea3a05e9edc6b8b1dea6e58c94618f` |
| `code/run1-fl335-analyser/fl335_diagnostic.py` | `/home/hatch/workspace/research/sttaz-v2/fl335-build/fl335_diagnostic.py` | 7546 | `0c81a73823ff9137ec8f95ee41d08e41fb309866385abaef104108f760eb4a71` |
| `code/run1-fl335-analyser/fl335_license.py` | `/home/hatch/workspace/research/sttaz-v2/fl335-build/fl335_license.py` | 10290 | `060e91ac9571124cb4dc9ba47eb5a7ba2f6e463c443e55fe0d6f90d8d0af43ce` |
| `code/run2-fl354/t3same_omega_field354_ckpt.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/t3same_omega_field354_ckpt.py` | 28660 | `3398b80fd8c105849ecaf12fa89f3079f44cdb4200281a9744e640860d51f448` |
| `code/run2-fl354/phaseB2_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/phaseB2_bssn.py` | 29461 | `6c6c80c609ea7496bd8bdceed1a8e6c84c790edd319d9443712c5fdc2454d420` |
| `code/run2-fl354/phaseB2nbopt_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/phaseB2nbopt_bssn.py` | 31299 | `4abd3b2784805b680401010dc367988fd914ca164de5a432b3ca6f2a5bef32ee` |
| `code/run2-fl354/phaseB2_matter_reduction.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/phaseB2_matter_reduction.py` | 6818 | `bde22a07d3eebe46cf518ea7c9a04ad9c9f863f9849884d72f99cf04146bbe4d` |
| `code/run2-fl354/p16field_classifier.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/p16field_classifier.py` | 4559 | `492f6bb1f37371d47c3dcfe3f9c4783e24f5d2aee5c8870f547ea81667a88bf1` |
| `code/run2-fl354/fl335_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/fl335_analyze.py` | 17637 | `d3547bfcc863fc3683e647415717b187dcea3a05e9edc6b8b1dea6e58c94618f` |
| `code/run2-fl354/fl337_dphi.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/fl337_dphi.py` | 8061 | `ac781124652dcf83bac1543d18c034e2ab7e25534d22651a69d8ea22ad9cac91` |
| `code/run2-fl354/make_notebook354.py` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/make_notebook354.py` | 4928 | `93bb5144f10b323a22d2f38018ce21d1564806f7f79437cb0fafe7eea108809e` |
| `code/run3-fl351/t3same_omega_field351_ckpt.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/t3same_omega_field351_ckpt.py` | 29726 | `a603cb6f01b60721d82f284afefaea8426874d174152cd5083a9d91f15a5763e` |
| `code/run3-fl351/phaseB2_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/phaseB2_bssn.py` | 29461 | `6c6c80c609ea7496bd8bdceed1a8e6c84c790edd319d9443712c5fdc2454d420` |
| `code/run3-fl351/phaseB2nbopt_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/phaseB2nbopt_bssn.py` | 31299 | `4abd3b2784805b680401010dc367988fd914ca164de5a432b3ca6f2a5bef32ee` |
| `code/run3-fl351/phaseB2_matter_reduction.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/phaseB2_matter_reduction.py` | 6818 | `bde22a07d3eebe46cf518ea7c9a04ad9c9f863f9849884d72f99cf04146bbe4d` |
| `code/run3-fl351/p16field_classifier.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/p16field_classifier.py` | 4559 | `492f6bb1f37371d47c3dcfe3f9c4783e24f5d2aee5c8870f547ea81667a88bf1` |
| `code/run3-fl351/fl335_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/fl335_analyze.py` | 17637 | `d3547bfcc863fc3683e647415717b187dcea3a05e9edc6b8b1dea6e58c94618f` |
| `code/run3-fl351/fl337_dphi.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/fl337_dphi.py` | 8061 | `ac781124652dcf83bac1543d18c034e2ab7e25534d22651a69d8ea22ad9cac91` |
| `code/run3-fl351/make_notebook351.py` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/make_notebook351.py` | 4939 | `524424bfd6e662314b7cbf613606355970c385512ae44804304e32ce6a03ef6a` |
| `code/contrast-fl353/t3same_omega_field353_ckpt.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/t3same_omega_field353_ckpt.py` | 29489 | `458d089c40c467603b5989191bc144bd161c08819c13f7091d71515107c0c471` |
| `code/contrast-fl353/phaseB2_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/phaseB2_bssn.py` | 29461 | `6c6c80c609ea7496bd8bdceed1a8e6c84c790edd319d9443712c5fdc2454d420` |
| `code/contrast-fl353/phaseB2nbopt_bssn.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/phaseB2nbopt_bssn.py` | 31299 | `4abd3b2784805b680401010dc367988fd914ca164de5a432b3ca6f2a5bef32ee` |
| `code/contrast-fl353/phaseB2_matter_reduction.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/phaseB2_matter_reduction.py` | 6818 | `bde22a07d3eebe46cf518ea7c9a04ad9c9f863f9849884d72f99cf04146bbe4d` |
| `code/contrast-fl353/p16field_classifier.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/p16field_classifier.py` | 4559 | `492f6bb1f37371d47c3dcfe3f9c4783e24f5d2aee5c8870f547ea81667a88bf1` |
| `code/contrast-fl353/fl335_analyze.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/fl335_analyze.py` | 17637 | `d3547bfcc863fc3683e647415717b187dcea3a05e9edc6b8b1dea6e58c94618f` |
| `code/contrast-fl353/fl337_dphi.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/fl337_dphi.py` | 8061 | `ac781124652dcf83bac1543d18c034e2ab7e25534d22651a69d8ea22ad9cac91` |
| `code/contrast-fl353/make_notebook353.py` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/make_notebook353.py` | 4929 | `b37fd9e8c6fc47a07e90bd0b5d7e9c0cce81f075a0002f151b6b5646d2001d2e` |

## Design / results faces staged

| staged path | source on disk | bytes | sha256 |
|---|---|---:|---|
| `faces/paper-saddle-0944-pattern-report-2026-11-21.md` | `/home/hatch/workspace/your_files/paper-saddle-0944-pattern-report-2026-11-21.md` | 4529 | `51e21bbd2a0bdd7de76b86989feaf0000432188790130c2228ad6232be60f169` |
| `faces/DESIGN-fl335-leg-e-fifth-attempt-2026-11-12.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-fl335-leg-e-fifth-attempt-2026-11-12.md` | 20621 | `5b9563ead19a06e858f029bfed39b45513eb54777f193a2572fa85ce6df876a4` |
| `faces/RESULTS-fl335-leg-e-fifth-attempt-2026-11-12.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl335-leg-e-fifth-attempt-2026-11-12.md` | 7057 | `e6542c157554f4eb7f54b4643e5445d6b5bcc57dfb8048685ded1baa2e5f55c5` |
| `faces/BUILD-FL335.md` | `/home/hatch/workspace/research/sttaz-v2/fl335-build/BUILD-FL335.md` | 3125 | `9f317053f866ed2fdbdc1c7c7c3627cab93c11d6f45052858ff0b6a2662d9073` |
| `faces/DESIGN-phase-lock-merger-suite-2026-11-20.md` | `/home/hatch/workspace/research/sttaz-v2/DESIGN-phase-lock-merger-suite-2026-11-20.md` | 26937 | `4c0c10a0d62d051d3d52485221d284c57ab73baf0421bc9b9c940fb7e28c724a` |
| `faces/RESULTS-fl354-control-2026-11-21.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl354-control-2026-11-21.md` | 2208 | `ed6ffc2ff5d380450e445e759348e4a2387eef75ab861182da0feea5c5a73cc2` |
| `faces/BUILD-FL354.md` | `/home/hatch/workspace/research/sttaz-v2/fl354-build/BUILD-FL354.md` | 2998 | `b4c13a7ec76c34274a42c8cd53db13a5ff95ab96d65d46141730885494be25ae` |
| `faces/RESULTS-fl351-dw0-control-2026-11-21.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl351-dw0-control-2026-11-21.md` | 2007 | `aeec496f1cdaa435ab3e000f8399f90b3a01df07b42cc6bc42c200d99a022bf1` |
| `faces/BUILD-FL351.md` | `/home/hatch/workspace/research/sttaz-v2/fl351-build/BUILD-FL351.md` | 10537 | `ed5c1236e8667a1d2b16c61637da94c4a2ebe608cf1a42b0addffc1ceb2549f5` |
| `faces/RESULTS-fl353-control-2026-11-21.md` | `/home/hatch/workspace/research/sttaz-v2/RESULTS-fl353-control-2026-11-21.md` | 4578 | `87204748904cafa96ea46fec9d22b21a57fd1f6479a950888f2401e3f354843e` |
| `faces/BUILD-FL353.md` | `/home/hatch/workspace/research/sttaz-v2/fl353-build/BUILD-FL353.md` | 3414 | `07695eb4ceffdcde9a430396fd3b4dc52d1f25d568bf3fad3aa7cffa9d0a8e7c` |

## Secret scan
Every staged file was scanned for KEY/TOKEN/SECRET/PASSWORD assignment patterns, bearer/GitHub/AWS token shapes and private-key blocks: **no hits, no files excluded** in this folder. (One benign word match elsewhere in the tree: the phrase 'no heavy token' in saddle-value/faces/BUILD-FL335.md - not a credential.)

## Notes
Run 1 is not a separate simulation: RESULTS-fl335 states FL-335 is a licensed analyser + why-diagnostic read over FL-323's harvested Kaggle run, so Run 1 stages the FL-323 simulation driver set (run1-fl323-simulation/) plus the FL-335 analyser set (run1-fl335-analyser/). Repeated payload files (phaseB2_*, p16field_classifier, fl335_analyze) are staged per run because each run's build carried its own copies.
