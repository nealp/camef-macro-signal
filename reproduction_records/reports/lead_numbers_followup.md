# Lead's reported numbers, follow-up: own-split exports and the 30-epoch runs (2026-11-24 12:32)

For the same independent verifier as `lead_numbers_retrained.md`. Units and aggregation as in that file. "ratio of means" is the mean model squared error over the mean repeat-last-bar squared error on the same examples (plain means over examples). "median per-example ratio" is the median of the per-example ratio of the two.

## 1. New runs with a saved export

| run name | n | MSE batch mean | MSE example mean | repeat-last-bar MSE batch mean | best epoch | lowest validation MSE | training-log test MSE at that epoch |
|---|---|---|---|---|---|---|---|
| r35_full_train_zip_s0 | 916 | 0.011527319893478 | 0.01157691154135457 | 0.00032041929557572504 |  |  |  |
| r35_full_train_zip_s0_e30 | 916 | 0.0010191464685683257 | 0.001022767510282044 | 0.00032041929557572504 |  |  |  |
| r35_full_train_zip_s1 | 916 | 0.013987361746688387 | 0.014046122076824707 | 0.00032041929557572504 |  |  |  |
| r35_full_train_zip_s1_e30 | 916 | 0.0009421228574781723 | 0.0009456329821575534 | 0.00032041929557572504 |  |  |  |
| r35_full_train_zip_s2 | 916 | 0.013273837822952753 | 0.013330092205677017 | 0.00032041929557572504 |  |  |  |
| r35_full_train_zip_s2_e30 | 916 | 0.0008679941746454474 | 0.0008700758067745794 | 0.00032041929557572504 |  |  |  |
| r35_notext_train_zip_s0 | 916 | 0.007681631312404104 | 0.007710136140517631 | 0.00032041929557572504 |  |  |  |
| r35_notext_train_zip_s0_e30 | 916 | 0.0007037868820120485 | 0.0007066095402858849 | 0.00032041929557572504 |  |  |  |
| r35_notext_train_zip_s1 | 916 | 0.012539199348973209 | 0.012588363129583191 | 0.00032041929557572504 |  |  |  |
| r35_notext_train_zip_s1_e30 | 916 | 0.0008050750699175868 | 0.0008079523917194071 | 0.00032041929557572504 |  |  |  |
| r35_notext_train_zip_s2 | 916 | 0.011560185607389343 | 0.011610133560509847 | 0.00032041929557572504 |  |  |  |
| r35_notext_train_zip_s2_e30 | 916 | 0.000568651762936902 | 0.0005708360419803093 | 0.00032041929557572504 |  |  |  |
| s140_full_train_zip_shuf_s0 | 915 | 0.0011305770165974123 | 0.001133836377842781 | 0.0007070953806794907 |  |  |  |
| s140_full_train_zip_shuf_s1 | 915 | 0.001010362987301867 | 0.0010147543078321815 | 0.0007063272593780273 |  |  |  |
| s140_full_train_zip_shuf_s2 | 915 | 0.002294498247829314 | 0.0023038048383267604 | 0.0007315523297244953 |  |  |  |
| s140_full_vali_zip_shuf_s0 | 306 | 0.0012088072777790065 | 0.001209944193539819 | 0.0007909132349577792 |  |  |  |
| s140_full_vali_zip_shuf_s1 | 306 | 0.001050104921404687 | 0.0010546706359441105 | 0.0006534775043424117 |  |  |  |
| s140_full_vali_zip_shuf_s2 | 306 | 0.002270050339731295 | 0.0022903717017821617 | 0.0006445404610580375 |  |  |  |
| s35_full_train_zip_shuf_s0 | 916 | 0.000753038265216797 | 0.0007552032152157512 | 0.0003398901051701082 |  |  |  |
| s35_full_train_zip_shuf_s1 | 916 | 0.0004643605293600778 | 0.0004655984927535779 | 0.0003616982305160245 |  |  |  |
| s35_full_train_zip_shuf_s2 | 916 | 0.0005374030679400263 | 0.0005338096264737034 | 0.00031564736102005804 |  |  |  |
| s35_full_vali_zip_shuf_s0 | 306 | 0.0008784371324640728 | 0.0008768580540655692 | 0.00039082251760256154 |  |  |  |
| s35_full_vali_zip_shuf_s1 | 306 | 0.0005125341289223259 | 0.000516281144255294 | 0.00036048245396449547 |  |  |  |
| s35_full_vali_zip_shuf_s2 | 306 | 0.0006646352340848621 | 0.0006722260675425571 | 0.0004471690342298645 |  |  |  |
| s70_full_train_zip_shuf_s0 | 916 | 0.001702492401885588 | 0.0017071120259233472 | 0.0004078569861962176 |  |  |  |
| s70_full_train_zip_shuf_s1 | 916 | 0.00064223713996594 | 0.0006444783639290839 | 0.0004223736334066706 |  |  |  |
| s70_full_train_zip_shuf_s2 | 916 | 0.0011380561800856965 | 0.001133306718061528 | 0.0003752144659065337 |  |  |  |
| s70_full_vali_zip_shuf_s0 | 306 | 0.0017315687332734532 | 0.001744659893174063 | 0.00045761529303477025 |  |  |  |
| s70_full_vali_zip_shuf_s1 | 306 | 0.0007034770398046949 | 0.0007035707119600255 | 0.00042432495296975846 |  |  |  |
| s70_full_vali_zip_shuf_s2 | 306 | 0.0011894078505048644 | 0.0011997197921130968 | 0.0005413761595356572 |  |  |  |
| t35_full_zip_s0_stage1_e30 | 305 | 0.0009273663540534284 | 0.0009407799184806066 | 0.0003169213106842553 | 30 | 0.0008546793008652672 | 0.0009273663540534284 |
| t35_full_zip_s1_stage1_e30 | 305 | 0.0007824486248907416 | 0.0007940258974785409 | 0.0003169213106842553 | 26 | 0.0007137547927482977 | 0.0007824486248907416 |
| t35_full_zip_s2_stage1_e30 | 305 | 0.0006875301050649459 | 0.0006978463346496519 | 0.0003169213106842553 | 30 | 0.000560869924088558 | 0.0006875301050649457 |
| t35_notext_zip_s0_stage1_e30 | 305 | 0.0006560408257353764 | 0.0006664414934106229 | 0.0003169213106842553 | 28 | 0.0006589692350547655 | 0.0006560408257353765 |
| t35_notext_zip_s1_stage1_e30 | 305 | 0.0008154696171455945 | 0.0008270456895665487 | 0.0003169213106842553 | 30 | 0.0007430232666566119 | 0.0008154696171455945 |
| t35_notext_zip_s2_stage1_e30 | 305 | 0.0007652227009202269 | 0.0007775713083851164 | 0.0003169213106842553 | 30 | 0.0007947776365634709 | 0.0007652227009202269 |
| y35_all_zip_s0_e30 | 305 | 0.0009447324694725986 | 0.000958352093647958 | 0.0003169213106842553 |  |  |  |
| y35_all_zip_s1_e30 | 305 | 0.0007906834318064163 | 0.0008027762729422277 | 0.0003169213106842553 |  |  |  |
| y35_all_zip_s2_e30 | 305 | 0.0007114277070963373 | 0.0007216658175514723 | 0.0003169213106842553 |  |  |  |
| y35_type_zip_s0_e30 | 305 | 0.0009193207019204372 | 0.0009327623728634518 | 0.0003169213106842553 |  |  |  |
| y35_type_zip_s1_e30 | 305 | 0.0007749237292294407 | 0.0007869552867991507 | 0.0003169213106842553 |  |  |  |
| y35_type_zip_s2_e30 | 305 | 0.0006763157169732743 | 0.0006844995045549566 | 0.0003169213106842553 |  |  |  |

