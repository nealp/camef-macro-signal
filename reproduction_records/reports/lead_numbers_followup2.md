# Lead's reported numbers, second follow-up: the 30-epoch runs at 70 and 140 bars and their wrong-text check (2026-11-24 23:00)

For the same independent verifier as `lead_numbers_followup.md`. Units and aggregation as in that file.

## 1. New runs with a saved export

| run name | n | MSE batch mean | MSE example mean | repeat-last-bar MSE batch mean | best epoch | lowest validation MSE | training-log test MSE at that epoch |
|---|---|---|---|---|---|---|---|
| t140_full_zip_s0_stage1_e30 | 305 | 0.0013012609939260066 | 0.001320412983834976 | 0.0005942549402151904 | 30 | 0.0012067791152250388 | 0.0013012609939260064 |
| t140_full_zip_s1_stage1_e30 | 305 | 0.0012548093520286683 | 0.001273899382909864 | 0.0005942549402151904 | 30 | 0.0011512778865352443 | 0.0012548093520286683 |
| t140_full_zip_s2_stage1_e30 | 305 | 0.0011264330833335692 | 0.0011439995816300242 | 0.0005942549402151904 | 30 | 0.0010854104971261597 | 0.0011264330833335692 |
| t140_notext_zip_s0_stage1_e30 | 305 | 0.0013118726101574898 | 0.001331960537144838 | 0.0005942549402151904 | 30 | 0.0011218865825442846 | 0.0013118726101574898 |
| t140_notext_zip_s1_stage1_e30 | 305 | 0.0012871760401484491 | 0.0013069543536090105 | 0.0005942549402151904 | 30 | 0.0011723477316064519 | 0.0012871760401484494 |
| t140_notext_zip_s2_stage1_e30 | 305 | 0.0012778341337722687 | 0.001297818038490828 | 0.0005942549402151904 | 30 | 0.001282621220008208 | 0.0012778341337722683 |
| t70_full_zip_s0_stage1_e30 | 305 | 0.0009174050246218417 | 0.0009299841526298067 | 0.00035483721502607484 | 30 | 0.000831770230308855 | 0.0009174050246218418 |
| t70_full_zip_s1_stage1_e30 | 305 | 0.0007819628195093716 | 0.0007927509201263348 | 0.00035483721502607484 | 30 | 0.0007278188436059271 | 0.0007819628195093714 |
| t70_full_zip_s2_stage1_e30 | 305 | 0.0009778192515063717 | 0.0009921945824261323 | 0.00035483721502607484 | 25 | 0.0008376806496080612 | 0.000977819251506372 |
| t70_notext_zip_s0_stage1_e30 | 305 | 0.0006841458661251299 | 0.0006946214671355911 | 0.00035483721502607484 | 30 | 0.0006400686352757903 | 0.0006841458661251298 |
| t70_notext_zip_s1_stage1_e30 | 305 | 0.001182344556812429 | 0.0012010305057223068 | 0.00035483721502607484 | 30 | 0.0011030761830020598 | 0.001182344556812429 |
| t70_notext_zip_s2_stage1_e30 | 305 | 0.0008063254351289589 | 0.0008183789674288993 | 0.00035483721502607484 | 30 | 0.0008421417989921618 | 0.0008063254351289589 |
| y140_all_zip_s0_e30 | 305 | 0.0013096710829024164 | 0.0013270647845376928 | 0.0005942549402151904 |  |  |  |
| y140_all_zip_s1_e30 | 305 | 0.0012330263535704873 | 0.0012520196591696165 | 0.0005942549402151904 |  |  |  |
| y140_all_zip_s2_e30 | 305 | 0.0011161913331514256 | 0.0011332673878119784 | 0.0005942549402151904 |  |  |  |
| y140_type_zip_s0_e30 | 305 | 0.0012972247327322761 | 0.0013169304536604534 | 0.0005942549402151904 |  |  |  |
| y140_type_zip_s1_e30 | 305 | 0.0012506799714905592 | 0.0012702489170309558 | 0.0005942549402151904 |  |  |  |
| y140_type_zip_s2_e30 | 305 | 0.0011381311214067856 | 0.001155649648556268 | 0.0005942549402151904 |  |  |  |
| y70_all_zip_s0_e30 | 305 | 0.0009292535451905884 | 0.0009408549325481385 | 0.00035483721502607484 |  |  |  |
| y70_all_zip_s1_e30 | 305 | 0.0007696030733111394 | 0.0007774574839423638 | 0.00035483721502607484 |  |  |  |
| y70_all_zip_s2_e30 | 305 | 0.0009960881230367674 | 0.0010106394165713126 | 0.00035483721502607484 |  |  |  |
| y70_type_zip_s0_e30 | 305 | 0.0009217066277498241 | 0.0009340321028972827 | 0.00035483721502607484 |  |  |  |
| y70_type_zip_s1_e30 | 305 | 0.0007869474923599743 | 0.0007977410580407537 | 0.00035483721502607484 |  |  |  |
| y70_type_zip_s2_e30 | 305 | 0.0009930509181856183 | 0.0010064490136031219 | 0.00035483721502607484 |  |  |  |

