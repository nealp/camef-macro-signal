# Verification 2, second follow-up: the 30-epoch runs at 70 and 140 bars and their wrong-text check

VERDICT: CONFIRMED WITH NOTES. Every number in `lead_numbers_followup2.md` recomputes from the saved exports and logs with my own code (836 compared cells, 0 mismatches at printed precision), G1 to G8 hold, and the A8 readings follow, but three sentences of `research_lead_report.md` about 140 bars claim more than the evidence shows (the 140-bar sign is "absent" under the shuffled split, the released 140-bar checkpoint's wrong-text rise is listed as a sign in the paper's direction without its recall caveat, and section 12 restricts "matched in size" to the 30-epoch setting), and the 70-bar epoch-crossing observation carries no information about the paper.

Verifier: the same independent subagent as `verification_retrained.md` and `verification_followup.md`. CPU only, no network, no GPU, no model run. Date 2026-11-24.
Scripts: `reports/verifier_work_2/fu2.py` (all recomputations), `fu2_lib.py` (my own helpers, cut from my earlier `fu.py`), `fu2_report.py` (assembles this file). None of the lead's scripts in `eventtslm_repro\` was read or imported. Definitions as in my earlier reports.

## 1. Recomputed numbers beside the lead's

### 1a. The 24 new exports (lead's section 1)

Differences are float summation noise. The last three columns compare my own parse of the cluster log with the lead's.

| run | n | batch mean, mine | abs diff to lead | example mean, mine | abs diff to lead | repeat-last-bar batch mean, mine | abs diff to lead | abs diff to upstream_mse | best epoch mine / lead | abs diff lowest validation MSE | abs diff log test MSE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| t140_full_zip_s0_stage1_e30 | 305 | 0.0013012609939260064 | 2.2e-19 | 0.0013204129838349759 | 0.0e+00 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t140_full_zip_s1_stage1_e30 | 305 | 0.0012548093520286683 | 0.0e+00 | 0.0012738993829098638 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t140_full_zip_s2_stage1_e30 | 305 | 0.0011264330833335692 | 0.0e+00 | 0.0011439995816300245 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t140_notext_zip_s0_stage1_e30 | 305 | 0.0013118726101574898 | 0.0e+00 | 0.001331960537144838 | 0.0e+00 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t140_notext_zip_s1_stage1_e30 | 305 | 0.0012871760401484491 | 0.0e+00 | 0.0013069543536090105 | 0.0e+00 | 0.00059425494021519032 | 1.1e-19 | 2.2e-19 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t140_notext_zip_s2_stage1_e30 | 305 | 0.0012778341337722683 | 4.3e-19 | 0.0012978180384908282 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t70_full_zip_s0_stage1_e30 | 305 | 0.00091740502462184183 | 1.1e-19 | 0.00092998415262980649 | 2.2e-19 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t70_full_zip_s1_stage1_e30 | 305 | 0.00078196281950937137 | 2.2e-19 | 0.00079275092012633466 | 1.1e-19 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t70_full_zip_s2_stage1_e30 | 305 | 0.00097781925150637172 | 0.0e+00 | 0.00099219458242613234 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 2.2e-19 | 25 / 25 | 0.0e+00 | 0.0e+00 |
| t70_notext_zip_s0_stage1_e30 | 305 | 0.00068414586612512978 | 1.1e-19 | 0.00069462146713559114 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t70_notext_zip_s1_stage1_e30 | 305 | 0.001182344556812429 | 0.0e+00 | 0.0012010305057223068 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t70_notext_zip_s2_stage1_e30 | 305 | 0.00080632543512895889 | 0.0e+00 | 0.00081837896742889928 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| y140_all_zip_s0_e30 | 305 | 0.0013096710829024164 | 0.0e+00 | 0.0013270647845376928 | 0.0e+00 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 |  |  |  |
| y140_all_zip_s1_e30 | 305 | 0.0012330263535704873 | 0.0e+00 | 0.0012520196591696167 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 |  |  |  |
| y140_all_zip_s2_e30 | 305 | 0.0011161913331514256 | 0.0e+00 | 0.0011332673878119784 | 0.0e+00 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 |  |  |  |
| y140_type_zip_s0_e30 | 305 | 0.0012972247327322761 | 0.0e+00 | 0.0013169304536604536 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 |  |  |  |
| y140_type_zip_s1_e30 | 305 | 0.0012506799714905592 | 0.0e+00 | 0.0012702489170309556 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 2.2e-19 |  |  |  |
| y140_type_zip_s2_e30 | 305 | 0.0011381311214067856 | 0.0e+00 | 0.0011556496485562678 | 2.2e-19 | 0.00059425494021519032 | 1.1e-19 | 0.0e+00 |  |  |  |
| y70_all_zip_s0_e30 | 305 | 0.00092925354519058842 | 0.0e+00 | 0.00094085493254813862 | 1.1e-19 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 |  |  |  |
| y70_all_zip_s1_e30 | 305 | 0.00076960307331113938 | 0.0e+00 | 0.00077745748394236378 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 |  |  |  |
| y70_all_zip_s2_e30 | 305 | 0.00099608812303676785 | 4.3e-19 | 0.0010106394165713126 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 2.2e-19 |  |  |  |
| y70_type_zip_s0_e30 | 305 | 0.00092170662774982424 | 1.1e-19 | 0.00093403210289728282 | 1.1e-19 | 0.00035483721502607484 | 0.0e+00 | 1.1e-19 |  |  |  |
| y70_type_zip_s1_e30 | 305 | 0.00078694749235997416 | 1.1e-19 | 0.00079774105804075366 | 0.0e+00 | 0.00035483721502607484 | 0.0e+00 | 1.1e-19 |  |  |  |
| y70_type_zip_s2_e30 | 305 | 0.00099305091818561834 | 0.0e+00 | 0.0010064490136031216 | 2.2e-19 | 0.00035483721502607484 | 0.0e+00 | 0.0e+00 |  |  |  |

### 1b. Pair tables at 70 and 140 bars, 10 and 30 epochs (lead's section 2)