## 2. Own-split exports (lead's `own_split_table.py`)

### README-protocol checkpoints on their own train and test splits, 35 bars
| epochs | arm | seed | split | events | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|---|---|---|
| 10 | full | 0 | train | all | 916 | 0.01157691 | 0.00032158 | 36.000 | 47.094 |
| 10 | full | 0 | train | GDP | 88 | 0.01278100 | 0.00025662 | 49.806 | 35.829 |
| 10 | full | 0 | test | all | 305 | 0.01225048 | 0.00032206 | 38.038 | 126.966 |
| 10 | full | 0 | test | GDP | 106 | 0.01079347 | 0.00021856 | 49.384 | 163.003 |
| 10 | full | 1 | train | all | 916 | 0.01404612 | 0.00032158 | 43.678 | 49.442 |
| 10 | full | 1 | train | GDP | 88 | 0.01843148 | 0.00025662 | 71.825 | 53.175 |
| 10 | full | 1 | test | all | 305 | 0.01290550 | 0.00032206 | 40.072 | 74.588 |
| 10 | full | 1 | test | GDP | 106 | 0.00781777 | 0.00021856 | 35.769 | 49.772 |
| 10 | full | 2 | train | all | 916 | 0.01333009 | 0.00032158 | 41.452 | 48.146 |
| 10 | full | 2 | train | GDP | 88 | 0.01841281 | 0.00025662 | 71.752 | 59.202 |
| 10 | full | 2 | test | all | 305 | 0.01000217 | 0.00032206 | 31.057 | 62.459 |
| 10 | full | 2 | test | GDP | 106 | 0.00317003 | 0.00021856 | 14.504 | 49.139 |
| 10 | notext | 0 | train | all | 916 | 0.00771014 | 0.00032158 | 23.976 | 35.130 |
| 10 | notext | 0 | train | GDP | 88 | 0.01052538 | 0.00025662 | 41.016 | 43.341 |
| 10 | notext | 0 | test | all | 305 | 0.00634318 | 0.00032206 | 19.696 | 48.979 |
| 10 | notext | 0 | test | GDP | 106 | 0.00264648 | 0.00021856 | 12.109 | 31.668 |
| 10 | notext | 1 | train | all | 916 | 0.01258836 | 0.00032158 | 39.145 | 59.948 |
| 10 | notext | 1 | train | GDP | 88 | 0.01588455 | 0.00025662 | 61.900 | 119.083 |
| 10 | notext | 1 | test | all | 305 | 0.01072409 | 0.00032206 | 33.298 | 64.756 |
| 10 | notext | 1 | test | GDP | 106 | 0.00599008 | 0.00021856 | 27.407 | 40.227 |
| 10 | notext | 2 | train | all | 916 | 0.01161013 | 0.00032158 | 36.103 | 47.611 |
| 10 | notext | 2 | train | GDP | 88 | 0.01252534 | 0.00025662 | 48.810 | 63.106 |
| 10 | notext | 2 | test | all | 305 | 0.01114128 | 0.00032206 | 34.594 | 88.676 |
| 10 | notext | 2 | test | GDP | 106 | 0.00828122 | 0.00021856 | 37.890 | 96.101 |
| 30 | full | 0 | train | all | 916 | 0.00102277 | 0.00032158 | 3.180 | 4.509 |
| 30 | full | 0 | train | GDP | 88 | 0.00102138 | 0.00025662 | 3.980 | 2.451 |
| 30 | full | 0 | test | all | 305 | 0.00094078 | 0.00032206 | 2.921 | 7.932 |
| 30 | full | 0 | test | GDP | 106 | 0.00078769 | 0.00021856 | 3.604 | 12.013 |
| 30 | full | 1 | train | all | 916 | 0.00094563 | 0.00032158 | 2.941 | 3.443 |
| 30 | full | 1 | train | GDP | 88 | 0.00103256 | 0.00025662 | 4.024 | 2.698 |
| 30 | full | 1 | test | all | 305 | 0.00079403 | 0.00032206 | 2.465 | 7.010 |
| 30 | full | 1 | test | GDP | 106 | 0.00052999 | 0.00021856 | 2.425 | 9.002 |
| 30 | full | 2 | train | all | 916 | 0.00087008 | 0.00032158 | 2.706 | 5.451 |
| 30 | full | 2 | train | GDP | 88 | 0.00086819 | 0.00025662 | 3.383 | 6.174 |
| 30 | full | 2 | test | all | 305 | 0.00069785 | 0.00032206 | 2.167 | 6.319 |
| 30 | full | 2 | test | GDP | 106 | 0.00049916 | 0.00021856 | 2.284 | 9.872 |
| 30 | notext | 0 | train | all | 916 | 0.00070661 | 0.00032158 | 2.197 | 2.240 |
| 30 | notext | 0 | train | GDP | 88 | 0.00069879 | 0.00025662 | 2.723 | 1.862 |
| 30 | notext | 0 | test | all | 305 | 0.00066644 | 0.00032206 | 2.069 | 4.077 |
| 30 | notext | 0 | test | GDP | 106 | 0.00056454 | 0.00021856 | 2.583 | 5.111 |
| 30 | notext | 1 | train | all | 916 | 0.00080795 | 0.00032158 | 2.512 | 3.361 |
| 30 | notext | 1 | train | GDP | 88 | 0.00075261 | 0.00025662 | 2.933 | 3.054 |
| 30 | notext | 1 | test | all | 305 | 0.00082705 | 0.00032206 | 2.568 | 5.589 |
| 30 | notext | 1 | test | GDP | 106 | 0.00095417 | 0.00021856 | 4.366 | 7.287 |
| 30 | notext | 2 | train | all | 916 | 0.00057084 | 0.00032158 | 1.775 | 1.920 |
| 30 | notext | 2 | train | GDP | 88 | 0.00045726 | 0.00025662 | 1.782 | 1.397 |
| 30 | notext | 2 | test | all | 305 | 0.00077757 | 0.00032206 | 2.414 | 3.300 |
| 30 | notext | 2 | test | GDP | 106 | 0.00080579 | 0.00021856 | 3.687 | 6.719 |

