# Verification 2, follow-up: own-split exports, the 30-epoch runs at 35 bars and the checks on their checkpoints

VERDICT: CONFIRMED WITH NOTES. Every number in `lead_numbers_followup.md` recomputes from the saved exports, logs and raw files with my own code (1264 compared cells, 0 mismatches at printed precision), and F1 to F6, F8, F9 and F11 hold, but the inference of F7 and the statement in D30 that "the evidence leans to candidate A" claim more than the evidence shows, and F10's reading and one sentence of D30 need narrowing.

Verifier: the same independent subagent as `verification_retrained.md`. CPU only, no network, no GPU, no model run. Date 2026-11-24.
Scripts: `reports/verifier_work_2/fu.py` (all recomputations, my own code, sharing only my own `common.py`), `fu_report.py` (assembles this file). None of the lead's table scripts was read or imported, including the versions at `cb7db62`.

Definitions are as in my earlier report: per-example squared error over 4 channels and L steps in float64, batch mean over consecutive batches of 10 in file order, repeat-last-bar from the last input bar, paired z by example, and the cluster-robust paired z grouped by announcement date. Where the lead uses plain means (section 2), I use plain means. GDP is event type 3.

## 1. Recomputed numbers beside the lead's

### 1a. New runs with an export (lead's section 1)

The lead printed these at full precision, so differences are float summation noise. The last three columns compare my own parse of the cluster log with the lead's.

| run | n | batch mean, mine | abs diff to lead | example mean, mine | abs diff to lead | repeat-last-bar batch mean, mine | abs diff to lead | abs diff to upstream_mse | best epoch mine / lead | abs diff lowest validation MSE | abs diff log test MSE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| r35_full_train_zip_s0 | 916 | 0.011527319893477994 | 5.2e-18 | 0.011576911541354568 | 1.7e-18 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_full_train_zip_s0_e30 | 916 | 0.0010191464685683253 | 4.3e-19 | 0.0010227675102820438 | 2.2e-19 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_full_train_zip_s1 | 916 | 0.013987361746688387 | 0.0e+00 | 0.014046122076824706 | 1.7e-18 | 0.00032041929557572504 | 0.0e+00 | 3.5e-18 |  |  |  |
| r35_full_train_zip_s1_e30 | 916 | 0.00094212285747817266 | 3.3e-19 | 0.00094563298215755327 | 1.1e-19 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_full_train_zip_s2 | 916 | 0.013273837822952749 | 3.5e-18 | 0.013330092205677015 | 1.7e-18 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_full_train_zip_s2_e30 | 916 | 0.00086799417464544749 | 1.1e-19 | 0.00087007580677457943 | 0.0e+00 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_notext_train_zip_s0 | 916 | 0.0076816313124041056 | 1.7e-18 | 0.007710136140517629 | 1.7e-18 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_notext_train_zip_s0_e30 | 916 | 0.00070378688201204855 | 0.0e+00 | 0.0007066095402858849 | 0.0e+00 | 0.00032041929557572504 | 0.0e+00 | 1.1e-19 |  |  |  |
| r35_notext_train_zip_s1 | 916 | 0.012539199348973211 | 1.7e-18 | 0.012588363129583191 | 0.0e+00 | 0.00032041929557572504 | 0.0e+00 | 1.7e-18 |  |  |  |
| r35_notext_train_zip_s1_e30 | 916 | 0.00080507506991758706 | 2.2e-19 | 0.00080795239171940726 | 1.1e-19 | 0.00032041929557572504 | 0.0e+00 | 0.0e+00 |  |  |  |
| r35_notext_train_zip_s2 | 916 | 0.011560185607389343 | 0.0e+00 | 0.011610133560509847 | 0.0e+00 | 0.00032041929557572504 | 0.0e+00 | 1.7e-18 |  |  |  |
| r35_notext_train_zip_s2_e30 | 916 | 0.00056865176293690212 | 1.1e-19 | 0.00057083604198030933 | 0.0e+00 | 0.00032041929557572504 | 0.0e+00 | 1.1e-19 |  |  |  |
| s140_full_train_zip_shuf_s0 | 915 | 0.0011305770165974123 | 0.0e+00 | 0.0011338363778427805 | 4.3e-19 | 0.00070709538067949078 | 1.1e-19 | 2.2e-19 |  |  |  |
| s140_full_train_zip_shuf_s1 | 915 | 0.0010103629873018669 | 2.2e-19 | 0.0010147543078321808 | 6.5e-19 | 0.0007063272593780276 | 3.3e-19 | 2.2e-19 |  |  |  |
| s140_full_train_zip_shuf_s2 | 915 | 0.0022944982478293129 | 1.3e-18 | 0.0023038048383267609 | 4.3e-19 | 0.00073155232972449554 | 2.2e-19 | 4.3e-19 |  |  |  |
| s140_full_vali_zip_shuf_s0 | 306 | 0.0012088072777790063 | 2.2e-19 | 0.0012099441935398191 | 0.0e+00 | 0.00079091323495777933 | 1.1e-19 | 0.0e+00 |  |  |  |
| s140_full_vali_zip_shuf_s1 | 306 | 0.001050104921404687 | 0.0e+00 | 0.0010546706359441109 | 4.3e-19 | 0.00065347750434241166 | 0.0e+00 | 2.2e-19 |  |  |  |
| s140_full_vali_zip_shuf_s2 | 306 | 0.0022700503397312952 | 0.0e+00 | 0.0022903717017821617 | 0.0e+00 | 0.00064454046105803754 | 0.0e+00 | 0.0e+00 |  |  |  |
| s35_full_train_zip_shuf_s0 | 916 | 0.0007530382652167968 | 2.2e-19 | 0.00075520321521575112 | 1.1e-19 | 0.00033989010517010822 | 0.0e+00 | 1.1e-19 |  |  |  |
| s35_full_train_zip_shuf_s1 | 916 | 0.00046436052936007789 | 1.1e-19 | 0.00046559849275357797 | 5.4e-20 | 0.00036169823051602443 | 5.4e-20 | 0.0e+00 |  |  |  |
| s35_full_train_zip_shuf_s2 | 916 | 0.00053740306794002632 | 0.0e+00 | 0.00053380962647370332 | 1.1e-19 | 0.00031564736102005815 | 1.1e-19 | 0.0e+00 |  |  |  |
| s35_full_vali_zip_shuf_s0 | 306 | 0.00087843713246407284 | 0.0e+00 | 0.00087685805406556919 | 0.0e+00 | 0.00039082251760256143 | 1.1e-19 | 1.1e-19 |  |  |  |
| s35_full_vali_zip_shuf_s1 | 306 | 0.00051253412892232587 | 0.0e+00 | 0.00051628114425529396 | 0.0e+00 | 0.00036048245396449557 | 1.1e-19 | 0.0e+00 |  |  |  |
| s35_full_vali_zip_shuf_s2 | 306 | 0.00066463523408486218 | 1.1e-19 | 0.00067222606754255721 | 1.1e-19 | 0.00044716903422986458 | 5.4e-20 | 1.1e-19 |  |  |  |
| s70_full_train_zip_shuf_s0 | 916 | 0.0017024924018855885 | 4.3e-19 | 0.0017071120259233477 | 4.3e-19 | 0.00040785698619621758 | 0.0e+00 | 2.2e-19 |  |  |  |
| s70_full_train_zip_shuf_s1 | 916 | 0.0006422371399659397 | 3.3e-19 | 0.0006444783639290839 | 0.0e+00 | 0.00042237363340667046 | 1.6e-19 | 1.1e-19 |  |  |  |
| s70_full_train_zip_shuf_s2 | 916 | 0.0011380561800856965 | 0.0e+00 | 0.0011333067180615279 | 0.0e+00 | 0.00037521446590653375 | 5.4e-20 | 0.0e+00 |  |  |  |
| s70_full_vali_zip_shuf_s0 | 306 | 0.0017315687332734528 | 4.3e-19 | 0.0017446598931740625 | 6.5e-19 | 0.00045761529303477025 | 0.0e+00 | 0.0e+00 |  |  |  |
| s70_full_vali_zip_shuf_s1 | 306 | 0.00070347703980469479 | 1.1e-19 | 0.00070357071196002548 | 0.0e+00 | 0.00042432495296975846 | 0.0e+00 | 1.1e-19 |  |  |  |
| s70_full_vali_zip_shuf_s2 | 306 | 0.0011894078505048644 | 0.0e+00 | 0.001199719792113097 | 2.2e-19 | 0.00054137615953565713 | 1.1e-19 | 2.2e-19 |  |  |  |
| t35_full_zip_s0_stage1_e30 | 305 | 0.00092736635405342839 | 0.0e+00 | 0.00094077991848060644 | 1.1e-19 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t35_full_zip_s1_stage1_e30 | 305 | 0.00078244862489074141 | 2.2e-19 | 0.00079402589747854088 | 0.0e+00 | 0.0003169213106842553 | 0.0e+00 | 2.2e-19 | 26 / 26 | 0.0e+00 | 0.0e+00 |
| t35_full_zip_s2_stage1_e30 | 305 | 0.00068753010506494567 | 2.2e-19 | 0.00069784633464965186 | 0.0e+00 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t35_notext_zip_s0_stage1_e30 | 305 | 0.00065604082573537655 | 1.1e-19 | 0.00066644149341062284 | 1.1e-19 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 | 28 / 28 | 0.0e+00 | 0.0e+00 |
| t35_notext_zip_s1_stage1_e30 | 305 | 0.0008154696171455947 | 2.2e-19 | 0.00082704568956654871 | 0.0e+00 | 0.0003169213106842553 | 0.0e+00 | 2.2e-19 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| t35_notext_zip_s2_stage1_e30 | 305 | 0.00076522270092022689 | 0.0e+00 | 0.00077757130838511639 | 0.0e+00 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 | 30 / 30 | 0.0e+00 | 0.0e+00 |
| y35_all_zip_s0_e30 | 305 | 0.00094473246947259859 | 0.0e+00 | 0.00095835209364795841 | 4.3e-19 | 0.0003169213106842553 | 0.0e+00 | 1.1e-19 |  |  |  |
| y35_all_zip_s1_e30 | 305 | 0.00079068343180641639 | 1.1e-19 | 0.00080277627294222768 | 0.0e+00 | 0.0003169213106842553 | 0.0e+00 | 1.1e-19 |  |  |  |
| y35_all_zip_s2_e30 | 305 | 0.00071142770709633726 | 0.0e+00 | 0.00072166581755147218 | 1.1e-19 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 |  |  |  |
| y35_type_zip_s0_e30 | 305 | 0.00091932070192043698 | 2.2e-19 | 0.00093276237286345155 | 2.2e-19 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 |  |  |  |
| y35_type_zip_s1_e30 | 305 | 0.00077492372922944067 | 0.0e+00 | 0.00078695528679915061 | 1.1e-19 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 |  |  |  |
| y35_type_zip_s2_e30 | 305 | 0.00067631571697327429 | 0.0e+00 | 0.00068449950455495661 | 0.0e+00 | 0.0003169213106842553 | 0.0e+00 | 0.0e+00 |  |  |  |