## 2. README protocol at 70 and 140 bars at 10 and 30 epochs (lead's `pair_table.py`)

### 70 bars, zip order, MOMENT init stage1, 10 epochs
paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.02213389 | 0.01390622 | not run | +59.2% | +10.29 / +10.03 | 39.7% | 10 / 10 | 0.021253 / 0.011829 | 0.00035484 | 0.00063260 | -95.5% | -14.79 / -14.14 | 97.4% | -97.1% | -16.99 / -16.13 | 97.7% |
| 1 | 0.02236996 | 0.01436064 | not run | +55.8% | +7.67 / +7.56 | 37.4% | 9 / 10 | 0.019604 / 0.012187 | 0.00035484 | 0.00063260 | -95.6% | -11.36 / -10.74 | 95.7% | -97.2% | -15.84 / -15.11 | 98.0% |
| 2 | 0.00521057 | 0.01270970 | not run | -59.0% | -8.56 / -8.01 | 67.5% | 10 / 9 | 0.004672 / 0.010262 | 0.00035484 | 0.00063260 | -95.0% | -9.43 / -8.78 | 94.1% | -87.9% | -8.96 / -8.46 | 93.4% |
| mean | 0.01657148 | 0.01365886 | not run | +21.3% over seeds [0, 1, 2] | | | | 0.015176 / 0.011426 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 70 bars, zip order, MOMENT init stage1, 30 epochs
paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00091741 | 0.00068415 | not run | +34.1% | +5.47 / +5.30 | 28.5% | 30 / 30 | 0.000832 / 0.000640 | 0.00035484 | 0.00063260 | -7.5% | -0.87 / -0.87 | 65.2% | -31.0% | -3.50 / -3.43 | 73.8% |
| 1 | 0.00078196 | 0.00118234 | not run | -33.9% | -3.27 / -3.26 | 53.4% | 30 / 30 | 0.000728 / 0.001103 | 0.00035484 | 0.00063260 | -46.5% | -3.81 / -3.80 | 70.2% | -19.1% | -2.20 / -2.20 | 73.1% |
| 2 | 0.00097782 | 0.00080633 | not run | +21.3% | +2.23 / +2.19 | 37.0% | 25 / 30 | 0.000838 / 0.000842 | 0.00035484 | 0.00063260 | -21.5% | -1.93 / -1.92 | 69.2% | -35.3% | -3.84 / -3.74 | 71.8% |
| mean | 0.00089240 | 0.00089094 | not run | +0.2% over seeds [0, 1, 2] | | | | 0.000799 / 0.000862 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 140 bars, zip order, MOMENT init stage1, 10 epochs
paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00708478 | 0.00649351 | not run | +9.1% | +1.74 / +1.73 | 52.1% | 10 / 10 | 0.005731 / 0.005628 | 0.00059425 | 0.00086787 | -86.6% | -7.30 / -6.98 | 90.8% | -87.8% | -7.90 / -7.47 | 87.9% |
| 1 | 0.01101505 | 0.00635486 | not run | +73.3% | +5.14 / +5.07 | 24.9% | 10 / 9 | 0.008894 / 0.005744 | 0.00059425 | 0.00086787 | -86.3% | -5.97 / -5.83 | 92.5% | -92.1% | -5.84 / -5.74 | 94.4% |
| 2 | 0.00698057 | 0.01540142 | not run | -54.7% | -6.68 / -6.33 | 74.1% | 9 / 9 | 0.006693 / 0.012347 | 0.00059425 | 0.00086787 | -94.4% | -9.56 / -9.05 | 93.8% | -87.6% | -10.78 / -10.57 | 93.4% |
| mean | 0.00836013 | 0.00941659 | not run | -11.2% over seeds [0, 1, 2] | | | | 0.007106 / 0.007906 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 140 bars, zip order, MOMENT init stage1, 30 epochs
paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00130126 | 0.00131187 | not run | -0.8% | -0.12 / -0.12 | 50.2% | 30 / 30 | 0.001207 / 0.001122 | 0.00059425 | 0.00086787 | -33.8% | -3.83 / -3.82 | 73.4% | -33.3% | -4.44 / -4.35 | 75.1% |
| 1 | 0.00125481 | 0.00128718 | not run | -2.5% | -0.60 / -0.60 | 42.0% | 30 / 30 | 0.001151 / 0.001172 | 0.00059425 | 0.00086787 | -32.6% | -3.99 / -3.97 | 68.9% | -30.8% | -3.31 / -3.29 | 70.8% |
| 2 | 0.00112643 | 0.00127783 | not run | -11.8% | -2.11 / -2.10 | 53.4% | 30 / 30 | 0.001085 / 0.001283 | 0.00059425 | 0.00086787 | -32.1% | -2.72 / -2.71 | 66.9% | -23.0% | -2.67 / -2.65 | 71.8% |
| mean | 0.00122750 | 0.00129229 | not run | -5.0% over seeds [0, 1, 2] | | | | 0.001148 / 0.001192 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00