Values I give at the lead's printed digits, with the largest difference in units of the last printed digit (0.5 or less is exact agreement after rounding).

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| 70 bars, zip order, MOMENT init stage1, 10 epochs, seed 0 | 0, 0.02213389, 0.01390622, not run, +59.2%, +10.29 / +10.03, 39.7%, 10 / 10, 0.021253 / 0.011829, 0.00035484, 0.00063260, -95.5%, -14.79 / -14.14, 97.4%, -97.1%, -16.99 / -16.13, 97.7% | 0, 0.02213389, 0.01390622, +59.2, +10.29, +10.03, 39.7, 10, 10, 0.021253, 0.011829, 0.00035484, 0.00063260, -95.5, -14.79, -14.14, 97.4, -97.1, -16.99, -16.13, 97.7 | 0.50 | yes |
| 70 bars, zip order, MOMENT init stage1, 10 epochs, seed 1 | 1, 0.02236996, 0.01436064, not run, +55.8%, +7.67 / +7.56, 37.4%, 9 / 10, 0.019604 / 0.012187, 0.00035484, 0.00063260, -95.6%, -11.36 / -10.74, 95.7%, -97.2%, -15.84 / -15.11, 98.0% | 1, 0.02236996, 0.01436064, +55.8, +7.67, +7.56, 37.4, 9, 10, 0.019604, 0.012187, 0.00035484, 0.00063260, -95.6, -11.36, -10.74, 95.7, -97.2, -15.84, -15.11, 98.0 | 0.50 | yes |
| 70 bars, zip order, MOMENT init stage1, 10 epochs, seed 2 | 2, 0.00521057, 0.01270970, not run, -59.0%, -8.56 / -8.01, 67.5%, 10 / 9, 0.004672 / 0.010262, 0.00035484, 0.00063260, -95.0%, -9.43 / -8.78, 94.1%, -87.9%, -8.96 / -8.46, 93.4% | 2, 0.00521057, 0.01270970, -59.0, -8.56, -8.01, 67.5, 10, 9, 0.004672, 0.010262, 0.00035484, 0.00063260, -95.0, -9.43, -8.78, 94.1, -87.9, -8.96, -8.46, 93.4 | 0.47 | yes |
| 70 bars, zip order, MOMENT init stage1, 10 epochs, mean | mean, 0.01657148, 0.01365886, not run, +21.3% over seeds [0, 1, 2], 0.015176 / 0.011426 | 0.01657148, 0.01365886, +21.3, 0.015176, 0.011426 | 0.48 | yes |
| 70 bars, zip order, MOMENT init stage1, 30 epochs, seed 0 | 0, 0.00091741, 0.00068415, not run, +34.1%, +5.47 / +5.30, 28.5%, 30 / 30, 0.000832 / 0.000640, 0.00035484, 0.00063260, -7.5%, -0.87 / -0.87, 65.2%, -31.0%, -3.50 / -3.43, 73.8% | 0, 0.00091741, 0.00068415, +34.1, +5.47, +5.30, 28.5, 30, 30, 0.000832, 0.000640, 0.00035484, 0.00063260, -7.5, -0.87, -0.87, 65.2, -31.0, -3.50, -3.43, 73.8 | 0.50 | yes |
| 70 bars, zip order, MOMENT init stage1, 30 epochs, seed 1 | 1, 0.00078196, 0.00118234, not run, -33.9%, -3.27 / -3.26, 53.4%, 30 / 30, 0.000728 / 0.001103, 0.00035484, 0.00063260, -46.5%, -3.81 / -3.80, 70.2%, -19.1%, -2.20 / -2.20, 73.1% | 1, 0.00078196, 0.00118234, -33.9, -3.27, -3.26, 53.4, 30, 30, 0.000728, 0.001103, 0.00035484, 0.00063260, -46.5, -3.81, -3.80, 70.2, -19.1, -2.20, -2.20, 73.1 | 0.49 | yes |
| 70 bars, zip order, MOMENT init stage1, 30 epochs, seed 2 | 2, 0.00097782, 0.00080633, not run, +21.3%, +2.23 / +2.19, 37.0%, 25 / 30, 0.000838 / 0.000842, 0.00035484, 0.00063260, -21.5%, -1.93 / -1.92, 69.2%, -35.3%, -3.84 / -3.74, 71.8% | 2, 0.00097782, 0.00080633, +21.3, +2.23, +2.19, 37.0, 25, 30, 0.000838, 0.000842, 0.00035484, 0.00063260, -21.5, -1.93, -1.92, 69.2, -35.3, -3.84, -3.74, 71.8 | 0.49 | yes |
| 70 bars, zip order, MOMENT init stage1, 30 epochs, mean | mean, 0.00089240, 0.00089094, not run, +0.2% over seeds [0, 1, 2], 0.000799 / 0.000862 | 0.00089240, 0.00089094, +0.2, 0.000799, 0.000862 | 0.43 | yes |
| 140 bars, zip order, MOMENT init stage1, 10 epochs, seed 0 | 0, 0.00708478, 0.00649351, not run, +9.1%, +1.74 / +1.73, 52.1%, 10 / 10, 0.005731 / 0.005628, 0.00059425, 0.00086787, -86.6%, -7.30 / -6.98, 90.8%, -87.8%, -7.90 / -7.47, 87.9% | 0, 0.00708478, 0.00649351, +9.1, +1.74, +1.73, 52.1, 10, 10, 0.005731, 0.005628, 0.00059425, 0.00086787, -86.6, -7.30, -6.98, 90.8, -87.8, -7.90, -7.47, 87.9 | 0.50 | yes |
| 140 bars, zip order, MOMENT init stage1, 10 epochs, seed 1 | 1, 0.01101505, 0.00635486, not run, +73.3%, +5.14 / +5.07, 24.9%, 10 / 9, 0.008894 / 0.005744, 0.00059425, 0.00086787, -86.3%, -5.97 / -5.83, 92.5%, -92.1%, -5.84 / -5.74, 94.4% | 1, 0.01101505, 0.00635486, +73.3, +5.14, +5.07, 24.9, 10, 9, 0.008894, 0.005744, 0.00059425, 0.00086787, -86.3, -5.97, -5.83, 92.5, -92.1, -5.84, -5.74, 94.4 | 0.49 | yes |
| 140 bars, zip order, MOMENT init stage1, 10 epochs, seed 2 | 2, 0.00698057, 0.01540142, not run, -54.7%, -6.68 / -6.33, 74.1%, 9 / 9, 0.006693 / 0.012347, 0.00059425, 0.00086787, -94.4%, -9.56 / -9.05, 93.8%, -87.6%, -10.78 / -10.57, 93.4% | 2, 0.00698057, 0.01540142, -54.7, -6.68, -6.33, 74.1, 9, 9, 0.006693, 0.012347, 0.00059425, 0.00086787, -94.4, -9.56, -9.05, 93.8, -87.6, -10.78, -10.57, 93.4 | 0.49 | yes |
| 140 bars, zip order, MOMENT init stage1, 10 epochs, mean | mean, 0.00836013, 0.00941659, not run, -11.2% over seeds [0, 1, 2], 0.007106 / 0.007906 | 0.00836013, 0.00941659, -11.2, 0.007106, 0.007906 | 0.30 | yes |
| 140 bars, zip order, MOMENT init stage1, 30 epochs, seed 0 | 0, 0.00130126, 0.00131187, not run, -0.8%, -0.12 / -0.12, 50.2%, 30 / 30, 0.001207 / 0.001122, 0.00059425, 0.00086787, -33.8%, -3.83 / -3.82, 73.4%, -33.3%, -4.44 / -4.35, 75.1% | 0, 0.00130126, 0.00131187, -0.8, -0.12, -0.12, 50.2, 30, 30, 0.001207, 0.001122, 0.00059425, 0.00086787, -33.8, -3.83, -3.82, 73.4, -33.3, -4.44, -4.35, 75.1 | 0.49 | yes |
| 140 bars, zip order, MOMENT init stage1, 30 epochs, seed 1 | 1, 0.00125481, 0.00128718, not run, -2.5%, -0.60 / -0.60, 42.0%, 30 / 30, 0.001151 / 0.001172, 0.00059425, 0.00086787, -32.6%, -3.99 / -3.97, 68.9%, -30.8%, -3.31 / -3.29, 70.8% | 1, 0.00125481, 0.00128718, -2.5, -0.60, -0.60, 42.0, 30, 30, 0.001151, 0.001172, 0.00059425, 0.00086787, -32.6, -3.99, -3.97, 68.9, -30.8, -3.31, -3.29, 70.8 | 0.49 | yes |
| 140 bars, zip order, MOMENT init stage1, 30 epochs, seed 2 | 2, 0.00112643, 0.00127783, not run, -11.8%, -2.11 / -2.10, 53.4%, 30 / 30, 0.001085 / 0.001283, 0.00059425, 0.00086787, -32.1%, -2.72 / -2.71, 66.9%, -23.0%, -2.67 / -2.65, 71.8% | 2, 0.00112643, 0.00127783, -11.8, -2.11, -2.10, 53.4, 30, 30, 0.001085, 0.001283, 0.00059425, 0.00086787, -32.1, -2.72, -2.71, 66.9, -23.0, -2.67, -2.65, 71.8 | 0.49 | yes |
| 140 bars, zip order, MOMENT init stage1, 30 epochs, mean | mean, 0.00122750, 0.00129229, not run, -5.0% over seeds [0, 1, 2], 0.001148 / 0.001192 | 0.00122750, 0.00129229, -5.0, 0.001148, 0.001192 | 0.43 | yes |