### Shuffled-split full checkpoints on their own splits
| horizon | seed | own split | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|---|
| 35 | 0 | train | 916 | 0.00075520 | 0.00034088 | 2.215 | 5.013 |
| 35 | 0 | test | 305 | 0.00085899 | 0.00031528 | 2.725 | 5.036 |
| 35 | 0 | validation | 306 | 0.00087686 | 0.00038676 | 2.267 | 4.388 |
| 35 | 1 | train | 916 | 0.00046560 | 0.00036259 | 1.284 | 2.025 |
| 35 | 1 | test | 305 | 0.00043096 | 0.00032353 | 1.332 | 2.055 |
| 35 | 1 | validation | 306 | 0.00051628 | 0.00036218 | 1.425 | 2.531 |
| 35 | 2 | train | 916 | 0.00053381 | 0.00031249 | 1.708 | 2.742 |
| 35 | 2 | test | 305 | 0.00049923 | 0.00034372 | 1.452 | 3.034 |
| 35 | 2 | validation | 306 | 0.00067223 | 0.00045236 | 1.486 | 3.009 |
| 70 | 0 | train | 916 | 0.00170711 | 0.00040899 | 4.174 | 8.384 |
| 70 | 0 | test | 305 | 0.00184248 | 0.00037413 | 4.925 | 10.376 |
| 70 | 0 | validation | 306 | 0.00174466 | 0.00045285 | 3.853 | 8.746 |
| 70 | 1 | train | 916 | 0.00064448 | 0.00042333 | 1.522 | 2.678 |
| 70 | 1 | test | 305 | 0.00070894 | 0.00041671 | 1.701 | 2.580 |
| 70 | 1 | validation | 306 | 0.00070357 | 0.00042509 | 1.655 | 3.014 |
| 70 | 2 | train | 916 | 0.00113331 | 0.00037136 | 3.052 | 6.502 |
| 70 | 2 | test | 305 | 0.00126252 | 0.00040280 | 3.134 | 6.474 |
| 70 | 2 | validation | 306 | 0.00119972 | 0.00054756 | 2.191 | 6.338 |
| 140 | 0 | train | 915 | 0.00113384 | 0.00070754 | 1.602 | 2.463 |
| 140 | 0 | test | 305 | 0.00101689 | 0.00060252 | 1.688 | 2.648 |
| 140 | 0 | validation | 306 | 0.00120994 | 0.00079391 | 1.524 | 2.385 |
| 140 | 1 | train | 915 | 0.00101475 | 0.00070981 | 1.430 | 2.454 |
| 140 | 1 | test | 305 | 0.00118918 | 0.00078518 | 1.515 | 2.336 |
| 140 | 1 | validation | 306 | 0.00105467 | 0.00065292 | 1.615 | 2.583 |
| 140 | 2 | train | 915 | 0.00230380 | 0.00073076 | 3.153 | 7.701 |
| 140 | 2 | test | 305 | 0.00270284 | 0.00075158 | 3.596 | 8.053 |
| 140 | 2 | validation | 306 | 0.00229037 | 0.00065245 | 3.510 | 8.703 |