### 1b. Own-split exports, README checkpoints at 35 bars (section 2, first table)

For derived tables the lead printed rounded values. I give mine at the same digits and the largest difference in units of the last printed digit (0.5 or less is exact agreement after rounding).

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| 10 ep full s0 train all | 10, full, 0, train, all, 916, 0.01157691, 0.00032158, 36.000, 47.094 | 10, 0, 916, 0.01157691, 0.00032158, 36.000, 47.094 | 0.15 | yes |
| 10 ep full s0 train GDP | 10, full, 0, train, GDP, 88, 0.01278100, 0.00025662, 49.806, 35.829 | 10, 0, 88, 0.01278100, 0.00025662, 49.806, 35.829 | 0.33 | yes |
| 10 ep full s0 test all | 10, full, 0, test, all, 305, 0.01225048, 0.00032206, 38.038, 126.966 | 10, 0, 305, 0.01225048, 0.00032206, 38.038, 126.966 | 0.33 | yes |
| 10 ep full s0 test GDP | 10, full, 0, test, GDP, 106, 0.01079347, 0.00021856, 49.384, 163.003 | 10, 0, 106, 0.01079347, 0.00021856, 49.384, 163.003 | 0.44 | yes |
| 10 ep full s1 train all | 10, full, 1, train, all, 916, 0.01404612, 0.00032158, 43.678, 49.442 | 10, 1, 916, 0.01404612, 0.00032158, 43.678, 49.442 | 0.31 | yes |
| 10 ep full s1 train GDP | 10, full, 1, train, GDP, 88, 0.01843148, 0.00025662, 71.825, 53.175 | 10, 1, 88, 0.01843148, 0.00025662, 71.825, 53.175 | 0.33 | yes |
| 10 ep full s1 test all | 10, full, 1, test, all, 305, 0.01290550, 0.00032206, 40.072, 74.588 | 10, 1, 305, 0.01290550, 0.00032206, 40.072, 74.588 | 0.48 | yes |
| 10 ep full s1 test GDP | 10, full, 1, test, GDP, 106, 0.00781777, 0.00021856, 35.769, 49.772 | 10, 1, 106, 0.00781777, 0.00021856, 35.769, 49.772 | 0.31 | yes |
| 10 ep full s2 train all | 10, full, 2, train, all, 916, 0.01333009, 0.00032158, 41.452, 48.146 | 10, 2, 916, 0.01333009, 0.00032158, 41.452, 48.146 | 0.35 | yes |
| 10 ep full s2 train GDP | 10, full, 2, train, GDP, 88, 0.01841281, 0.00025662, 71.752, 59.202 | 10, 2, 88, 0.01841281, 0.00025662, 71.752, 59.202 | 0.33 | yes |
| 10 ep full s2 test all | 10, full, 2, test, all, 305, 0.01000217, 0.00032206, 31.057, 62.459 | 10, 2, 305, 0.01000217, 0.00032206, 31.057, 62.459 | 0.29 | yes |
| 10 ep full s2 test GDP | 10, full, 2, test, GDP, 106, 0.00317003, 0.00021856, 14.504, 49.139 | 10, 2, 106, 0.00317003, 0.00021856, 14.504, 49.139 | 0.20 | yes |
| 10 ep notext s0 train all | 10, notext, 0, train, all, 916, 0.00771014, 0.00032158, 23.976, 35.130 | 10, 0, 916, 0.00771014, 0.00032158, 23.976, 35.130 | 0.39 | yes |
| 10 ep notext s0 train GDP | 10, notext, 0, train, GDP, 88, 0.01052538, 0.00025662, 41.016, 43.341 | 10, 0, 88, 0.01052538, 0.00025662, 41.016, 43.341 | 0.33 | yes |
| 10 ep notext s0 test all | 10, notext, 0, test, all, 305, 0.00634318, 0.00032206, 19.696, 48.979 | 10, 0, 305, 0.00634318, 0.00032206, 19.696, 48.979 | 0.39 | yes |
| 10 ep notext s0 test GDP | 10, notext, 0, test, GDP, 106, 0.00264648, 0.00021856, 12.109, 31.668 | 10, 0, 106, 0.00264648, 0.00021856, 12.109, 31.668 | 0.40 | yes |
| 10 ep notext s1 train all | 10, notext, 1, train, all, 916, 0.01258836, 0.00032158, 39.145, 59.948 | 10, 1, 916, 0.01258836, 0.00032158, 39.145, 59.948 | 0.42 | yes |
| 10 ep notext s1 train GDP | 10, notext, 1, train, GDP, 88, 0.01588455, 0.00025662, 61.900, 119.083 | 10, 1, 88, 0.01588455, 0.00025662, 61.900, 119.083 | 0.35 | yes |
| 10 ep notext s1 test all | 10, notext, 1, test, all, 305, 0.01072409, 0.00032206, 33.298, 64.756 | 10, 1, 305, 0.01072409, 0.00032206, 33.298, 64.756 | 0.33 | yes |
| 10 ep notext s1 test GDP | 10, notext, 1, test, GDP, 106, 0.00599008, 0.00021856, 27.407, 40.227 | 10, 1, 106, 0.00599008, 0.00021856, 27.407, 40.227 | 0.46 | yes |
| 10 ep notext s2 train all | 10, notext, 2, train, all, 916, 0.01161013, 0.00032158, 36.103, 47.611 | 10, 2, 916, 0.01161013, 0.00032158, 36.103, 47.611 | 0.36 | yes |
| 10 ep notext s2 train GDP | 10, notext, 2, train, GDP, 88, 0.01252534, 0.00025662, 48.810, 63.106 | 10, 2, 88, 0.01252534, 0.00025662, 48.810, 63.106 | 0.48 | yes |
| 10 ep notext s2 test all | 10, notext, 2, test, all, 305, 0.01114128, 0.00032206, 34.594, 88.676 | 10, 2, 305, 0.01114128, 0.00032206, 34.594, 88.676 | 0.46 | yes |
| 10 ep notext s2 test GDP | 10, notext, 2, test, GDP, 106, 0.00828122, 0.00021856, 37.890, 96.101 | 10, 2, 106, 0.00828122, 0.00021856, 37.890, 96.101 | 0.38 | yes |
| 30 ep full s0 train all | 30, full, 0, train, all, 916, 0.00102277, 0.00032158, 3.180, 4.509 | 30, 0, 916, 0.00102277, 0.00032158, 3.180, 4.509 | 0.43 | yes |
| 30 ep full s0 train GDP | 30, full, 0, train, GDP, 88, 0.00102138, 0.00025662, 3.980, 2.451 | 30, 0, 88, 0.00102138, 0.00025662, 3.980, 2.451 | 0.33 | yes |
| 30 ep full s0 test all | 30, full, 0, test, all, 305, 0.00094078, 0.00032206, 2.921, 7.932 | 30, 0, 305, 0.00094078, 0.00032206, 2.921, 7.932 | 0.21 | yes |
| 30 ep full s0 test GDP | 30, full, 0, test, GDP, 106, 0.00078769, 0.00021856, 3.604, 12.013 | 30, 0, 106, 0.00078769, 0.00021856, 3.604, 12.013 | 0.33 | yes |
| 30 ep full s1 train all | 30, full, 1, train, all, 916, 0.00094563, 0.00032158, 2.941, 3.443 | 30, 1, 916, 0.00094563, 0.00032158, 2.941, 3.443 | 0.49 | yes |
| 30 ep full s1 train GDP | 30, full, 1, train, GDP, 88, 0.00103256, 0.00025662, 4.024, 2.698 | 30, 1, 88, 0.00103256, 0.00025662, 4.024, 2.698 | 0.33 | yes |
| 30 ep full s1 test all | 30, full, 1, test, all, 305, 0.00079403, 0.00032206, 2.465, 7.010 | 30, 1, 305, 0.00079403, 0.00032206, 2.465, 7.010 | 0.45 | yes |
| 30 ep full s1 test GDP | 30, full, 1, test, GDP, 106, 0.00052999, 0.00021856, 2.425, 9.002 | 30, 1, 106, 0.00052999, 0.00021856, 2.425, 9.002 | 0.45 | yes |
| 30 ep full s2 train all | 30, full, 2, train, all, 916, 0.00087008, 0.00032158, 2.706, 5.451 | 30, 2, 916, 0.00087008, 0.00032158, 2.706, 5.451 | 0.42 | yes |
| 30 ep full s2 train GDP | 30, full, 2, train, GDP, 88, 0.00086819, 0.00025662, 3.383, 6.174 | 30, 2, 88, 0.00086819, 0.00025662, 3.383, 6.174 | 0.33 | yes |
| 30 ep full s2 test all | 30, full, 2, test, all, 305, 0.00069785, 0.00032206, 2.167, 6.319 | 30, 2, 305, 0.00069785, 0.00032206, 2.167, 6.319 | 0.37 | yes |
| 30 ep full s2 test GDP | 30, full, 2, test, GDP, 106, 0.00049916, 0.00021856, 2.284, 9.872 | 30, 2, 106, 0.00049916, 0.00021856, 2.284, 9.872 | 0.32 | yes |
| 30 ep notext s0 train all | 30, notext, 0, train, all, 916, 0.00070661, 0.00032158, 2.197, 2.240 | 30, 0, 916, 0.00070661, 0.00032158, 2.197, 2.240 | 0.30 | yes |
| 30 ep notext s0 train GDP | 30, notext, 0, train, GDP, 88, 0.00069879, 0.00025662, 2.723, 1.862 | 30, 0, 88, 0.00069879, 0.00025662, 2.723, 1.862 | 0.41 | yes |
| 30 ep notext s0 test all | 30, notext, 0, test, all, 305, 0.00066644, 0.00032206, 2.069, 4.077 | 30, 0, 305, 0.00066644, 0.00032206, 2.069, 4.077 | 0.30 | yes |
| 30 ep notext s0 test GDP | 30, notext, 0, test, GDP, 106, 0.00056454, 0.00021856, 2.583, 5.111 | 30, 0, 106, 0.00056454, 0.00021856, 2.583, 5.111 | 0.49 | yes |
| 30 ep notext s1 train all | 30, notext, 1, train, all, 916, 0.00080795, 0.00032158, 2.512, 3.361 | 30, 1, 916, 0.00080795, 0.00032158, 2.512, 3.361 | 0.44 | yes |
| 30 ep notext s1 train GDP | 30, notext, 1, train, GDP, 88, 0.00075261, 0.00025662, 2.933, 3.054 | 30, 1, 88, 0.00075261, 0.00025662, 2.933, 3.054 | 0.34 | yes |
| 30 ep notext s1 test all | 30, notext, 1, test, all, 305, 0.00082705, 0.00032206, 2.568, 5.589 | 30, 1, 305, 0.00082705, 0.00032206, 2.568, 5.589 | 0.43 | yes |
| 30 ep notext s1 test GDP | 30, notext, 1, test, GDP, 106, 0.00095417, 0.00021856, 4.366, 7.287 | 30, 1, 106, 0.00095417, 0.00021856, 4.366, 7.287 | 0.31 | yes |
| 30 ep notext s2 train all | 30, notext, 2, train, all, 916, 0.00057084, 0.00032158, 1.775, 1.920 | 30, 2, 916, 0.00057084, 0.00032158, 1.775, 1.920 | 0.40 | yes |
| 30 ep notext s2 train GDP | 30, notext, 2, train, GDP, 88, 0.00045726, 0.00025662, 1.782, 1.397 | 30, 2, 88, 0.00045726, 0.00025662, 1.782, 1.397 | 0.44 | yes |
| 30 ep notext s2 test all | 30, notext, 2, test, all, 305, 0.00077757, 0.00032206, 2.414, 3.300 | 30, 2, 305, 0.00077757, 0.00032206, 2.414, 3.300 | 0.36 | yes |
| 30 ep notext s2 test GDP | 30, notext, 2, test, GDP, 106, 0.00080579, 0.00021856, 3.687, 6.719 | 30, 2, 106, 0.00080579, 0.00021856, 3.687, 6.719 | 0.47 | yes |