### 1c. Wrong-text check on the 30-epoch full checkpoints (lead's section 3)

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| y70_all_zip_s0_e30 | retrained, README split, 30 epochs, 70, all, 0, 0.00091741, 0.00092925, +1.29%, +0.46 / +0.46, 49.2%, 0.060, 0.00068415 | 70, 0, 0.00091741, 0.00092925, +1.29, +0.46, +0.46, 49.2, 0.060, 0.00068415 | 0.50 | yes |
| y70_all_zip_s1_e30 | retrained, README split, 30 epochs, 70, all, 1, 0.00078196, 0.00076960, -1.58%, -0.81 / -0.81, 53.4%, 0.097, 0.00118234 | 70, 1, 0.00078196, 0.00076960, -1.58, -0.81, -0.81, 53.4, 0.097, 0.00118234 | 0.47 | yes |
| y70_all_zip_s2_e30 | retrained, README split, 30 epochs, 70, all, 2, 0.00097782, 0.00099609, +1.87%, +0.58 / +0.57, 51.8%, 0.085, 0.00080633 | 70, 2, 0.00097782, 0.00099609, +1.87, +0.58, +0.57, 51.8, 0.085, 0.00080633 | 0.48 | yes |
| y70_type_zip_s0_e30 | retrained, README split, 30 epochs, 70, type, 0, 0.00091741, 0.00092171, +0.47%, +0.23 / +0.23, 54.4%, 0.040, 0.00068415 | 70, 0, 0.00091741, 0.00092171, +0.47, +0.23, +0.23, 54.4, 0.040, 0.00068415 | 0.50 | yes |
| y70_type_zip_s1_e30 | retrained, README split, 30 epochs, 70, type, 1, 0.00078196, 0.00078695, +0.64%, +0.39 / +0.39, 53.4%, 0.039, 0.00118234 | 70, 1, 0.00078196, 0.00078695, +0.64, +0.39, +0.39, 53.4, 0.039, 0.00118234 | 0.46 | yes |
| y70_type_zip_s2_e30 | retrained, README split, 30 epochs, 70, type, 2, 0.00097782, 0.00099305, +1.56%, +0.55 / +0.55, 48.5%, 0.056, 0.00080633 | 70, 2, 0.00097782, 0.00099305, +1.56, +0.55, +0.55, 48.5, 0.056, 0.00080633 | 0.46 | yes |
| y140_all_zip_s0_e30 | retrained, README split, 30 epochs, 140, all, 0, 0.00130126, 0.00130967, +0.65%, +0.36 / +0.36, 50.2%, 0.029, 0.00131187 | 140, 0, 0.00130126, 0.00130967, +0.65, +0.36, +0.36, 50.2, 0.029, 0.00131187 | 0.49 | yes |
| y140_all_zip_s1_e30 | retrained, README split, 30 epochs, 140, all, 1, 0.00125481, 0.00123303, -1.74%, -0.65 / -0.65, 49.2%, 0.046, 0.00128718 | 140, 1, 0.00125481, 0.00123303, -1.74, -0.65, -0.65, 49.2, 0.046, 0.00128718 | 0.48 | yes |
| y140_all_zip_s2_e30 | retrained, README split, 30 epochs, 140, all, 2, 0.00112643, 0.00111619, -0.91%, -0.40 / -0.40, 52.1%, 0.032, 0.00127783 | 140, 2, 0.00112643, 0.00111619, -0.91, -0.40, -0.40, 52.1, 0.032, 0.00127783 | 0.49 | yes |
| y140_type_zip_s0_e30 | retrained, README split, 30 epochs, 140, type, 0, 0.00130126, 0.00129722, -0.31%, -0.20 / -0.20, 50.2%, 0.027, 0.00131187 | 140, 0, 0.00130126, 0.00129722, -0.31, -0.20, -0.20, 50.2, 0.027, 0.00131187 | 0.47 | yes |
| y140_type_zip_s1_e30 | retrained, README split, 30 epochs, 140, type, 1, 0.00125481, 0.00125068, -0.33%, -0.26 / -0.26, 44.6%, 0.019, 0.00128718 | 140, 1, 0.00125481, 0.00125068, -0.33, -0.26, -0.26, 44.6, 0.019, 0.00128718 | 0.40 | yes |
| y140_type_zip_s2_e30 | retrained, README split, 30 epochs, 140, type, 2, 0.00112643, 0.00113813, +1.04%, +0.53 / +0.52, 48.2%, 0.026, 0.00127783 | 140, 2, 0.00112643, 0.00113813, +1.04, +0.53, +0.52, 48.2, 0.026, 0.00127783 | 0.41 | yes |