### The same examples regrouped by the README split, beside the released checkpoint
| horizon | model | events | README train n | README test n | median ratio, README train | median ratio, README test | test over train | ratio of means, README train | ratio of means, README test |
|---|---|---|---|---|---|---|---|---|---|
| 35 | released | all | 916 | 305 | 2.340 | 3.400 | 1.453 | 1.325 | 1.487 |
| 35 | released | GDP | 88 | 106 | 2.876 | 4.137 | 1.439 | 1.510 | 1.578 |
| 35 | shuffled, seed 0 | all | 916 | 305 | 4.156 | 6.795 | 1.635 | 2.283 | 2.297 |
| 35 | shuffled, seed 0 | GDP | 88 | 106 | 4.337 | 9.108 | 2.100 | 3.255 | 2.711 |
| 35 | shuffled, seed 1 | all | 916 | 305 | 1.908 | 2.636 | 1.382 | 1.331 | 1.398 |
| 35 | shuffled, seed 1 | GDP | 88 | 106 | 1.770 | 2.755 | 1.557 | 1.388 | 1.213 |
| 35 | shuffled, seed 2 | all | 916 | 305 | 2.693 | 3.094 | 1.149 | 1.625 | 1.564 |
| 35 | shuffled, seed 2 | GDP | 88 | 106 | 2.534 | 3.865 | 1.525 | 1.592 | 1.737 |
| 70 | released | all | 916 | 305 | 2.621 | 3.628 | 1.384 | 1.475 | 1.782 |
| 70 | released | GDP | 88 | 106 | 3.518 | 4.208 | 1.196 | 1.400 | 1.547 |
| 70 | shuffled, seed 0 | all | 916 | 305 | 7.379 | 12.140 | 1.645 | 4.040 | 4.530 |
| 70 | shuffled, seed 0 | GDP | 88 | 106 | 9.008 | 14.634 | 1.625 | 5.614 | 6.132 |
| 70 | shuffled, seed 1 | all | 916 | 305 | 2.525 | 3.406 | 1.349 | 1.586 | 1.627 |
| 70 | shuffled, seed 1 | GDP | 88 | 106 | 1.886 | 2.963 | 1.571 | 1.487 | 1.208 |
| 70 | shuffled, seed 2 | all | 916 | 305 | 4.735 | 10.105 | 2.134 | 2.708 | 2.781 |
| 70 | shuffled, seed 2 | GDP | 88 | 106 | 4.376 | 14.216 | 3.248 | 2.820 | 3.631 |
| 140 | released | all | 915 | 305 | 2.145 | 2.681 | 1.250 | 1.476 | 1.457 |
| 140 | released | GDP | 88 | 106 | 1.708 | 3.103 | 1.817 | 1.645 | 1.680 |
| 140 | shuffled, seed 0 | all | 915 | 305 | 2.053 | 3.139 | 1.529 | 1.492 | 1.737 |
| 140 | shuffled, seed 0 | GDP | 88 | 106 | 1.778 | 5.022 | 2.824 | 1.394 | 2.342 |
| 140 | shuffled, seed 1 | all | 915 | 305 | 2.170 | 2.666 | 1.229 | 1.447 | 1.637 |
| 140 | shuffled, seed 1 | GDP | 88 | 106 | 2.351 | 3.388 | 1.441 | 1.833 | 1.706 |
| 140 | shuffled, seed 2 | all | 915 | 305 | 8.413 | 8.202 | 0.975 | 3.500 | 3.296 |
| 140 | shuffled, seed 2 | GDP | 88 | 106 | 5.989 | 6.902 | 1.152 | 4.752 | 3.248 |