### 1c. Shuffled full checkpoints on their own splits (section 2, second table)

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| 35 bars s0 train | 35, 0, train, 916, 0.00075520, 0.00034088, 2.215, 5.013 | 35, 0, 916, 0.00075520, 0.00034088, 2.215, 5.013 | 0.43 | yes |
| 35 bars s0 test | 35, 0, test, 305, 0.00085899, 0.00031528, 2.725, 5.036 | 35, 0, 305, 0.00085899, 0.00031528, 2.725, 5.036 | 0.46 | yes |
| 35 bars s0 validation | 35, 0, validation, 306, 0.00087686, 0.00038676, 2.267, 4.388 | 35, 0, 306, 0.00087686, 0.00038676, 2.267, 4.388 | 0.41 | yes |
| 35 bars s1 train | 35, 1, train, 916, 0.00046560, 0.00036259, 1.284, 2.025 | 35, 1, 916, 0.00046560, 0.00036259, 1.284, 2.025 | 0.29 | yes |
| 35 bars s1 test | 35, 1, test, 305, 0.00043096, 0.00032353, 1.332, 2.055 | 35, 1, 305, 0.00043096, 0.00032353, 1.332, 2.055 | 0.44 | yes |
| 35 bars s1 validation | 35, 1, validation, 306, 0.00051628, 0.00036218, 1.425, 2.531 | 35, 1, 306, 0.00051628, 0.00036218, 1.425, 2.531 | 0.49 | yes |
| 35 bars s2 train | 35, 2, train, 916, 0.00053381, 0.00031249, 1.708, 2.742 | 35, 2, 916, 0.00053381, 0.00031249, 1.708, 2.742 | 0.45 | yes |
| 35 bars s2 test | 35, 2, test, 305, 0.00049923, 0.00034372, 1.452, 3.034 | 35, 2, 305, 0.00049923, 0.00034372, 1.452, 3.034 | 0.44 | yes |
| 35 bars s2 validation | 35, 2, validation, 306, 0.00067223, 0.00045236, 1.486, 3.009 | 35, 2, 306, 0.00067223, 0.00045236, 1.486, 3.009 | 0.39 | yes |
| 70 bars s0 train | 70, 0, train, 916, 0.00170711, 0.00040899, 4.174, 8.384 | 70, 0, 916, 0.00170711, 0.00040899, 4.174, 8.384 | 0.43 | yes |
| 70 bars s0 test | 70, 0, test, 305, 0.00184248, 0.00037413, 4.925, 10.376 | 70, 0, 305, 0.00184248, 0.00037413, 4.925, 10.376 | 0.47 | yes |
| 70 bars s0 validation | 70, 0, validation, 306, 0.00174466, 0.00045285, 3.853, 8.746 | 70, 0, 306, 0.00174466, 0.00045285, 3.853, 8.746 | 0.41 | yes |
| 70 bars s1 train | 70, 1, train, 916, 0.00064448, 0.00042333, 1.522, 2.678 | 70, 1, 916, 0.00064448, 0.00042333, 1.522, 2.678 | 0.48 | yes |
| 70 bars s1 test | 70, 1, test, 305, 0.00070894, 0.00041671, 1.701, 2.580 | 70, 1, 305, 0.00070894, 0.00041671, 1.701, 2.580 | 0.47 | yes |
| 70 bars s1 validation | 70, 1, validation, 306, 0.00070357, 0.00042509, 1.655, 3.014 | 70, 1, 306, 0.00070357, 0.00042509, 1.655, 3.014 | 0.29 | yes |
| 70 bars s2 train | 70, 2, train, 916, 0.00113331, 0.00037136, 3.052, 6.502 | 70, 2, 916, 0.00113331, 0.00037136, 3.052, 6.502 | 0.39 | yes |
| 70 bars s2 test | 70, 2, test, 305, 0.00126252, 0.00040280, 3.134, 6.474 | 70, 2, 305, 0.00126252, 0.00040280, 3.134, 6.474 | 0.41 | yes |
| 70 bars s2 validation | 70, 2, validation, 306, 0.00119972, 0.00054756, 2.191, 6.338 | 70, 2, 306, 0.00119972, 0.00054756, 2.191, 6.338 | 0.29 | yes |
| 140 bars s0 train | 140, 0, train, 915, 0.00113384, 0.00070754, 1.602, 2.463 | 140, 0, 915, 0.00113384, 0.00070754, 1.602, 2.463 | 0.50 | yes |
| 140 bars s0 test | 140, 0, test, 305, 0.00101689, 0.00060252, 1.688, 2.648 | 140, 0, 305, 0.00101689, 0.00060252, 1.688, 2.648 | 0.27 | yes |
| 140 bars s0 validation | 140, 0, validation, 306, 0.00120994, 0.00079391, 1.524, 2.385 | 140, 0, 306, 0.00120994, 0.00079391, 1.524, 2.385 | 0.42 | yes |
| 140 bars s1 train | 140, 1, train, 915, 0.00101475, 0.00070981, 1.430, 2.454 | 140, 1, 915, 0.00101475, 0.00070981, 1.430, 2.454 | 0.43 | yes |
| 140 bars s1 test | 140, 1, test, 305, 0.00118918, 0.00078518, 1.515, 2.336 | 140, 1, 305, 0.00118918, 0.00078518, 1.515, 2.336 | 0.48 | yes |
| 140 bars s1 validation | 140, 1, validation, 306, 0.00105467, 0.00065292, 1.615, 2.583 | 140, 1, 306, 0.00105467, 0.00065292, 1.615, 2.583 | 0.31 | yes |
| 140 bars s2 train | 140, 2, train, 915, 0.00230380, 0.00073076, 3.153, 7.701 | 140, 2, 915, 0.00230380, 0.00073076, 3.153, 7.701 | 0.48 | yes |
| 140 bars s2 test | 140, 2, test, 305, 0.00270284, 0.00075158, 3.596, 8.053 | 140, 2, 305, 0.00270284, 0.00075158, 3.596, 8.053 | 0.44 | yes |
| 140 bars s2 validation | 140, 2, validation, 306, 0.00229037, 0.00065245, 3.510, 8.703 | 140, 2, 306, 0.00229037, 0.00065245, 3.510, 8.703 | 0.42 | yes |