### 1d. Test and validation MSE by epoch (lead's section 4)

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| t140_full_zip_s0_stage1_e30 test | 30, 0.721273, 0.100994, 0.007085, 0.005538, 0.002002, 0.001463, 0.001511, 0.001569, 0.001610, 0.001461, 0.001435, 0.001315, 0.001301 | 30, 0.721273, 0.100994, 0.007085, 0.005538, 0.002002, 0.001463, 0.001511, 0.001569, 0.001610, 0.001461, 0.001435, 0.001315, 0.001301 | 0.37 | yes |
| t140_full_zip_s0_stage1_e30 validation | 30, 0.580903, 0.111039, 0.005731, 0.005671, 0.001755, 0.001292, 0.001369, 0.001454, 0.001495, 0.001361, 0.001335, 0.001217, 0.001207 | 30, 0.580903, 0.111039, 0.005731, 0.005671, 0.001755, 0.001292, 0.001369, 0.001454, 0.001495, 0.001361, 0.001335, 0.001217, 0.001207 | 0.49 | yes |
| t140_full_zip_s1_stage1_e30 test | 30, 0.813036, 0.171457, 0.011015, 0.004938, 0.002224, 0.001770, 0.001496, 0.001360, 0.001340, 0.001307, 0.001281, 0.001278, 0.001255 | 30, 0.813036, 0.171457, 0.011015, 0.004938, 0.002224, 0.001770, 0.001496, 0.001360, 0.001340, 0.001307, 0.001281, 0.001278, 0.001255 | 0.43 | yes |
| t140_full_zip_s1_stage1_e30 validation | 30, 0.652901, 0.149234, 0.008894, 0.003853, 0.001861, 0.001515, 0.001313, 0.001247, 0.001210, 0.001207, 0.001172, 0.001180, 0.001151 | 30, 0.652901, 0.149234, 0.008894, 0.003853, 0.001861, 0.001515, 0.001313, 0.001247, 0.001210, 0.001207, 0.001172, 0.001180, 0.001151 | 0.31 | yes |
| t140_full_zip_s2_stage1_e30 test | 30, 0.811961, 0.043535, 0.019950, 0.003218, 0.001771, 0.001364, 0.001199, 0.001180, 0.001156, 0.001162, 0.001141, 0.001138, 0.001126 | 30, 0.811961, 0.043535, 0.019950, 0.003218, 0.001771, 0.001364, 0.001199, 0.001180, 0.001156, 0.001162, 0.001141, 0.001138, 0.001126 | 0.48 | yes |
| t140_full_zip_s2_stage1_e30 validation | 30, 0.651924, 0.038160, 0.018537, 0.002666, 0.001513, 0.001217, 0.001117, 0.001137, 0.001101, 0.001126, 0.001097, 0.001102, 0.001085 | 30, 0.651924, 0.038160, 0.018537, 0.002666, 0.001513, 0.001217, 0.001117, 0.001137, 0.001101, 0.001126, 0.001097, 0.001102, 0.001085 | 0.41 | yes |
| t140_notext_zip_s0_stage1_e30 test | 30, 0.677472, 0.053163, 0.006494, 0.003470, 0.001863, 0.001610, 0.001477, 0.001422, 0.001429, 0.001390, 0.001366, 0.001334, 0.001312 | 30, 0.677472, 0.053163, 0.006494, 0.003470, 0.001863, 0.001610, 0.001477, 0.001422, 0.001429, 0.001390, 0.001366, 0.001334, 0.001312 | 0.49 | yes |
| t140_notext_zip_s0_stage1_e30 validation | 30, 0.548150, 0.044238, 0.005628, 0.002915, 0.001638, 0.001404, 0.001237, 0.001196, 0.001177, 0.001152, 0.001146, 0.001134, 0.001122 | 30, 0.548150, 0.044238, 0.005628, 0.002915, 0.001638, 0.001404, 0.001237, 0.001196, 0.001177, 0.001152, 0.001146, 0.001134, 0.001122 | 0.46 | yes |
| t140_notext_zip_s1_stage1_e30 test | 30, 0.716241, 0.035791, 0.010213, 0.004663, 0.002415, 0.001883, 0.001577, 0.001700, 0.001389, 0.001478, 0.001319, 0.001348, 0.001287 | 30, 0.716241, 0.035791, 0.010213, 0.004663, 0.002415, 0.001883, 0.001577, 0.001700, 0.001389, 0.001478, 0.001319, 0.001348, 0.001287 | 0.49 | yes |
| t140_notext_zip_s1_stage1_e30 validation | 30, 0.563401, 0.034393, 0.009453, 0.004266, 0.002150, 0.001753, 0.001465, 0.001585, 0.001279, 0.001362, 0.001208, 0.001233, 0.001172 | 30, 0.563401, 0.034393, 0.009453, 0.004266, 0.002150, 0.001753, 0.001465, 0.001585, 0.001279, 0.001362, 0.001208, 0.001233, 0.001172 | 0.49 | yes |
| t140_notext_zip_s2_stage1_e30 test | 30, 0.809210, 0.042955, 0.016877, 0.004478, 0.001789, 0.001590, 0.001457, 0.001404, 0.001363, 0.001338, 0.001306, 0.001296, 0.001278 | 30, 0.809210, 0.042955, 0.016877, 0.004478, 0.001789, 0.001590, 0.001457, 0.001404, 0.001363, 0.001338, 0.001306, 0.001296, 0.001278 | 0.50 | yes |
| t140_notext_zip_s2_stage1_e30 validation | 30, 0.650103, 0.033768, 0.014643, 0.004091, 0.001790, 0.001616, 0.001477, 0.001412, 0.001381, 0.001346, 0.001319, 0.001301, 0.001283 | 30, 0.650103, 0.033768, 0.014643, 0.004091, 0.001790, 0.001616, 0.001477, 0.001412, 0.001381, 0.001346, 0.001319, 0.001301, 0.001283 | 0.42 | yes |
| t70_full_zip_s0_stage1_e30 test | 30, 0.813512, 0.097054, 0.022134, 0.019472, 0.003005, 0.001861, 0.000985, 0.001038, 0.001087, 0.001038, 0.001060, 0.000921, 0.000917 | 30, 0.813512, 0.097054, 0.022134, 0.019472, 0.003005, 0.001861, 0.000985, 0.001038, 0.001087, 0.001038, 0.001060, 0.000921, 0.000917 | 0.46 | yes |
| t70_full_zip_s0_stage1_e30 validation | 30, 0.651774, 0.080184, 0.021253, 0.021389, 0.002992, 0.001764, 0.000913, 0.000910, 0.000948, 0.000924, 0.000943, 0.000837, 0.000832 | 30, 0.651774, 0.080184, 0.021253, 0.021389, 0.002992, 0.001764, 0.000913, 0.000910, 0.000948, 0.000924, 0.000943, 0.000837, 0.000832 | 0.45 | yes |
| t70_full_zip_s1_stage1_e30 test | 30, 0.688817, 0.099517, 0.024280, 0.005746, 0.002231, 0.001556, 0.001142, 0.000892, 0.001014, 0.000818, 0.000850, 0.000784, 0.000782 | 30, 0.688817, 0.099517, 0.024280, 0.005746, 0.002231, 0.001556, 0.001142, 0.000892, 0.001014, 0.000818, 0.000850, 0.000784, 0.000782 | 0.48 | yes |
| t70_full_zip_s1_stage1_e30 validation | 30, 0.550654, 0.092177, 0.024343, 0.005655, 0.001836, 0.001244, 0.001006, 0.000833, 0.000907, 0.000772, 0.000781, 0.000735, 0.000728 | 30, 0.550654, 0.092177, 0.024343, 0.005655, 0.001836, 0.001244, 0.001006, 0.000833, 0.000907, 0.000772, 0.000781, 0.000735, 0.000728 | 0.47 | yes |
| t70_full_zip_s2_stage1_e30 test | 25, 0.692840, 0.035341, 0.005211, 0.003385, 0.002133, 0.001044, 0.001325, 0.000978, 0.000987, 0.001020, 0.001013, 0.001132, 0.001178 | 25, 0.692840, 0.035341, 0.005211, 0.003385, 0.002133, 0.001044, 0.001325, 0.000978, 0.000987, 0.001020, 0.001013, 0.001132, 0.001178 | 0.47 | yes |
| t70_full_zip_s2_stage1_e30 validation | 25, 0.561207, 0.032718, 0.004672, 0.003225, 0.002056, 0.000931, 0.001134, 0.000838, 0.000850, 0.000898, 0.000897, 0.001033, 0.001084 | 25, 0.561207, 0.032718, 0.004672, 0.003225, 0.002056, 0.000931, 0.001134, 0.000838, 0.000850, 0.000898, 0.000897, 0.001033, 0.001084 | 0.47 | yes |
| t70_notext_zip_s0_stage1_e30 test | 30, 0.640960, 0.034755, 0.013906, 0.004502, 0.001405, 0.001136, 0.000872, 0.000782, 0.000787, 0.000750, 0.000737, 0.000702, 0.000684 | 30, 0.640960, 0.034755, 0.013906, 0.004502, 0.001405, 0.001136, 0.000872, 0.000782, 0.000787, 0.000750, 0.000737, 0.000702, 0.000684 | 0.38 | yes |
| t70_notext_zip_s0_stage1_e30 validation | 30, 0.494277, 0.027688, 0.011829, 0.003878, 0.001169, 0.000957, 0.000804, 0.000737, 0.000756, 0.000709, 0.000699, 0.000654, 0.000640 | 30, 0.494277, 0.027688, 0.011829, 0.003878, 0.001169, 0.000957, 0.000804, 0.000737, 0.000756, 0.000709, 0.000699, 0.000654, 0.000640 | 0.49 | yes |
| t70_notext_zip_s1_stage1_e30 test | 30, 0.672203, 0.048736, 0.014361, 0.004275, 0.002603, 0.001971, 0.001468, 0.001306, 0.001289, 0.001244, 0.001236, 0.001195, 0.001182 | 30, 0.672203, 0.048736, 0.014361, 0.004275, 0.002603, 0.001971, 0.001468, 0.001306, 0.001289, 0.001244, 0.001236, 0.001195, 0.001182 | 0.47 | yes |
| t70_notext_zip_s1_stage1_e30 validation | 30, 0.520554, 0.046655, 0.012187, 0.003659, 0.002374, 0.001788, 0.001350, 0.001221, 0.001200, 0.001170, 0.001157, 0.001121, 0.001103 | 30, 0.520554, 0.046655, 0.012187, 0.003659, 0.002374, 0.001788, 0.001350, 0.001221, 0.001200, 0.001170, 0.001157, 0.001121, 0.001103 | 0.50 | yes |
| t70_notext_zip_s2_stage1_e30 test | 30, 0.713584, 0.072535, 0.014624, 0.006076, 0.002407, 0.001682, 0.001182, 0.000935, 0.000989, 0.000905, 0.000907, 0.000831, 0.000806 | 30, 0.713584, 0.072535, 0.014624, 0.006076, 0.002407, 0.001682, 0.001182, 0.000935, 0.000989, 0.000905, 0.000907, 0.000831, 0.000806 | 0.46 | yes |
| t70_notext_zip_s2_stage1_e30 validation | 30, 0.575591, 0.066121, 0.012551, 0.005260, 0.002128, 0.001466, 0.001077, 0.000925, 0.000953, 0.000924, 0.000915, 0.000874, 0.000842 | 30, 0.575591, 0.066121, 0.012551, 0.005260, 0.002128, 0.001466, 0.001077, 0.000925, 0.000953, 0.000924, 0.000915, 0.000874, 0.000842 | 0.44 | yes |