## 3. README protocol at 35 bars at 10 and 30 epochs, and the shuffled blocks with the new released-against-full columns (lead's `pair_table.py`)

### 35 bars, zip order, MOMENT init stage1, 10 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.01207578 | 0.00630991 | 0.00978367 | +91.4% | +9.06 / +8.80 | 31.1% | 10 / 10 | 0.010539 / 0.004872 | 0.00031692 | 0.00047297 | -92.5% | -7.38 / -7.08 | 95.7% | -96.1% | -11.76 / -11.53 | 95.4% |
| 1 | 0.01288838 | 0.01066502 | 0.00531960 | +20.8% | +1.90 / +1.82 | 45.2% | 9 / 10 | 0.010726 / 0.008458 | 0.00031692 | 0.00047297 | -95.6% | -10.04 / -9.86 | 95.1% | -96.3% | -9.38 / -8.88 | 93.1% |
| 2 | 0.00996180 | 0.01099868 | 0.01409741 | -9.4% | -1.13 / -1.08 | 52.1% | 10 / 9 | 0.007330 / 0.009596 | 0.00031692 | 0.00047297 | -95.7% | -13.20 / -12.69 | 94.1% | -95.3% | -7.87 / -7.48 | 92.5% |
| mean | 0.01164199 | 0.00932454 | 0.00973356 | +24.9% over seeds [0, 1, 2] | | | | 0.009532 / 0.007642 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 35 bars, zip order, MOMENT init stage1, 30 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00092737 | 0.00065604 | not run | +41.4% | +3.57 / +3.53 | 23.3% | 30 / 28 | 0.000855 / 0.000659 | 0.00031692 | 0.00047297 | -27.9% | -2.32 / -2.31 | 52.5% | -49.0% | -5.98 / -5.89 | 72.5% |
| 1 | 0.00078245 | 0.00081547 | not run | -4.0% | -0.31 / -0.31 | 38.7% | 26 / 30 | 0.000714 / 0.000743 | 0.00031692 | 0.00047297 | -42.0% | -3.10 / -3.10 | 62.6% | -39.6% | -3.53 / -3.52 | 68.5% |
| 2 | 0.00068753 | 0.00076522 | not run | -10.2% | -1.18 / -1.18 | 37.0% | 30 / 30 | 0.000561 / 0.000795 | 0.00031692 | 0.00047297 | -38.2% | -4.48 / -4.47 | 52.8% | -31.2% | -4.49 / -4.46 | 66.6% |
| mean | 0.00079912 | 0.00074558 | not run | +7.2% over seeds [0, 1, 2] | | | | 0.000710 / 0.000732 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 35 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs
paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00086137 | 0.00055255 | not run | +55.9% | +3.94 / +3.75 | 36.1% | 8 / 7 | 0.000878 / 0.000671 | 0.00031737 | 0.00044628 | -19.2% | -1.61 / -1.60 | 54.1% | -48.2% | -5.79 / -5.57 | 70.5% |
| 1 | 0.00045417 | 0.00098505 | not run | -53.9% | -3.20 / -3.19 | 57.0% | 10 / 9 | 0.000513 / 0.000795 | 0.00034503 | 0.00048486 | -50.8% | -3.29 / -3.28 | 54.1% | +6.8% | +0.83 / +0.82 | 44.9% |
| 2 | 0.00049905 | 0.00089102 | not run | -44.0% | -4.43 / -4.35 | 56.1% | 7 / 10 | 0.000665 / 0.000856 | 0.00034114 | 0.00047808 | -46.3% | -5.00 / -4.92 | 55.7% | -4.2% | -0.55 / -0.55 | 51.5% |
| mean | 0.00060486 | 0.00080954 | not run | -25.3% over seeds [0, 1, 2] | | | | 0.000685 / 0.000774 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 70 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs
paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00186075 | 0.00056843 | not run | +227.3% | +8.93 / +8.24 | 24.3% | 7 / 7 | 0.001732 / 0.000728 | 0.00037478 | 0.00062536 | +10.0% | +0.79 / +0.79 | 53.4% | -66.4% | -7.52 / -7.10 | 78.7% |
| 1 | 0.00076645 | 0.00076104 | not run | +0.7% | -0.15 / -0.15 | 56.7% | 10 / 10 | 0.000703 / 0.000788 | 0.00045403 | 0.00072169 | -5.2% | -0.76 / -0.75 | 53.8% | -5.8% | -0.82 / -0.82 | 44.9% |
| 2 | 0.00125576 | 0.00086347 | not run | +45.4% | +5.13 / +5.13 | 31.8% | 4 / 9 | 0.001189 / 0.000834 | 0.00040015 | 0.00057282 | -33.7% | -3.26 / -3.24 | 49.5% | -54.4% | -7.30 / -7.31 | 80.0% |
| mean | 0.00129432 | 0.00073098 | not run | +77.1% over seeds [0, 1, 2] | | | | 0.001208 / 0.000784 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