## 3. Wrong-text check on the 30-epoch full checkpoints at 70 and 140 bars (lead's `perm_table.py`)

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z by example / by date | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| retrained, README split, 30 epochs | 70 | all | 0 | 0.00091741 | 0.00092925 | +1.29% | +0.46 / +0.46 | 49.2% | 0.060 | 0.00068415 |
| retrained, README split, 30 epochs | 70 | all | 1 | 0.00078196 | 0.00076960 | -1.58% | -0.81 / -0.81 | 53.4% | 0.097 | 0.00118234 |
| retrained, README split, 30 epochs | 70 | all | 2 | 0.00097782 | 0.00099609 | +1.87% | +0.58 / +0.57 | 51.8% | 0.085 | 0.00080633 |
| retrained, README split, 30 epochs | 70 | type | 0 | 0.00091741 | 0.00092171 | +0.47% | +0.23 / +0.23 | 54.4% | 0.040 | 0.00068415 |
| retrained, README split, 30 epochs | 70 | type | 1 | 0.00078196 | 0.00078695 | +0.64% | +0.39 / +0.39 | 53.4% | 0.039 | 0.00118234 |
| retrained, README split, 30 epochs | 70 | type | 2 | 0.00097782 | 0.00099305 | +1.56% | +0.55 / +0.55 | 48.5% | 0.056 | 0.00080633 |
| retrained, README split, 30 epochs | 140 | all | 0 | 0.00130126 | 0.00130967 | +0.65% | +0.36 / +0.36 | 50.2% | 0.029 | 0.00131187 |
| retrained, README split, 30 epochs | 140 | all | 1 | 0.00125481 | 0.00123303 | -1.74% | -0.65 / -0.65 | 49.2% | 0.046 | 0.00128718 |
| retrained, README split, 30 epochs | 140 | all | 2 | 0.00112643 | 0.00111619 | -0.91% | -0.40 / -0.40 | 52.1% | 0.032 | 0.00127783 |
| retrained, README split, 30 epochs | 140 | type | 0 | 0.00130126 | 0.00129722 | -0.31% | -0.20 / -0.20 | 50.2% | 0.027 | 0.00131187 |
| retrained, README split, 30 epochs | 140 | type | 1 | 0.00125481 | 0.00125068 | -0.33% | -0.26 / -0.26 | 44.6% | 0.019 | 0.00128718 |
| retrained, README split, 30 epochs | 140 | type | 2 | 0.00112643 | 0.00113813 | +1.04% | +0.53 / +0.52 | 48.2% | 0.026 | 0.00127783 |