### 1e. Other recomputed values

| quantity | lead | mine | abs diff |
|---|---|---|---|
| test MSE over repeat-last-bar, 70 bars, full | 2.59, 2.20, 2.76 | 2.585, 2.204, 2.756 | 0 at printed digits |
| same, 70 bars, text removed | 1.93, 3.33, 2.27 | 1.928, 3.332, 2.272 | 0 at printed digits |
| same, 140 bars, full | 2.19, 2.11, 1.90 | 2.190, 2.112, 1.896 | 0 at printed digits |
| same, 140 bars, text removed | 2.21, 2.17, 2.15 | 2.208, 2.166, 2.150 | 0 at printed digits |
| 70 bars, text removed over full | 0.75, 1.51, 0.82 (paper 5.25) | 0.746, 1.512, 0.825 (paper 5.249) | 0 at printed digits |
| 70 bars, text removed over paper's 0.00340 | 0.20 to 0.35 | 0.201, 0.348, 0.237 | 0 at printed digits |
| 70 bars, full over paper's 0.0006478 | 1.21 to 1.51 | 1.416, 1.207, 1.509 | 0 at printed digits |
| 140 bars, full over paper's 0.0010756 | 1.05 to 1.21 | 1.210, 1.167, 1.047 | 0 at printed digits |
| 140 bars, text removed over paper's 0.00120 | 1.06 to 1.09 | 1.093, 1.073, 1.065 | 0 at printed digits |
| 140 bars seed 2, wrong text against text removed | 12.6 and 10.9 percent below | 12.6 and 10.9 percent below | 0 |
| wrong-text z by date, 12 runs | -0.81 to +0.58 | -0.808 to +0.575 | 0 at printed digits |
| examples worse, 12 runs | 44.6 to 54.4 percent | 44.59 to 54.43 percent | 0 at printed digits |
| wrong-text evaluations on retrained models beyond two standard errors | 0 of 36 | 0 of 36, largest abs z 1.83 (`x35_type_zip_shuf_s1`) | 0 |
| gap between training END and wrong-text start | 6 to 32 s | 6 to 32 s | 0 |