### 1d. The same examples regrouped by the README split (section 2, third table)

For each shuffled model I pooled its own train, test and validation exports and selected the README train ids (`m{L}_train_zip`) and README test ids (`e{L}_full_zip`). For the released checkpoint I used `m{L}_train_zip` and `e{L}_full_zip`.

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| 35 bars released all | 35, released, all, 916, 305, 2.340, 3.400, 1.453, 1.325, 1.487 | 35, 916, 305, 2.340, 3.400, 1.453, 1.325, 1.487 | 0.43 | yes |
| 35 bars released GDP | 35, released, GDP, 88, 106, 2.876, 4.137, 1.439, 1.510, 1.578 | 35, 88, 106, 2.876, 4.137, 1.439, 1.510, 1.578 | 0.47 | yes |
| 35 bars shuffled, seed 0 all | 35, shuffled, seed 0, all, 916, 305, 4.156, 6.795, 1.635, 2.283, 2.297 | 35, 916, 305, 4.156, 6.795, 1.635, 2.283, 2.297 | 0.48 | yes |
| 35 bars shuffled, seed 0 GDP | 35, shuffled, seed 0, GDP, 88, 106, 4.337, 9.108, 2.100, 3.255, 2.711 | 35, 88, 106, 4.337, 9.108, 2.100, 3.255, 2.711 | 0.40 | yes |
| 35 bars shuffled, seed 1 all | 35, shuffled, seed 1, all, 916, 305, 1.908, 2.636, 1.382, 1.331, 1.398 | 35, 916, 305, 1.908, 2.636, 1.382, 1.331, 1.398 | 0.50 | yes |
| 35 bars shuffled, seed 1 GDP | 35, shuffled, seed 1, GDP, 88, 106, 1.770, 2.755, 1.557, 1.388, 1.213 | 35, 88, 106, 1.770, 2.755, 1.557, 1.388, 1.213 | 0.38 | yes |
| 35 bars shuffled, seed 2 all | 35, shuffled, seed 2, all, 916, 305, 2.693, 3.094, 1.149, 1.625, 1.564 | 35, 916, 305, 2.693, 3.094, 1.149, 1.625, 1.564 | 0.48 | yes |
| 35 bars shuffled, seed 2 GDP | 35, shuffled, seed 2, GDP, 88, 106, 2.534, 3.865, 1.525, 1.592, 1.737 | 35, 88, 106, 2.534, 3.865, 1.525, 1.592, 1.737 | 0.39 | yes |
| 70 bars released all | 70, released, all, 916, 305, 2.621, 3.628, 1.384, 1.475, 1.782 | 70, 916, 305, 2.621, 3.628, 1.384, 1.475, 1.782 | 0.41 | yes |
| 70 bars released GDP | 70, released, GDP, 88, 106, 3.518, 4.208, 1.196, 1.400, 1.547 | 70, 88, 106, 3.518, 4.208, 1.196, 1.400, 1.547 | 0.30 | yes |
| 70 bars shuffled, seed 0 all | 70, shuffled, seed 0, all, 916, 305, 7.379, 12.140, 1.645, 4.040, 4.530 | 70, 916, 305, 7.379, 12.140, 1.645, 4.040, 4.530 | 0.42 | yes |
| 70 bars shuffled, seed 0 GDP | 70, shuffled, seed 0, GDP, 88, 106, 9.008, 14.634, 1.625, 5.614, 6.132 | 70, 88, 106, 9.008, 14.634, 1.625, 5.614, 6.132 | 0.49 | yes |
| 70 bars shuffled, seed 1 all | 70, shuffled, seed 1, all, 916, 305, 2.525, 3.406, 1.349, 1.586, 1.627 | 70, 916, 305, 2.525, 3.406, 1.349, 1.586, 1.627 | 0.30 | yes |
| 70 bars shuffled, seed 1 GDP | 70, shuffled, seed 1, GDP, 88, 106, 1.886, 2.963, 1.571, 1.487, 1.208 | 70, 88, 106, 1.886, 2.963, 1.571, 1.487, 1.208 | 0.34 | yes |
| 70 bars shuffled, seed 2 all | 70, shuffled, seed 2, all, 916, 305, 4.735, 10.105, 2.134, 2.708, 2.781 | 70, 916, 305, 4.735, 10.105, 2.134, 2.708, 2.781 | 0.44 | yes |
| 70 bars shuffled, seed 2 GDP | 70, shuffled, seed 2, GDP, 88, 106, 4.376, 14.216, 3.248, 2.820, 3.631 | 70, 88, 106, 4.376, 14.216, 3.248, 2.820, 3.631 | 0.43 | yes |
| 140 bars released all | 140, released, all, 915, 305, 2.145, 2.681, 1.250, 1.476, 1.457 | 140, 915, 305, 2.145, 2.681, 1.250, 1.476, 1.457 | 0.20 | yes |
| 140 bars released GDP | 140, released, GDP, 88, 106, 1.708, 3.103, 1.817, 1.645, 1.680 | 140, 88, 106, 1.708, 3.103, 1.817, 1.645, 1.680 | 0.48 | yes |
| 140 bars shuffled, seed 0 all | 140, shuffled, seed 0, all, 915, 305, 2.053, 3.139, 1.529, 1.492, 1.737 | 140, 915, 305, 2.053, 3.139, 1.529, 1.492, 1.737 | 0.38 | yes |
| 140 bars shuffled, seed 0 GDP | 140, shuffled, seed 0, GDP, 88, 106, 1.778, 5.022, 2.824, 1.394, 2.342 | 140, 88, 106, 1.778, 5.022, 2.824, 1.394, 2.342 | 0.45 | yes |
| 140 bars shuffled, seed 1 all | 140, shuffled, seed 1, all, 915, 305, 2.170, 2.666, 1.229, 1.447, 1.637 | 140, 915, 305, 2.170, 2.666, 1.229, 1.447, 1.637 | 0.49 | yes |
| 140 bars shuffled, seed 1 GDP | 140, shuffled, seed 1, GDP, 88, 106, 2.351, 3.388, 1.441, 1.833, 1.706 | 140, 88, 106, 2.351, 3.388, 1.441, 1.833, 1.706 | 0.40 | yes |
| 140 bars shuffled, seed 2 all | 140, shuffled, seed 2, all, 915, 305, 8.413, 8.202, 0.975, 3.500, 3.296 | 140, 915, 305, 8.413, 8.202, 0.975, 3.500, 3.296 | 0.25 | yes |
| 140 bars shuffled, seed 2 GDP | 140, shuffled, seed 2, GDP, 88, 106, 5.989, 6.902, 1.152, 4.752, 3.248 | 140, 88, 106, 5.989, 6.902, 1.152, 4.752, 3.248 | 0.47 | yes |