### 140 bars, zip order, MOMENT init stage1, shuffled split, 10 epochs
paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00101202 | 0.00125441 | not run | -19.3% | -1.56 / -1.28 | 42.6% | 10 / 10 | 0.001209 / 0.001345 | 0.00059908 | 0.00090060 | -28.2% | -2.47 / -2.02 | 56.4% | -11.0% | -2.12 / -2.09 | 59.0% |
| 1 | 0.00122476 | 0.00128362 | not run | -4.6% | -0.89 / -0.89 | 50.2% | 9 / 9 | 0.001050 / 0.001068 | 0.00082642 | 0.00124323 | -3.1% | -0.58 / -0.58 | 55.4% | +1.5% | +0.27 / +0.27 | 51.1% |
| 2 | 0.00277802 | 0.00223325 | not run | +24.4% | +4.13 / +4.04 | 41.0% | 6 / 4 | 0.002270 / 0.001940 | 0.00075658 | 0.00123405 | -44.7% | -6.79 / -6.62 | 81.0% | -55.6% | -9.45 / -9.07 | 83.6% |
| mean | 0.00167160 | 0.00159043 | not run | +5.1% over seeds [0, 1, 2] | | | | 0.001510 / 0.001451 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00


## 4. Wrong-text check on the 30-epoch full checkpoints (lead's `perm_table.py`)

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z by example / by date | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| retrained, README split, 30 epochs | 35 | all | 0 | 0.00092737 | 0.00094473 | +1.87% | +0.73 / +0.73 | 50.2% | 0.075 | 0.00065604 |
| retrained, README split, 30 epochs | 35 | all | 1 | 0.00078245 | 0.00079068 | +1.05% | +0.42 / +0.42 | 48.2% | 0.073 | 0.00081547 |
| retrained, README split, 30 epochs | 35 | all | 2 | 0.00068753 | 0.00071143 | +3.48% | +0.85 / +0.86 | 55.7% | 0.141 | 0.00076522 |
| retrained, README split, 30 epochs | 35 | type | 0 | 0.00092737 | 0.00091932 | -0.87% | -0.45 / -0.45 | 51.8% | 0.050 | 0.00065604 |
| retrained, README split, 30 epochs | 35 | type | 1 | 0.00078245 | 0.00077492 | -0.96% | -0.43 / -0.43 | 43.9% | 0.057 | 0.00081547 |
| retrained, README split, 30 epochs | 35 | type | 2 | 0.00068753 | 0.00067632 | -1.63% | -0.39 / -0.39 | 48.2% | 0.089 | 0.00076522 |

## 5. Weight-drift log (cluster CPU job, checkpoints are not on this machine, so this section can only be checked against the log)

```
assets/checkpoints/CAMEF_SP500_Len35/best_model.pth gpt_block_max_abs=1.146e-03..1.927e-03 gpt_rms=2.252e-04 gpt_rel_l2=1.720e-03 moment_is_stage1=True
runs/t35_full_zip_s0_stage1_e30/model/best_model.pth gpt_block_max_abs=2.517e-03..4.139e-03 gpt_rms=4.798e-04 gpt_rel_l2=3.665e-03 moment_is_stage1=True
runs/t35_full_zip_s1_stage1_e30/model/best_model.pth gpt_block_max_abs=2.493e-03..3.168e-03 gpt_rms=3.989e-04 gpt_rel_l2=3.047e-03 moment_is_stage1=True
runs/t35_full_zip_s2_stage1_e30/model/best_model.pth gpt_block_max_abs=2.392e-03..3.258e-03 gpt_rms=4.735e-04 gpt_rel_l2=3.616e-03 moment_is_stage1=True
runs/t35_notext_zip_s0_stage1_e30/model/best_model.pth gpt_block_max_abs=2.623e-03..3.477e-03 gpt_rms=4.317e-04 gpt_rel_l2=3.297e-03 moment_is_stage1=True
runs/t35_notext_zip_s1_stage1_e30/model/best_model.pth gpt_block_max_abs=2.302e-03..3.363e-03 gpt_rms=4.233e-04 gpt_rel_l2=3.233e-03 moment_is_stage1=True
runs/t35_notext_zip_s2_stage1_e30/model/best_model.pth gpt_block_max_abs=2.296e-03..3.803e-03 gpt_rms=4.542e-04 gpt_rel_l2=3.469e-03 moment_is_stage1=True
runs/t35_full_zip_s0_stage1/model/best_model.pth gpt_block_max_abs=2.389e-03..4.075e-03 gpt_rms=4.472e-04 gpt_rel_l2=3.416e-03 moment_is_stage1=True
runs/t35_full_zip_s1_stage1_r2/model/best_model.pth gpt_block_max_abs=2.139e-03..2.857e-03 gpt_rms=3.824e-04 gpt_rel_l2=2.920e-03 moment_is_stage1=True
runs/t35_full_zip_s2_stage1/model/best_model.pth gpt_block_max_abs=2.334e-03..3.127e-03 gpt_rms=4.632e-04 gpt_rel_l2=3.538e-03 moment_is_stage1=True
runs/t35_notext_zip_s0_stage1/model/best_model.pth gpt_block_max_abs=2.275e-03..3.226e-03 gpt_rms=4.139e-04 gpt_rel_l2=3.161e-03 moment_is_stage1=True
runs/t35_notext_zip_s1_stage1/model/best_model.pth gpt_block_max_abs=2.023e-03..3.067e-03 gpt_rms=4.057e-04 gpt_rel_l2=3.099e-03 moment_is_stage1=True
runs/t35_notext_zip_s2_stage1/model/best_model.pth gpt_block_max_abs=2.136e-03..3.149e-03 gpt_rms=4.298e-04 gpt_rel_l2=3.283e-03 moment_is_stage1=True
runs/t35_full_zip_s0_stage1_shuf/model/best_model.pth gpt_block_max_abs=1.633e-03..4.067e-03 gpt_rms=3.406e-04 gpt_rel_l2=2.601e-03 moment_is_stage1=True
runs/t35_full_zip_s1_stage1_shuf/model/best_model.pth gpt_block_max_abs=1.331e-03..1.952e-03 gpt_rms=2.350e-04 gpt_rel_l2=1.795e-03 moment_is_stage1=True
runs/t35_full_zip_s2_stage1_shuf/model/best_model.pth gpt_block_max_abs=1.295e-03..1.878e-03 gpt_rms=2.467e-04 gpt_rel_l2=1.885e-03 moment_is_stage1=True
runs/t35_notext_zip_s0_stage1_shuf/model/best_model.pth gpt_block_max_abs=1.776e-03..3.349e-03 gpt_rms=3.176e-04 gpt_rel_l2=2.426e-03 moment_is_stage1=True
runs/t35_notext_zip_s1_stage1_shuf/model/best_model.pth gpt_block_max_abs=1.738e-03..3.757e-03 gpt_rms=3.380e-04 gpt_rel_l2=2.581e-03 moment_is_stage1=True
runs/t35_notext_zip_s2_stage1_shuf/model/best_model.pth gpt_block_max_abs=1.762e-03..3.263e-03 gpt_rms=3.236e-04 gpt_rel_l2=2.471e-03 moment_is_stage1=True
```