## 2. Checklist items

### Item 1. Aggregates

All 24 rows recompute. Largest differences: 4.3e-19 (batch mean), 2.2e-19 (plain mean), 1.1e-19 (repeat-last-bar), 2.2e-19 against `upstream_mse`. Every n is 305.

### Item 2. The twelve training runs (G1)

- Identity: every run holds the ids, targets and inputs of `e70_full_zip` or `e140_full_zip`, in the same order.
- Export against log: I applied upstream's rule (first epoch with the lowest validation MSE) to my own parse of each cluster log. Selected epochs 30 in 11 runs and 25 in `t70_full_zip_s2_stage1_e30`, equal to the last `Saving Best Model` line of each log. The printed test MSE at that epoch equals `upstream_mse` with difference exactly 0.0 in all twelve. All twelve logs have 30 complete epochs and a `DONE` line.
- Launch lines: `len`, `--seq-len` and `--pred-len` equal the horizon. Seed as named in both the `RUN` and `LAUNCH` lines. Order zip, init stage1 with the `MOMENT_INIT` line present, `--epochs 30`, no `--shuffle`, output path equal to the run's own folder. Code 4bada28 (full) and 5f74f68 (text removed), whose `CAMEF/` trees I confirmed in my first report to equal those of the 10-epoch runs. Each export's meta names the run's own `best_model.pth`.
- Determinism: in all twelve runs epochs 1 to 10 print validation and test MSE exactly equal to the 10-epoch run of the same horizon, arm and seed.
- Pairs: every value of section 2 matches (table 1b), including the new released-against-arm columns of the 10-epoch blocks.

### Item 3. The readings of SPEC A8, addition 9 (G2 to G4)

I applied the rules myself.
- Fitted: every arm is below 5 times repeat-last-bar in all three seeds at both horizons (1.93 to 3.33 at 70 bars, 1.90 to 2.21 at 140 bars). Both arms count as fitted. G2 follows.
- Direction by the A6 rule:
  - 70 bars: the full model is below in 1 of 3 seeds, so "not determined".
  - 140 bars: the full model is below in 3 of 3, but z by date is beyond -2 in only one seed (-0.12, -0.60, -2.10), so "not determined".
  - The seed 2 value sits just past the line: -2.10 cluster-robust, -2.05 as a t over date means, -2.11 by example. On the plain mean over examples every sign is unchanged (-0.87, -2.53, -11.85 percent at 140 bars, +33.9, -34.0, +21.2 at 70).
  - G3 follows.
- The 70-bar gap: text removed over full is 0.746, 1.512, 0.825. It is at least 2 in 0 of 3 seeds. G4 follows.
- The G3 tally over both fitted settings (full lower in 10 of 18 pairs, five horizon-setting cells "not determined", one "contradicts") is right. As in my first report, the shuffled 35 and 70 bar pairs of a seed share one split, so the 18 pairs rest on fewer independent test sets than 18.

### Item 4. Released checkpoints against the retrained arms (G5)