### 1e. Pair tables with the new released-against-arm columns (section 3)

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| 35 bars, zip order, MOMENT init stage1, 10 epochs, seed 0 | 0, 0.01207578, 0.00630991, 0.00978367, +91.4%, +9.06 / +8.80, 31.1%, 10 / 10, 0.010539 / 0.004872, 0.00031692, 0.00047297, -92.5%, -7.38 / -7.08, 95.7%, -96.1%, -11.76 / -11.53, 95.4% | 0, 0.01207578, 0.00630991, 0.00978367, +91.4, +9.06, +8.80, 31.1, 10, 10, 0.010539, 0.004872, 0.00031692, 0.00047297, -92.5, -7.38, -7.08, 95.7, -96.1, -11.76, -11.53, 95.4 | 0.49 | yes |
| 35 bars, zip order, MOMENT init stage1, 10 epochs, seed 1 | 1, 0.01288838, 0.01066502, 0.00531960, +20.8%, +1.90 / +1.82, 45.2%, 9 / 10, 0.010726 / 0.008458, 0.00031692, 0.00047297, -95.6%, -10.04 / -9.86, 95.1%, -96.3%, -9.38 / -8.88, 93.1% | 1, 0.01288838, 0.01066502, 0.00531960, +20.8, +1.90, +1.82, 45.2, 9, 10, 0.010726, 0.008458, 0.00031692, 0.00047297, -95.6, -10.04, -9.86, 95.1, -96.3, -9.38, -8.88, 93.1 | 0.47 | yes |
| 35 bars, zip order, MOMENT init stage1, 10 epochs, seed 2 | 2, 0.00996180, 0.01099868, 0.01409741, -9.4%, -1.13 / -1.08, 52.1%, 10 / 9, 0.007330 / 0.009596, 0.00031692, 0.00047297, -95.7%, -13.20 / -12.69, 94.1%, -95.3%, -7.87 / -7.48, 92.5% | 2, 0.00996180, 0.01099868, 0.01409741, -9.4, -1.13, -1.08, 52.1, 10, 9, 0.007330, 0.009596, 0.00031692, 0.00047297, -95.7, -13.20, -12.69, 94.1, -95.3, -7.87, -7.48, 92.5 | 0.48 | yes |
| 35 bars, zip order, MOMENT init stage1, 10 epochs, mean | mean, 0.01164199, 0.00932454, 0.00973356, +24.9% over seeds [0, 1, 2], 0.009532 / 0.007642 | 0.01164199, 0.00932454, +24.9, 0.009532, 0.007642 | 0.47 | yes |
| 35 bars, zip order, MOMENT init stage1, 30 epochs, seed 0 | 0, 0.00092737, 0.00065604, not run, +41.4%, +3.57 / +3.53, 23.3%, 30 / 28, 0.000855 / 0.000659, 0.00031692, 0.00047297, -27.9%, -2.32 / -2.31, 52.5%, -49.0%, -5.98 / -5.89, 72.5% | 0, 0.00092737, 0.00065604, +41.4, +3.57, +3.53, 23.3, 30, 28, 0.000855, 0.000659, 0.00031692, 0.00047297, -27.9, -2.32, -2.31, 52.5, -49.0, -5.98, -5.89, 72.5 | 0.45 | yes |
| 35 bars, zip order, MOMENT init stage1, 30 epochs, seed 1 | 1, 0.00078245, 0.00081547, not run, -4.0%, -0.31 / -0.31, 38.7%, 26 / 30, 0.000714 / 0.000743, 0.00031692, 0.00047297, -42.0%, -3.10 / -3.10, 62.6%, -39.6%, -3.53 / -3.52, 68.5% | 1, 0.00078245, 0.00081547, -4.0, -0.31, -0.31, 38.7, 26, 30, 0.000714, 0.000743, 0.00031692, 0.00047297, -42.0, -3.10, -3.10, 62.6, -39.6, -3.53, -3.52, 68.5 | 0.49 | yes |
| 35 bars, zip order, MOMENT init stage1, 30 epochs, seed 2 | 2, 0.00068753, 0.00076522, not run, -10.2%, -1.18 / -1.18, 37.0%, 30 / 30, 0.000561 / 0.000795, 0.00031692, 0.00047297, -38.2%, -4.48 / -4.47, 52.8%, -31.2%, -4.49 / -4.46, 66.6% | 2, 0.00068753, 0.00076522, -10.2, -1.18, -1.18, 37.0, 30, 30, 0.000561, 0.000795, 0.00031692, 0.00047297, -38.2, -4.48, -4.47, 52.8, -31.2, -4.49, -4.46, 66.6 | 0.49 | yes |
| 35 bars, zip order, MOMENT init stage1, 30 epochs, mean | mean, 0.00079912, 0.00074558, not run, +7.2% over seeds [0, 1, 2], 0.000710 / 0.000732 | 0.00079912, 0.00074558, +7.2, 0.000710, 0.000732 | 0.50 | yes |
| 35 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 0 | 0, 0.00086137, 0.00055255, not run, +55.9%, +3.94 / +3.75, 36.1%, 8 / 7, 0.000878 / 0.000671, 0.00031737, 0.00044628, -19.2%, -1.61 / -1.60, 54.1%, -48.2%, -5.79 / -5.57, 70.5% | 0, 0.00086137, 0.00055255, +55.9, +3.94, +3.75, 36.1, 8, 7, 0.000878, 0.000671, 0.00031737, 0.00044628, -19.2, -1.61, -1.60, 54.1, -48.2, -5.79, -5.57, 70.5 | 0.44 | yes |
| 35 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 1 | 1, 0.00045417, 0.00098505, not run, -53.9%, -3.20 / -3.19, 57.0%, 10 / 9, 0.000513 / 0.000795, 0.00034503, 0.00048486, -50.8%, -3.29 / -3.28, 54.1%, +6.8%, +0.83 / +0.82, 44.9% | 1, 0.00045417, 0.00098505, -53.9, -3.20, -3.19, 57.0, 10, 9, 0.000513, 0.000795, 0.00034503, 0.00048486, -50.8, -3.29, -3.28, 54.1, +6.8, +0.83, +0.82, 44.9 | 0.49 | yes |
| 35 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 2 | 2, 0.00049905, 0.00089102, not run, -44.0%, -4.43 / -4.35, 56.1%, 7 / 10, 0.000665 / 0.000856, 0.00034114, 0.00047808, -46.3%, -5.00 / -4.92, 55.7%, -4.2%, -0.55 / -0.55, 51.5% | 2, 0.00049905, 0.00089102, -44.0, -4.43, -4.35, 56.1, 7, 10, 0.000665, 0.000856, 0.00034114, 0.00047808, -46.3, -5.00, -4.92, 55.7, -4.2, -0.55, -0.55, 51.5 | 0.45 | yes |
| 35 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, mean | mean, 0.00060486, 0.00080954, not run, -25.3% over seeds [0, 1, 2], 0.000685 / 0.000774 | 0.00060486, 0.00080954, -25.3, 0.000685, 0.000774 | 0.36 | yes |
| 70 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 0 | 0, 0.00186075, 0.00056843, not run, +227.3%, +8.93 / +8.24, 24.3%, 7 / 7, 0.001732 / 0.000728, 0.00037478, 0.00062536, +10.0%, +0.79 / +0.79, 53.4%, -66.4%, -7.52 / -7.10, 78.7% | 0, 0.00186075, 0.00056843, +227.3, +8.93, +8.24, 24.3, 7, 7, 0.001732, 0.000728, 0.00037478, 0.00062536, +10.0, +0.79, +0.79, 53.4, -66.4, -7.52, -7.10, 78.7 | 0.47 | yes |
| 70 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 1 | 1, 0.00076645, 0.00076104, not run, +0.7%, -0.15 / -0.15, 56.7%, 10 / 10, 0.000703 / 0.000788, 0.00045403, 0.00072169, -5.2%, -0.76 / -0.75, 53.8%, -5.8%, -0.82 / -0.82, 44.9% | 1, 0.00076645, 0.00076104, +0.7, -0.15, -0.15, 56.7, 10, 10, 0.000703, 0.000788, 0.00045403, 0.00072169, -5.2, -0.76, -0.75, 53.8, -5.8, -0.82, -0.82, 44.9 | 0.48 | yes |
| 70 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 2 | 2, 0.00125576, 0.00086347, not run, +45.4%, +5.13 / +5.13, 31.8%, 4 / 9, 0.001189 / 0.000834, 0.00040015, 0.00057282, -33.7%, -3.26 / -3.24, 49.5%, -54.4%, -7.30 / -7.31, 80.0% | 2, 0.00125576, 0.00086347, +45.4, +5.13, +5.13, 31.8, 4, 9, 0.001189, 0.000834, 0.00040015, 0.00057282, -33.7, -3.26, -3.24, 49.5, -54.4, -7.30, -7.31, 80.0 | 0.50 | yes |
| 70 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, mean | mean, 0.00129432, 0.00073098, not run, +77.1% over seeds [0, 1, 2], 0.001208 / 0.000784 | 0.00129432, 0.00073098, +77.1, 0.001208, 0.000784 | 0.44 | yes |
| 140 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 0 | 0, 0.00101202, 0.00125441, not run, -19.3%, -1.56 / -1.28, 42.6%, 10 / 10, 0.001209 / 0.001345, 0.00059908, 0.00090060, -28.2%, -2.47 / -2.02, 56.4%, -11.0%, -2.12 / -2.09, 59.0% | 0, 0.00101202, 0.00125441, -19.3, -1.56, -1.28, 42.6, 10, 10, 0.001209, 0.001345, 0.00059908, 0.00090060, -28.2, -2.47, -2.02, 56.4, -11.0, -2.12, -2.09, 59.0 | 0.49 | yes |
| 140 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 1 | 1, 0.00122476, 0.00128362, not run, -4.6%, -0.89 / -0.89, 50.2%, 9 / 9, 0.001050 / 0.001068, 0.00082642, 0.00124323, -3.1%, -0.58 / -0.58, 55.4%, +1.5%, +0.27 / +0.27, 51.1% | 1, 0.00122476, 0.00128362, -4.6, -0.89, -0.89, 50.2, 9, 9, 0.001050, 0.001068, 0.00082642, 0.00124323, -3.1, -0.58, -0.58, 55.4, +1.5, +0.27, +0.27, 51.1 | 0.48 | yes |
| 140 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, seed 2 | 2, 0.00277802, 0.00223325, not run, +24.4%, +4.13 / +4.04, 41.0%, 6 / 4, 0.002270 / 0.001940, 0.00075658, 0.00123405, -44.7%, -6.79 / -6.62, 81.0%, -55.6%, -9.45 / -9.07, 83.6% | 2, 0.00277802, 0.00223325, +24.4, +4.13, +4.04, 41.0, 6, 4, 0.002270, 0.001940, 0.00075658, 0.00123405, -44.7, -6.79, -6.62, 81.0, -55.6, -9.45, -9.07, 83.6 | 0.50 | yes |
| 140 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs, mean | mean, 0.00167160, 0.00159043, not run, +5.1% over seeds [0, 1, 2], 0.001510 / 0.001451 | 0.00167160, 0.00159043, +5.1, 0.001510, 0.001451 | 0.49 | yes |