## 6. Lead's claims to check

"Paper" means arXiv 2502.04592v2: Table 2 for the full model (0.00048860 at 35 bars) and Table 3 for the text-removed model (0.00074). These paper values are copied, not reproduced. "Repeat-last-bar" is the forecast that holds each channel at its last input value.

State of the runs when this file was written
- Finished with a saved export: the 24 own-split exports of SPEC A7 (`r35_*`, `s*`), the six 30-epoch runs at 35 bars (`t35_*_e30`) and the twelve evaluations of SPEC A8 on their checkpoints (`r35_*_e30`, `y35_*_e30`).
- Still running: the twelve 30-epoch runs at 70 and 140 bars (`t70_*_e30`, `t140_*_e30`). They have no export and no claim here concerns them.

F1. 10-epoch README checkpoints on their own train split, section 2, first table, rows with epochs 10
- Ratio of means to repeat-last-bar on the README train split (916 examples): 36.0, 43.7, 41.5 for the full arm and 24.0, 39.1, 36.1 for the text-removed arm, seeds 0, 1, 2. On the test split (305 examples): 38.0, 40.1, 31.1 and 19.7, 33.3, 34.6.
- Every train ratio is above 5, the threshold fixed in SPEC A7 before the exports were run. Reading by that rule: at 10 epochs the README command has not fitted its own training data in either arm.

F2. Shuffled full checkpoints on their own splits, section 2, second table
- Ratio of means on own train against own test: 2.22 against 2.73, 1.28 against 1.33, 1.71 against 1.45 (35 bars, seeds 0 to 2). 4.17 against 4.93, 1.52 against 1.70, 3.05 against 3.13 (70 bars). 1.60 against 1.69, 1.43 against 1.52, 3.15 against 3.60 (140 bars).
- The test ratio is 0.85 to 1.23 times the train ratio and higher in 8 of 9 models. The median per-example ratio on test differs from the one on train by -5 to +24 percent.
- The three exports of each model (train, test, validation) together cover every example exactly once, and the train and validation exports hold the ids of that seed's split in `shuffled_splits.json`.

F3. The same examples regrouped by the README split, section 2, third table
- Median per-example ratio on README test over README train. Released checkpoint: 1.45, 1.38, 1.25 for all events and 1.44, 1.20, 1.82 for GDP events at 35, 70, 140 bars. Our shuffled models, seeds 0, 1, 2: 35 bars all 1.64, 1.38, 1.15 and GDP 2.10, 1.56, 1.53. 70 bars all 1.65, 1.35, 2.13 and GDP 1.63, 1.57, 3.25. 140 bars all 1.53, 1.23, 0.98 and GDP 2.82, 1.44, 1.15.
- By the rule fixed in SPEC A7 (our value at least half as far above 1 as the released one in at least two of three seeds), the released checkpoint's difference is "explained by the composition of the README splits" in all six rows: 2 of 3, 3 of 3, 3 of 3, 3 of 3, 2 of 3, 2 of 3 seeds.
- The lead's conclusion: the README-train against README-test table cannot tell how the released checkpoints were trained.