## 4. Test and validation MSE by epoch, from the training logs

| run | selected epoch | epoch 1 | epoch 5 | epoch 10 | epoch 15 | epoch 20 | epoch 22 | epoch 24 | epoch 25 | epoch 26 | epoch 27 | epoch 28 | epoch 29 | epoch 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t140_full_zip_s0_stage1_e30` test | 30 | 0.721273 | 0.100994 | 0.007085 | 0.005538 | 0.002002 | 0.001463 | 0.001511 | 0.001569 | 0.001610 | 0.001461 | 0.001435 | 0.001315 | 0.001301 |
| `t140_full_zip_s0_stage1_e30` validation | 30 | 0.580903 | 0.111039 | 0.005731 | 0.005671 | 0.001755 | 0.001292 | 0.001369 | 0.001454 | 0.001495 | 0.001361 | 0.001335 | 0.001217 | 0.001207 |
| `t140_full_zip_s1_stage1_e30` test | 30 | 0.813036 | 0.171457 | 0.011015 | 0.004938 | 0.002224 | 0.001770 | 0.001496 | 0.001360 | 0.001340 | 0.001307 | 0.001281 | 0.001278 | 0.001255 |
| `t140_full_zip_s1_stage1_e30` validation | 30 | 0.652901 | 0.149234 | 0.008894 | 0.003853 | 0.001861 | 0.001515 | 0.001313 | 0.001247 | 0.001210 | 0.001207 | 0.001172 | 0.001180 | 0.001151 |
| `t140_full_zip_s2_stage1_e30` test | 30 | 0.811961 | 0.043535 | 0.019950 | 0.003218 | 0.001771 | 0.001364 | 0.001199 | 0.001180 | 0.001156 | 0.001162 | 0.001141 | 0.001138 | 0.001126 |
| `t140_full_zip_s2_stage1_e30` validation | 30 | 0.651924 | 0.038160 | 0.018537 | 0.002666 | 0.001513 | 0.001217 | 0.001117 | 0.001137 | 0.001101 | 0.001126 | 0.001097 | 0.001102 | 0.001085 |
| `t140_notext_zip_s0_stage1_e30` test | 30 | 0.677472 | 0.053163 | 0.006494 | 0.003470 | 0.001863 | 0.001610 | 0.001477 | 0.001422 | 0.001429 | 0.001390 | 0.001366 | 0.001334 | 0.001312 |
| `t140_notext_zip_s0_stage1_e30` validation | 30 | 0.548150 | 0.044238 | 0.005628 | 0.002915 | 0.001638 | 0.001404 | 0.001237 | 0.001196 | 0.001177 | 0.001152 | 0.001146 | 0.001134 | 0.001122 |
| `t140_notext_zip_s1_stage1_e30` test | 30 | 0.716241 | 0.035791 | 0.010213 | 0.004663 | 0.002415 | 0.001883 | 0.001577 | 0.001700 | 0.001389 | 0.001478 | 0.001319 | 0.001348 | 0.001287 |
| `t140_notext_zip_s1_stage1_e30` validation | 30 | 0.563401 | 0.034393 | 0.009453 | 0.004266 | 0.002150 | 0.001753 | 0.001465 | 0.001585 | 0.001279 | 0.001362 | 0.001208 | 0.001233 | 0.001172 |
| `t140_notext_zip_s2_stage1_e30` test | 30 | 0.809210 | 0.042955 | 0.016877 | 0.004478 | 0.001789 | 0.001590 | 0.001457 | 0.001404 | 0.001363 | 0.001338 | 0.001306 | 0.001296 | 0.001278 |
| `t140_notext_zip_s2_stage1_e30` validation | 30 | 0.650103 | 0.033768 | 0.014643 | 0.004091 | 0.001790 | 0.001616 | 0.001477 | 0.001412 | 0.001381 | 0.001346 | 0.001319 | 0.001301 | 0.001283 |
| `t70_full_zip_s0_stage1_e30` test | 30 | 0.813512 | 0.097054 | 0.022134 | 0.019472 | 0.003005 | 0.001861 | 0.000985 | 0.001038 | 0.001087 | 0.001038 | 0.001060 | 0.000921 | 0.000917 |
| `t70_full_zip_s0_stage1_e30` validation | 30 | 0.651774 | 0.080184 | 0.021253 | 0.021389 | 0.002992 | 0.001764 | 0.000913 | 0.000910 | 0.000948 | 0.000924 | 0.000943 | 0.000837 | 0.000832 |
| `t70_full_zip_s1_stage1_e30` test | 30 | 0.688817 | 0.099517 | 0.024280 | 0.005746 | 0.002231 | 0.001556 | 0.001142 | 0.000892 | 0.001014 | 0.000818 | 0.000850 | 0.000784 | 0.000782 |
| `t70_full_zip_s1_stage1_e30` validation | 30 | 0.550654 | 0.092177 | 0.024343 | 0.005655 | 0.001836 | 0.001244 | 0.001006 | 0.000833 | 0.000907 | 0.000772 | 0.000781 | 0.000735 | 0.000728 |
| `t70_full_zip_s2_stage1_e30` test | 25 | 0.692840 | 0.035341 | 0.005211 | 0.003385 | 0.002133 | 0.001044 | 0.001325 | 0.000978 | 0.000987 | 0.001020 | 0.001013 | 0.001132 | 0.001178 |
| `t70_full_zip_s2_stage1_e30` validation | 25 | 0.561207 | 0.032718 | 0.004672 | 0.003225 | 0.002056 | 0.000931 | 0.001134 | 0.000838 | 0.000850 | 0.000898 | 0.000897 | 0.001033 | 0.001084 |
| `t70_notext_zip_s0_stage1_e30` test | 30 | 0.640960 | 0.034755 | 0.013906 | 0.004502 | 0.001405 | 0.001136 | 0.000872 | 0.000782 | 0.000787 | 0.000750 | 0.000737 | 0.000702 | 0.000684 |
| `t70_notext_zip_s0_stage1_e30` validation | 30 | 0.494277 | 0.027688 | 0.011829 | 0.003878 | 0.001169 | 0.000957 | 0.000804 | 0.000737 | 0.000756 | 0.000709 | 0.000699 | 0.000654 | 0.000640 |
| `t70_notext_zip_s1_stage1_e30` test | 30 | 0.672203 | 0.048736 | 0.014361 | 0.004275 | 0.002603 | 0.001971 | 0.001468 | 0.001306 | 0.001289 | 0.001244 | 0.001236 | 0.001195 | 0.001182 |
| `t70_notext_zip_s1_stage1_e30` validation | 30 | 0.520554 | 0.046655 | 0.012187 | 0.003659 | 0.002374 | 0.001788 | 0.001350 | 0.001221 | 0.001200 | 0.001170 | 0.001157 | 0.001121 | 0.001103 |
| `t70_notext_zip_s2_stage1_e30` test | 30 | 0.713584 | 0.072535 | 0.014624 | 0.006076 | 0.002407 | 0.001682 | 0.001182 | 0.000935 | 0.000989 | 0.000905 | 0.000907 | 0.000831 | 0.000806 |
| `t70_notext_zip_s2_stage1_e30` validation | 30 | 0.575591 | 0.066121 | 0.012551 | 0.005260 | 0.002128 | 0.001466 | 0.001077 | 0.000925 | 0.000953 | 0.000924 | 0.000915 | 0.000874 | 0.000842 |

## 5. Lead's claims to check

"Paper" means arXiv 2502.04592v2: Table 2 for the full model (0.00064780 at 70 bars, 0.0010756 at 140 bars) and Table 3 for the text-removed model (0.00340 and 0.00120). These paper values are copied, not reproduced. "Repeat-last-bar" is the forecast that holds each channel at its last input value: 0.00035484 at 70 bars and 0.00059425 at 140 bars on the README test split.

State of the runs when this file was written
- Finished with a saved export: the twelve 30-epoch runs at 70 and 140 bars (`t70_*_e30`, `t140_*_e30`, Unity jobs 2218913 to 2218924) and the twelve wrong-text evaluations on their full checkpoints (`y70_*_e30`, `y140_*_e30`, jobs 2237610 to 2237631). All 24 jobs COMPLETED 0:0.
- Nothing is running. No further run is planned.

G1. The twelve runs are what they are said to be (cluster logs, `meta.json`)
- Each launch line names the horizon, the seed, zip order, stage-1 MOMENT, 30 epochs and no shuffle, with code commit 4bada28 (full) or 5f74f68 (text removed), the commits of the 35-bar extension.
- ids and targets equal those of `e70_full_zip` or `e140_full_zip` (305 examples).
- Each export equals the test MSE its training log prints at the selected epoch (largest difference 0).
- Epochs 1 to 10 of each run print the same validation and test MSE as the 10-epoch run of the same horizon, arm and seed.

G2. Fitted or not, by the threshold of SPEC A8 addition 9 (section 2, blocks "30 epochs")
- Test MSE over repeat-last-bar at 70 bars: 2.59, 2.20, 2.76 (full) and 1.93, 3.33, 2.27 (text removed), seeds 0, 1, 2. At 140 bars: 2.19, 2.11, 1.90 and 2.21, 2.17, 2.15.
- Every value is below 5, so both arms count as fitted at both horizons. With the 35-bar runs (2.1 to 2.9), the README command run for 30 epochs fits at all three horizons.

G3. Direction, by the A6 rule (section 2)
- 70 bars: full against text removed +34.1, -33.9, +21.3 percent, paired z by date +5.30, -3.26, +2.19. The full model has the lower squared error on 28.5, 53.4 and 37.0 percent of the examples. Means over seeds 0.00089240 and 0.00089094. Reading: not determined by three seeds.
- 140 bars: -0.8, -2.5, -11.8 percent, paired z by date -0.12, -0.60, -2.10. The full model has the lower squared error on 50.2, 42.0 and 53.4 percent of the examples. Means over seeds 0.00122750 and 0.00129229 (full 5.0 percent below). Reading: not determined by three seeds, because the rule asks for z beyond 2 in at least two seeds and it is beyond 2 in one.
- The lead's summary over both fitted settings (shuffled split at 10 epochs and README split at 30 epochs, three horizons, three seeds): the full model has the lower error in 10 of 18 pairs. By the A6 rule no cell reads "agrees with the paper's direction", five read "not determined" and one (shuffled split, 70 bars) reads "contradicts" on upstream's aggregate.

G4. The 70-bar gap (section 2)
- Text removed over full is 0.75, 1.51 and 0.82 for seeds 0, 1, 2, against 5.25 in the paper. By the rule of A8 (ratio at least 2) the gap is present in 0 of 3 seeds.
- The text-removed arm at 70 bars reaches 0.00068415, 0.00118234 and 0.00080633, which is 0.20 to 0.35 times the paper's 0.00340.
- Against the paper's cells otherwise: the full arm at 70 bars is at 1.21 to 1.51 times the paper's full cell. At 140 bars the full arm is at 1.05 to 1.21 times and the text-removed arm at 1.06 to 1.09 times.

G5. Released checkpoints against the retrained arms on the same examples (section 2, last columns)
- 70 bars: the released checkpoint (0.00063260) is 31.0, 19.1 and 35.3 percent below the full arm (z by date -3.43, -2.20, -3.74) and 7.5, 46.5 and 21.5 percent below the text-removed arm (z by date -0.87, -3.80, -1.92).
- 140 bars: the released checkpoint (0.00086787) is 33.3, 30.8 and 23.0 percent below the full arm (z -4.35, -3.29, -2.65) and 33.8, 32.6 and 32.1 percent below the text-removed arm (z -3.82, -3.97, -2.71).
- The lead's reading: as at 35 bars, the released checkpoint's margin over a retrained model does not depend on whether the retrained model reads the text.

G6. Trajectory (section 4 and the cluster logs)
- The selected epoch is the last one in 11 of 12 runs. The exception is `t70_full_zip_s2_stage1_e30` (epoch 25).
- At epoch 20 the test MSE is above 5 times repeat-last-bar in five of the six 70-bar runs (the exception is the text-removed run of seed 0 at 0.001405) and below it in all six 140-bar runs.
- Over epochs 26 to 30 the test MSE of one run spans up to 30 percent (0.000782 to 0.001014 for the full run of seed 1 at 70 bars).
- The full run of seed 0 at 140 bars rises from 0.0071 at epoch 10 to 0.036 at epoch 12. The full run of seed 0 at 70 bars rises from 0.0049 at epoch 13 to 0.019 at epoch 15.
- A text-removed run at 70 bars passes the paper's 0.0034 on its way down between epochs 16 and 19: seed 0 has 0.0043 at epoch 16 and 0.0023 at 17, seed 1 has 0.0045 at 16 and 0.0028 at 17, seed 2 has 0.0038 at 18 and 0.0024 at 19. The lead states this as an observation about these runs and not as an explanation of the paper's cell. Say whether even that goes too far.

G7. Wrong-text check on the six full checkpoints (section 3)
- ids and targets equal those of the factual export of the same checkpoint. Every example gets another example's text, and under the `type` scheme a text of its own event type.
- Change in batch-mean MSE at 70 bars: +1.29, -1.58, +1.87 percent (any type) and +0.47, +0.64, +1.56 percent (same type), seeds 0, 1, 2. At 140 bars: +0.65, -1.74, -0.91 and -0.31, -0.33, +1.04.
- Paired z by date between -0.81 and +0.58. 44.6 to 54.4 percent of the examples get worse.
- Reading by A8, addition 10: neither permutation moves the error by more than two standard errors in any of the six models, so the fitted model does not depend on which announcement it reads.
- For seed 2 at 140 bars, where the full model is 11.8 percent below the text-removed model: with the wrong text its MSE is 0.00111619 (any type) and 0.00113813 (same type), still 12.6 and 10.9 percent below the text-removed model's 0.00127783.
- With the 18 evaluations on the shuffled full checkpoints and the 6 at 35 bars, the wrong-text check is a null (no change beyond two standard errors) in 36 of 36 evaluations on fitted retrained models.

G8. Order of events for the wrong-text jobs (`JOBS.md`, cluster logs, `meta.json`)
- The twelve jobs were submitted at 19:35 local on 2026-11-24 (00:35 UTC on 2026-11-25) with a Slurm `afterok` dependency on the training job of their checkpoint, while training was still running.
- Each export's `checkpoint_sha256` equals the one in the factual export of the same training run, and each wrong-text log's `start=` is 6 to 32 seconds after the END line of its training log.
- The lead read no validation or test value of the twelve training runs before all of them had ended (`DATA_EXPOSURE.md`). You cannot check what the lead read, but say whether the records are consistent with it.