### 1f. Wrong-text check on the 30-epoch full checkpoints (section 4)

| table row | lead's printed values | my values at the lead's precision | largest abs diff, in units of the last printed digit | agree at printed precision |
|---|---|---|---|---|
| y35_all_zip_s0_e30 | retrained, README split, 30 epochs, 35, all, 0, 0.00092737, 0.00094473, +1.87%, +0.73 / +0.73, 50.2%, 0.075, 0.00065604 | 35, 0, 0.00092737, 0.00094473, +1.87, +0.73, +0.73, 50.2, 0.075, 0.00065604 | 0.39 | yes |
| y35_all_zip_s1_e30 | retrained, README split, 30 epochs, 35, all, 1, 0.00078245, 0.00079068, +1.05%, +0.42 / +0.42, 48.2%, 0.073, 0.00081547 | 35, 1, 0.00078245, 0.00079068, +1.05, +0.42, +0.42, 48.2, 0.073, 0.00081547 | 0.34 | yes |
| y35_all_zip_s2_e30 | retrained, README split, 30 epochs, 35, all, 2, 0.00068753, 0.00071143, +3.48%, +0.85 / +0.86, 55.7%, 0.141, 0.00076522 | 35, 2, 0.00068753, 0.00071143, +3.48, +0.85, +0.86, 55.7, 0.141, 0.00076522 | 0.41 | yes |
| y35_type_zip_s0_e30 | retrained, README split, 30 epochs, 35, type, 0, 0.00092737, 0.00091932, -0.87%, -0.45 / -0.45, 51.8%, 0.050, 0.00065604 | 35, 0, 0.00092737, 0.00091932, -0.87, -0.45, -0.45, 51.8, 0.050, 0.00065604 | 0.41 | yes |
| y35_type_zip_s1_e30 | retrained, README split, 30 epochs, 35, type, 1, 0.00078245, 0.00077492, -0.96%, -0.43 / -0.43, 43.9%, 0.057, 0.00081547 | 35, 1, 0.00078245, 0.00077492, -0.96, -0.43, -0.43, 43.9, 0.057, 0.00081547 | 0.48 | yes |
| y35_type_zip_s2_e30 | retrained, README split, 30 epochs, 35, type, 2, 0.00068753, 0.00067632, -1.63%, -0.39 / -0.39, 48.2%, 0.089, 0.00076522 | 35, 2, 0.00068753, 0.00067632, -1.63, -0.39, -0.39, 48.2, 0.089, 0.00076522 | 0.43 | yes |

### 1g. Other recomputed values

| quantity | lead | mine | abs diff |
|---|---|---|---|
| released 35 bars against Table 2, zip order | -3.2% | -3.20% | 0 at printed digits |
| released 70 bars against Table 2, zip order | -2.3% | -2.35% | 0 at printed digits |
| released 140 bars against Table 2, zip order | -19.3% | -19.31% | 0 at printed digits |
| released 35, 70, 140 bars against Table 2, sorted order | -23.8, -24.4, -21.8% | -23.82, -24.42, -21.81% | 0 at printed digits |
| largest abs(z by date minus z by example) over the 42 permutation runs | at most 0.05 | 0.046 (`x140_all_zip_shuf_s1`) | within the bound |
| 30-epoch runs: test MSE at epoch 20, all above 0.0015846 | yes | 0.002391, 0.004810, 0.004538 (full), 0.002110, 0.001746, 0.001742 (text removed) | all above |
| 30-epoch runs: first epoch with test MSE below 0.001 | 27, 23, 25 and 23, 27, 23 | 27, 23, 25 and 23, 27, 23 | 0 |
| widest span of test MSE over epochs 26 to 30 | 23%, 0.000815 to 0.001001 | 22.8%, 0.000815 to 0.001001 (text removed, seed 1) | 0 at printed digits |
| drift log lines (section 5) | 19 lines | 19 lines, byte-identical after stripping whitespace | none |