- 70 bars: released against full -31.0, -19.1, -35.3 percent (z by date -3.43, -2.20, -3.74), against text removed -7.5, -46.5, -21.5 percent (z -0.87, -3.80, -1.92).
- 140 bars: against full -33.3, -30.8, -23.0 (z -4.35, -3.29, -2.65), against text removed -33.8, -32.6, -32.1 (z -3.82, -3.97, -2.71). All match.
- The released checkpoint is below both arms in all 12 comparisons on the point estimate, and beyond two standard errors in 10 of 12. The two exceptions are both against the 70-bar text-removed arm (seeds 0 and 2).
- The reading that its margin does not depend on whether the retrained model reads the text is supported. At 140 bars the margins against the two arms are nearly equal in every seed.

### Item 5. Trajectory (G6)

Every bullet holds against my parse of the twelve logs.
- Selected epoch last in 11 of 12, the exception `t70_full_zip_s2_stage1_e30` at 25.
- At epoch 20, five of six 70-bar runs are above 5 times repeat-last-bar (0.001774). The exception is the text-removed run of seed 0 at 0.001405. All six 140-bar runs are below 0.002971.
- Widest span over epochs 26 to 30: 29.7 percent, 0.000782 to 0.001014 (full, seed 1, 70 bars).
- The full run of seed 0 at 140 bars goes 0.007085, 0.016435, 0.035839 at epochs 10 to 12. The full run of seed 0 at 70 bars goes 0.004922, 0.013744, 0.019472 at epochs 13 to 15.
- The text-removed crossings of 0.0034 are as stated: seed 0 0.004314 and 0.0023 at epochs 16 and 17, seed 1 0.004473 and 0.00276 at 16 and 17, seed 2 0.003842 and 0.002428 at 18 and 19.

Whether the last bullet goes too far: yes, as placed, even with its disclaimer. It carries no information about the paper, for three reasons.
- It is not specific to the text-removed arm or to 70 bars. Every one of the 18 runs of the 30-epoch extension, at every horizon and in both arms, starts near 0.7 and ends near 0.001, so each passes 0.0034 somewhere. The 70-bar full runs pass it at epochs 15 to 20, and the 35-bar text-removed runs sit near it at epochs 12 to 19. "An arm that had not finished fitting would show such a value" is true of any value between about 0.7 and 0.001.
- The paper's cell is one half of a pair. At the epochs where a 70-bar text-removed run is near 0.0034 (15 to 20), the full run of the same seed stands at 0.0022 to 0.018, not near the paper's 0.00065. No 70-bar full run reaches 0.00065 at any epoch (its minimum is 0.000782). The largest text-removed over full ratio at any epoch of any 70-bar seed is 2.9 (seed 2, epoch 4, both arms far from fitted), against the paper's 5.25. So no single epoch of these runs looks like the paper's 70-bar pair, and the observation as written can be read as pointing to one that does.
- At the published 10 epochs, the setting the paper states, the 70-bar text-removed arm is at 0.0127 to 0.0144 (README) or 0.00057 to 0.00086 (shuffled), nowhere near 0.0034 either.

I would drop the sentence. If it stays, it should be followed by the two facts above: every run passes that value, and no epoch of any seed reproduces the paper's pair.

### Item 6. Wrong-text check (G7)

- For all twelve `y*_e30` runs: ids, targets and inputs equal the factual export of the same checkpoint. `text_ids` differs from `ids` for every example and is a permutation of the test ids. Under `type` every replacement has the example's own type (share 1.000), and under `all` 32 to 36 percent share the type by chance. `text_perm` and `perm_seed` match the name.
- The changes, z by example and by date, share worse, shift ratio and the text-removed column all match (table 1c). z by date and by example differ by at most 0.007.
- Reading by A8 addition 10: no permutation moves the error beyond two standard errors in any of the six models. The fitted 30-epoch models at 70 and 140 bars do not depend on which announcement they read.
- Seed 2 at 140 bars keeps a 12.6 and 10.9 percent lead over the text-removed model with the wrong text. Confirmed.
- "Null in 36 of 36 on fitted retrained models": confirmed. The largest absolute z over the 36 is 1.83. One of the 36 factual models (shuffled, 70 bars, seed 0) sits at 4.97 times repeat-last-bar, just inside the threshold of 5 that defines "fitted".
- One limit, not a defect: the forecast moves less with the text at 30 epochs (shift ratios 0.019 to 0.097 at 70 and 140 bars) than in the shuffled models. Part of the null is a text path that does little.

### Item 7. Order of events for the wrong-text jobs (G8)