F4. 30 epochs under the README protocol at 35 bars, section 3, block "30 epochs"
- Test MSE of the full arm 0.00092737, 0.00078245, 0.00068753 and of the text-removed arm 0.00065604, 0.00081547, 0.00076522, seeds 0, 1, 2, on the same 305 ids as `e35_full_zip`.
- Full against text removed: +41.4, -4.0, -10.2 percent, paired z by date +3.53, -0.31, -1.18. The full model has the lower squared error on 23.3, 38.7 and 37.0 percent of the examples. By the A6 rule the direction is not determined by three seeds.
- Both arms are at 2.1 to 2.9 times repeat-last-bar (0.00031692). The text-removed arm is at 0.89 to 1.10 times the paper's 0.00074 and the full arm at 1.41 to 1.90 times the paper's 0.00048860.
- The released checkpoint (0.00047297 on these examples) is 27.9, 42.0 and 38.2 percent below the text-removed arm (z by date -2.31, -3.10, -4.47) and 49.0, 39.6 and 31.2 percent below the full arm (z by date -5.89, -3.52, -4.46).

F5. Trajectory and determinism of the 30-epoch runs (cluster logs)
- Epochs 1 to 10 of each run print the same validation and test MSE as the 10-epoch run of the same arm and seed (`t35_full_zip_s1_stage1_r2` for the full arm of seed 1).
- The selected epochs are 30, 26, 30 (full) and 28, 30, 30 (text removed), and each export equals the test MSE its log prints at that epoch.
- In every run the test MSE is still above 5 times repeat-last-bar (0.0015846) at epoch 20, and it first falls below 0.001 at epoch 27, 23, 25 (full) and 23, 27, 23 (text removed).
- Over epochs 26 to 30 the test MSE of one run spans up to 23 percent (0.000815 to 0.001001 for the text-removed arm of seed 1).

F6. Released checkpoint against our shuffled full arm on the same examples, section 3, shuffled blocks, column "released vs full retrained"
- 35 bars: -48.2, +6.8, -4.2 percent for seeds 0, 1, 2. 70 bars: -66.4, -5.8, -54.4. 140 bars: -11.0, +1.5, -55.6.

F7. Deterministic evaluation against Table 2 (numbers already verified in the first two reports, the claim is the inference)
- The released checkpoints score 3.2, 2.3 and 19.3 percent below Table 2 on the README test split under the zip order and 23.8, 24.4 and 21.8 percent below it under the sorted order.
- The lead's inference: if the paper's test set were the README test split in either of these listing orders, and the released checkpoints were the models behind Table 2, a deterministic evaluation would return Table 2 to its printed digits. It does not.

F8. Own-train export of the 30-epoch checkpoints, section 2, first table, rows with epochs 30
- Ratio of means to repeat-last-bar on the README train split: 3.18, 2.94, 2.71 (full) and 2.20, 2.51, 1.78 (text removed), seeds 0, 1, 2. On the test split: 2.92, 2.47, 2.17 and 2.07, 2.57, 2.41.
- Every train ratio is below 5, the threshold SPEC A8 fixed before the exports were run. Reading by A8: the failure to fit of F1 holds for 10 epochs only.
- The released checkpoint's ratio on the same train examples is 1.33 (`m35_train_zip`), so the 30-epoch models stand at 1.3 to 2.4 times the released model's ratio on train.
- Each export uses the checkpoint of the 30-epoch run with the same arm and seed (equal `checkpoint_sha256` in `meta.json`).

F9. Wrong-text check on the 30-epoch full checkpoints, section 4
- ids and targets equal those of the factual export `t35_full_zip_s{seed}_stage1_e30`. Every example gets another example's text, and under the `type` scheme a text of its own event type.
- Change in batch-mean MSE: +1.87, +1.05, +3.48 percent (any type) and -0.87, -0.96, -1.63 percent (same type), seeds 0, 1, 2. Paired z by date between -0.45 and +0.86. 43.9 to 55.7 percent of the examples get worse.
- Reading by A8: neither permutation moves the error by more than two standard errors, so the fitted model does not depend on which announcement it reads.
- Over all 42 permutation runs in the evidence folder (released, shuffled, 30 epochs) the paired z grouped by date differs from the paired z by example by at most 0.05.

F10. Weight drift, section 5 (log only)
- Root mean square change of the GPT-2 blocks from the public weights at 35 bars: released 2.252e-4. Shuffled 10-epoch runs 2.350e-4 to 3.406e-4. README 10-epoch runs 3.824e-4 to 4.632e-4. README 30-epoch runs 3.989e-4 to 4.798e-4, each larger than the 10-epoch run of the same arm and seed.
- The lead's reading: on this one statistic the released weights sit with the shuffled runs, and a longer README run moves away from them. Say whether the log supports the numbers and whether the reading goes beyond them.

F11. Order of events (records and cluster logs)
- SPEC amendment A8 is stamped 2026-11-24 12:05 local. Every wave 11 job (2218913 to 2218938 without 2218935) was submitted at 17:06 UTC on 2026-11-24, which is 12:06 local, and no cluster log of those runs starts earlier.
- A8 states that the lead had the 35-bar 30-epoch test scores in view when judging that the A4 condition for 70 and 140 bars was met. Say whether that judgment and its disclosure look sound to you.