## 2. Checklist items

### Item 1. Aggregates

All 42 rows of section 1 recompute. Largest differences: 5.2e-18 (batch mean), 1.7e-18 (plain mean), 3.3e-19 (repeat-last-bar), 3.5e-18 against `upstream_mse`. Every n matches.

### Item 2. Own-split exports

- All 12 `r35_*` exports (10 and 30 epochs) hold exactly the ids of `m35_train_zip` in the same order, with identical targets. Their scaler equals the scaler of the same checkpoint's test export, and their `checkpoint_sha256` equals that test export's. `meta.json` names split `train`, no shuffle, and the matching run's `best_model.pth` (`t35_full_zip_s1_stage1_r2` for the 10-epoch full arm of seed 1).
- All 18 `s*` exports hold, in order, that seed's `train` or `vali` list from `shuffled_splits.json`. With the test export of the same checkpoint they are disjoint and cover every example of the horizon exactly once (1527, 1527 and 1526). Scaler and `checkpoint_sha256` equal the test export's, and the metas carry `shuffle: true` and the run's seed.
- Every row of the three tables matches (tables 1b to 1d).

### Item 3. The A7 rules

- Part (a), threshold 5 on the train ratio of means. The 10-epoch train ratios are 36.0, 43.7, 41.5 (full) and 24.0, 39.1, 36.1 (text removed). All are above 5, so by A7 neither arm has fitted its own training data in 10 epochs. F1 follows from the rule.
- Part (b), report 1. Test over train ratio of means is 0.850 to 1.230, higher on test in 8 of 9 models. Medians differ by -4.8 to +23.8 percent. F2 follows.
- Part (b), report 2. Threshold for "at least half as far above 1 as the released value": released 1.453, 1.439, 1.384, 1.196, 1.250, 1.817 (35 all, 35 GDP, 70 all, 70 GDP, 140 all, 140 GDP). Seeds that pass, by my own count: 2, 3, 3, 3, 2, 2 of 3, as the lead states. The "not explained" branch (below 1.10 in at least two seeds where the released value is above 1.20) is met nowhere. Only 140 bars all events has one seed below 1.10 (0.975). So "explained by composition" follows by the rule in all six rows. Three of the six rows pass with exactly 2 of 3 seeds, and at 140 bars all events seed 1 (1.229) clears its threshold (1.125) by a small margin. F3 and its conclusion (the README-train against README-test table cannot tell how the released checkpoints were trained) follow.

### Item 4. The six 30-epoch runs at 35 bars

- Identity: both arms of every seed, and `e35_full_zip`, hold the same 305 ids in the same order with identical targets.
- Pairs: full against text removed +41.4, -4.0, -10.2 percent. Paired z by example +3.57, -0.31, -1.18, by date +3.53, -0.31, -1.18 (my t over date means +3.42, -0.36, -1.21). Full better on 23.3, 38.7, 37.0 percent of examples. By A6: not determined by three seeds. All match the lead.
- Export against log: I applied upstream's selection (first epoch with the lowest validation MSE) to my own parse of each cluster log. Selected epochs 30, 26, 30 (full) and 28, 30, 30 (text removed), equal to the last `Saving Best Model` line of each log. The printed test MSE at that epoch equals `upstream_mse` with difference exactly 0.0 in all six. All six logs have 30 complete epochs and a `DONE` line.
- Launch lines: seed 0, 1, 2 as named, order zip, init stage1 with the `MOMENT_INIT` line present, `--epochs 30`, no `--shuffle`, code 4bada28 (full) and 5f74f68 (text removed). Their `CAMEF/` trees equal those of the 10-epoch runs (checked in my earlier report).
- Determinism: in all six runs epochs 1 to 10 print validation and test MSE exactly equal to the 10-epoch run of the same arm and seed.

### Item 5. Released checkpoint against the retrained arms

- 30 epochs, 35 bars: released against text removed -27.9, -42.0, -38.2 percent (z by date -2.31, -3.10, -4.47). Released against full -49.0, -39.6, -31.2 percent (z by date -5.89, -3.52, -4.46). All match. Seed 0 against text removed is the closest to 2 (-2.31 cluster-robust, -2.28 over date means).
- Shuffled blocks: the released-against-full column (F6) is -48.2, +6.8, -4.2 (35 bars), -66.4, -5.8, -54.4 (70), -11.0, +1.5, -55.6 (140), with z by date -5.57, +0.82, -0.55, -7.10, -0.82, -7.31, -2.09, +0.27, -9.07. All match and agree with what I reported for K15. Note that the 35 and 70 bar rows of a seed use the same test set.

### Item 6. Trajectory (F5)

Every bullet holds against my parse of the six logs.
- Epochs 1 to 10 equal the 10-epoch runs (item 4).
- Selected epochs and export equality as in item 4.
- Test MSE at epoch 20: 0.002391, 0.004810, 0.004538 (full) and 0.002110, 0.001746, 0.001742 (text removed), all above 5 times repeat-last-bar (0.0015846). The last epoch above that line is 20 or 22. First epoch below 0.001: 27, 23, 25 and 23, 27, 23.
- Spans over epochs 26 to 30: 11.4 to 22.8 percent, widest 0.000815 to 0.001001 (text removed, seed 1).
- Not in F5 but relevant to D29: the full arm of seed 1 rises from 0.0040 at epoch 13 to 0.030 at epoch 15 before falling again, and the full arm of seed 2 from 0.0059 at epoch 13 to 0.025 at epoch 16. The README-order training path is unstable well into the run.

### Item 7. Wrong-text check on the 30-epoch checkpoints (F9)

- For all six `y35_*_e30` runs: ids, targets and inputs equal the factual export `t35_full_zip_s{seed}_stage1_e30`. `text_ids` differs from `ids` for every example and is a permutation of the test ids. Under `type` every replacement has the example's own type (share 1.000). Under `all` 32 to 36 percent happen to share the type. Each meta's `checkpoint_sha256` equals the factual export's, with `text_perm` and `perm_seed` as named.
- Changes +1.87, +1.05, +3.48 percent (any type) and -0.87, -0.96, -1.63 percent (same type). z by date -0.45 to +0.86. Worse on 43.9 to 55.7 percent. All match.
- Reading by A8: no change beyond two standard errors, so by the rule fitted 30-epoch models do not depend on which announcement they read. At seed 0 the arm gap (0.00027) is about 16 times the largest wrong-text change (0.0000174).
- Last bullet: over all 42 permutation runs (18 released, 18 shuffled, 6 at 30 epochs) the largest absolute difference between z by date and z by example is 0.046. Supported.

### Item 8. Own-train export of the 30-epoch checkpoints (F8)

- Train ratios of means 3.18, 2.94, 2.71 (full) and 2.20, 2.51, 1.78 (text removed). Test 2.92, 2.47, 2.17 and 2.07, 2.57, 2.41. All below 5, so by A8 the failure to fit of F1 holds for 10 epochs only.
- Against the released checkpoint's 1.325 on the same train examples: 1.34 to 2.40 times. Supported.
- Each `r35_*_e30` meta names `runs/t35_{arm}_zip_s{seed}_stage1_e30/model/best_model.pth`, and its `checkpoint_sha256` equals that of the run's test export.

### Item 9. Weight drift (F10)