- Each `y*_e30` meta carries the same `checkpoint_sha256` as the factual export of the same training run, and names that run's `best_model.pth`.
- Each wrong-text log's `start=` is 6 to 32 seconds after the `END` line of its training log (training ENDs 02:09:53Z to 03:47:57Z on 2026-11-25). Each export's meta time is later still. G8's second bullet is confirmed.
- The submission time (19:35 local) and the `afterok` dependency are recorded only in JOBS.md. I have no Slurm accounting to check them. The job ids (2237610 to 2237631, after wave 11's 2218938) and the start times right after each training END are consistent with a held dependency.
- The lead's reading record: DATA_EXPOSURE.md lists a 19:34 read of training-loss lines and epoch counters with no validation or test value, then the first read of the results at 22:54 local. The last training job ended at 03:47:57Z, which is 22:47:57 local. DECISIONS.md D32 is stamped 22:58 and the file was last modified at 22:58:52. The records are consistent with the lead reading no validation or test value before all twelve runs had ended. I cannot check what was read.

### Item 8. The lead's readings

G1. Supported (item 2).

G2. Supported (item 3).

G3. Supported. The 140-bar "not determined" rests on one seed just past -2. It would also read "not determined" with seed 2 a little weaker, so the label is robust. The tally over 18 pairs carries the shared-split caveat.

G4. Supported.

G5. Supported. 10 of 12 comparisons are beyond two standard errors.

G6. All numbers supported. The last bullet goes too far as placed (item 5).

G7. Supported.

G8. Supported as far as the files can show it.

D32 and the report, sentence by sentence, on 70 and 140 bars at 30 epochs (judged against `research_lead_report.md` as it now stands)

Supported as written
- Outcome item 3, the 140-bar part ("ahead in all three seeds, by 1, 3 and 12 percent, with only the last beyond two standard errors").
- Section 3's 140-bar direction bullet.
- Outcome item 6's figures for our models (-1.7 to +3.5 percent, all within one standard error, max abs z 0.86).
- The released 140-bar checkpoint rising in every one of its six permutations (+4.69 to +8.44 percent, z by date 1.06 to 2.95, beyond 2 in two). It is the only model with a rise in all six. The released 70-bar checkpoint rises in five of six.
- Section 10's "three seeds still agree in sign one time in four". That is right for agreement in either direction. For agreement in the paper's direction alone it is one time in eight.
- Section 7's 70-bar against 140-bar text-removed ordering (70 below 140 in every fitted seed, above only in README 10-epoch seeds 0 and 1).

Claims more than the evidence shows
1. "Absent under the shuffled split" (Outcome, "What the result supports"). Also "it does not appear under the shuffled split" (section 12), and in substance "under the shuffled split the 140-bar sign followed the seed" (sections 3 and 10, and D32's "the two fitted settings do not agree on a 140-bar effect").
   - Under the shuffled split the full model is ahead at 140 bars in seeds 0 and 1 (-19.3 and -4.6 percent) and behind in seed 2 (+24.4). Section 4 of the same report says seeds 0 and 1 "sit on the paper's pair in size and sign". The mean over seeds is against the full model only because of seed 2.
   - Across both fitted settings the full model is ahead in 5 of 6 140-bar runs. If there were no difference, 5 or more of 6 in the paper's direction would happen about 11 percent of the time (7/64, treating the six runs as independent). Beyond two standard errors it is ahead in one (-2.10) and behind in one (+4.04).
   - Correct statement: "mixed under the shuffled split (ahead in 2 of 3 seeds, behind in the third by 24 percent at 4 standard errors)". The two settings lean the same way in 5 of 6 runs and disagree on the size of the third shuffled seed. "Absent" is wrong. "Do not agree" overstates.
2. The released 140-bar checkpoint's wrong-text rise as a "weak sign in the paper's direction" (section 10, and Outcome item 6 and section 12, which present it as the one model that responds). The figures are right, but the report drops the caveat it recorded in D19.
   - Under candidate A the released checkpoint was trained on about 60 percent of these README test examples with their own texts. A model that has fitted (window, own text) pairs can lose accuracy when the pairing is broken without using the announcement's content in any way that carries to new events.
   - Under candidate B these examples were held out and the rise would mean what section 10 says. The report itself cannot choose between A and B.
   - The six permutations are six reshufflings of one checkpoint on the same 305 examples, so they are not six independent tests. Two of six beyond 2, with a largest z of 2.95, is weaker than it sounds.
   - Our own 30-epoch 140-bar models, trained on the README train split and so holding these examples out, show no rise (-1.74 to +1.04 percent).
   - Correct statement: the rise is a sign that this checkpoint's accuracy depends on the pairing of window and text. Whether that is use of content or recall of trained pairs cannot be told from the release. Section 10 should say so where it calls it a sign in the paper's direction.
3. Section 12, "Cells of the paper matched in size by retraining, all under the labeled 30-epoch extension", and its "Not matched" list. This is too narrow, and it reads as if only the extension matched anything.
   - The shuffled split at 10 epochs also matches cells in size in some seeds. Full at 35 bars 0.93 and 1.02 times (seeds 1 and 2). Full at 140 bars 0.94 and 1.14 times and text removed at 140 bars 1.05 and 1.07 times (seeds 0 and 1). Text removed at 35 bars 0.75 to 1.33 times.
   - "Not matched: the full model at 35 bars (1.4 to 1.9 times)" holds for the 30-epoch setting only.
4. Outcome item 4, "That is the nearest this study comes to the paper's pair" for the 30-epoch 140-bar row. In levels, shuffled seeds 0 and 1 at 140 bars are as close (full 0.94 and 1.14 times, text removed 1.05 and 1.07 times, full ahead by 19 and 5 percent against the paper's 10). The 30-epoch row is the nearest in sign consistency over three seeds on one test set, not in levels. That is what the sentence should say.
5. The 70-bar observation (section 7 and D32), item 5 above.

Summary statements that cover all three horizons
- "Five of the six cells read not determined, shuffled 70 bars reads contradicts": holds.
- "Full lower in 10 of 18 pairs": holds, with the shared-split caveat.
- "Wrong text is a null in 36 of 36 evaluations on fitted retrained models": holds.
- "No model beats repeating the last bar, the best is 1.3 times above it": holds. The new runs are 1.90 to 3.33 times above.
- "Running the README command for 30 epochs does it [reaches the paper's error size] at all three horizons": holds on the threshold of 5, with the 70-bar text-removed arm well below the paper's cell rather than at it.
- "Incremental information from event text: not supported": holds. No horizon in either setting meets the A6 rule, and every fitted retrained model is indifferent to which announcement it reads.
- "A gain from the broader multimodal architecture: not established": holds as a conclusion, but its supporting clause "absent under the shuffled split" must change (note 1).

### Item 9. Anything else

1. JOBS.md has a gap in the wave 12 job ids (2237613 to 2237622 are not CAMEF jobs). Nothing is missing: all twelve `y*_e30` logs and exports exist.
2. `research_lead_report.md` line 3 still says the 70 and 140 bar runs "are with the independent verifier". That is expected until this verdict is entered.
3. "In 11 of 12 the selected epoch is the last one, so validation was still falling when the schedule ended": the last epoch had the lowest validation MSE of the run. That is slightly weaker than "still falling", since a flat or noisy tail can also end on its minimum. It does not change any reading.

## 3. What I could not check, and why

- Slurm submission times and the `afterok` dependency (no accounting on this machine). Only JOBS.md records them, and the log start times are consistent with them.
- What the lead read and when, beyond the consistency of DATA_EXPOSURE.md, DECISIONS.md and the file times with the log END lines.
- The paper itself (no network). Paper values are taken from SPEC and the lead's files.
- The checkpoints, which are not on this machine. Their identity rests on `checkpoint_sha256` in the metas.