- The 19 lines of section 5 are identical to `logs/slurm-drift_final-2218938.out`. The numbers in F10 are right. Released 2.252e-4. Shuffled 10-epoch 2.350e-4 to 3.406e-4. README 10-epoch 3.824e-4 to 4.632e-4. README 30-epoch 3.989e-4 to 4.798e-4, each above its 10-epoch run of the same arm and seed (by 2.2 to 7.3 percent). Every checkpoint reports `moment_is_stage1=True`.
- What the statistic can carry: the released GPT-2 blocks are closer to the public weights than every one of the 18 retrained checkpoints. The nearest are two shuffled full runs (2.350e-4 and 2.467e-4). The other four shuffled runs (3.18e-4 to 3.41e-4) are closer to the README runs than to the released value. Shuffled and README 10-epoch runs take the same number of steps at the same learning rates, so the gap between them comes from the batch order, and 20 more epochs at learning rates from 33 down to 4 percent of the start add only a few percent.
- What it cannot carry: it is one scalar of one module (the GPT-2 blocks), with no direction. It depends on the learning rates, schedule, number of steps and batch order of the authors' run, none of which is recorded. A longer README-split run with a different learning rate or schedule (candidate B as D30 defines it) is not constrained by it. I cannot check the checkpoints, so I cannot confirm the log was computed as described.
- Reading: "on this one statistic the released weights sit closer to the two nearest shuffled runs than to any README run" is supported. "A longer README run moves away from them" is supported only for this recipe (the released learning rates and schedule) and only by 2.2 to 7.3 percent. The D30 sentence that "it places the released weights with the shuffled runs" is a fair summary only with those limits attached.

### Item 10. Order of events (F11)

- SPEC A8 is stamped 2026-11-24 12:05. JOBS.md lists all 25 wave 11 jobs (2218913 to 2218938, no 2218935 in the records or logs) as submitted at 12:06 local.
- The `start=` fields of the 24 GPU job logs run from 2026-11-24T17:06:34Z to 17:12:52Z, that is 12:06:34 to 12:12:52 at UTC-5. The CPU drift log has no start field. JOBS.md gives it a 17-second queue wait.
- Independent of the lead's own stamps: `SPEC.md` was last modified at 2026-11-24 12:05:26 -0500 (17:05:26Z), 68 seconds before the earliest wave 11 start. The file has not changed since, so the A8 text in it existed before any wave 11 run started. The six 30-epoch exports A8 says the lead had seen carry times from 15:24:28Z to 16:58:37Z, all before 17:05Z, which matches A8's disclosure. F11 is supported.
- The A4 condition reads "70 and 140 bars get the extension only if the 35-bar extension changes the reading of the pair and capacity allows". By the A6 label the reading did not change (not determined at 10 and at 30 epochs). By the reading recorded in D21 and D22 ("neither arm reaches the paper's scale", "a comparison at 10 epochs measures which arm fits faster") it did change, since both arms now reach the paper's scale. So the condition is met on a reasonable reading of its words, not on the A6 label, and the lead says so.
- Two things make this judgment low-risk. First, the extension cannot alter the 35-bar rows or the primary rows. Second, A8 fixes the readings (fitted or not, A6 direction, the 70-bar gap) before any run, adds no seed and promises to report every run.
- The one weakness: A4's own trigger for the first extension was written on validation scores only, and this second judgment was made with test scores in view. The lead discloses that plainly. I find the judgment sound and the disclosure adequate.

### Item 11. The lead's readings

F1. Supported. All six train ratios exceed 5. One limit worth keeping beside it: the test-split medians at 10 epochs (49 to 127) are higher than the train-split medians (35 to 60), so "the error on the events it was trained on is as large as on the events it never saw" (D28) holds on means, not on medians.

F2. Supported (item 3).

F3. Supported by the A7 rule in all six rows, three of them by exactly 2 of 3 seeds. The conclusion that the table cannot tell how the released checkpoints were trained follows.

F4. Supported. All numbers match. Both arms are 2.07 to 2.93 times repeat-last-bar. The text-removed arm is 0.887 to 1.102 times the paper's value and the full arm 1.407 to 1.898 times.

F5. Supported (item 6).

F6. Supported (item 5).

F7. The numbers are supported. The inference supports only a weaker statement.
- The conditional is sound: given the same examples, the same scaler and the same checkpoint, upstream's evaluation is deterministic here. The `tf433` environment returned identical values, so a deterministic evaluation would reproduce the printed digits.
- But SPEC section 7 item B records that the release holds fewer events than the paper's Table 1 (178 FOMC, 270 employment, 267 GDP, 263 CPI, 256 PPI against 255, 363, 333, 357, 348). If the paper's runs used that larger event set, no evaluation on the release can return Table 2 to its printed digits under either candidate. The README split of the paper's data would hold different examples and a different scaler.
- The authors' listing order may also be neither zip nor sorted.
- So F7 rules out one narrow scenario (the release as shipped, in one of two orders, scored by the released checkpoint, is Table 2). It does not discriminate between candidates A and B.

F8. Supported (item 8). One addition: on medians the 30-epoch models are clearly better on their train examples than on test. The median per-example ratio on test over train is 1.16 to 2.04 for all events and 1.60 to 4.90 for GDP. So the D30 line "the full arm is no better on train than on test" holds on the ratio of means only.

F9. Supported (item 7).

F10. The numbers are supported. The reading is supported only with the limits in item 9.

F11. Supported, and the judgment and its disclosure are sound (item 10).

"Where the localization stands" in D30
- The findings listed there hold at 35 bars: the published recipe at 10 epochs produces neither the published numbers nor the released checkpoints, the code reaches the paper's error size with the shuffle in 10 epochs, and without it in 30 epochs. "Without it in 30 epochs" is shown at 35 bars only. The 70 and 140 bar runs are still training.
- "The evidence leans to A" is overstated. Of the four supports named:
  - The code history is real support. The first commit's scripts shuffle with no seed and train for 10 epochs.
  - The weight drift is weak support (item 9). It does not constrain B, since B's learning rate and schedule are unknown.
  - The error level of the released checkpoint does not discriminate. B is defined as "more epochs than stated, or another change that speeds up the fit". 4 of 6 runs were still improving on validation at epoch 30, so a longer README-split run is not shown to stop above the released error.
  - F7 does not discriminate (above).
- An observation that cuts mildly the other way, not planned and not a test: on the README split the released checkpoint's GDP median ratio of test over train is 1.44. The 30-epoch README models, whose train set is the README train split, show 1.60 to 4.90 on the same statistic, and our shuffled models 1.53 to 2.10. The released value sits below both, so this does not separate A from B either.
- What the evidence supports: "A has the most direct support (the first commit's default). B is not excluded. The weight drift leans weakly toward A, and the other evidence does not separate them." The final clause of D30, that the choice does not matter for the question about the text, is supported: in both fitted settings at 35 bars the A6 reading is "not determined".

Other statements in D29 and D30 that claim more than the evidence
- D29: "The failure of the README command is one of speed, not of ability." Shown at 35 bars only. It should carry that scope until the 70 and 140 bar runs are in.
- D29 says A8 declares what could separate the two candidates (the own-train export and the weight drift of the 30-epoch checkpoints). By A8's own reading, the own-train export can only remove one argument against B (it did). Neither check could positively favor A, and D30 should not read the drift as more than that.
- D30, heading: "the released weights sit with the shuffled runs". Fair for the two nearest shuffled full runs only (item 9).
- D30: "The two shuffled full runs nearest to the released value (seeds 1 and 2) are also the two whose test error is level with the released checkpoint". This is true, but it is a coincidence over three runs, compared on test sets that the released checkpoint may partly have trained on. It carries no weight.
- D30: "the full arm is no better on train than on test" holds on the ratio of means, not on medians (F8 above).
- D29: "In all three seeds the full model has the lower error on a minority of the examples (23 to 39 percent)" is right. In seeds 1 and 2 the full arm wins on the mean while losing on most examples, so its lead there comes from a minority of examples.

### Item 12. Anything else

1. The 10-epoch README full checkpoint of seed 1 used in the `r35` export and the section 3 tables is `t35_full_zip_s1_stage1_r2`, as named. The cancelled first attempt has no export.
2. JOBS.md still lists the six `r35_*_e30` jobs and the twelve 70 and 140 bar runs as "submitted", while the `r35_*_e30` exports exist (meta times 17:25Z). This is a bookkeeping lag, not a defect in any number.
3. In item 3, the A7 rule leaves "partly explained" undefined for counts between its two branches. No row falls there, so it does not matter here.

## 3. What I could not check, and why

- The checkpoints, the drift computation and the content of `moment_stage1.pt` are not on this machine. Section 5 and F10 are checked only against the log.
- The paper itself (no network). The paper values and Table 1 counts are taken from SPEC and the lead's files.
- Who wrote the timestamps in SPEC and JOBS, and when. I can only check them against the log start fields and the file modification time of `SPEC.md`, which agree.
- The twelve 70 and 140 bar 30-epoch runs, by instruction.
