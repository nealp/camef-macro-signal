# Verification 2: CAMEF reproduction, retrained arms and diagnostics

VERDICT: CONFIRMED WITH NOTES. Every number in the lead's file and addendum recomputes from the saved exports, logs and raw data with my own code (all {{NCELLS}} compared cells agree at the lead's printed precision, {{NMISMATCH}} mismatches), all 51 exports equal their training logs at the best-validation epoch, and the shuffled splits rebuild from the seed, but claim K1 overstates one bound slightly, claim K10 is stronger than the evidence, and the nine shuffled horizon and seed pairs are not independent because 35 and 70 bars share identical splits.

Verifier: independent subagent, CPU only, no network, no GPU, no model run. Date 2026-11-24.
My scripts, written from upstream's `CAMEF.py` and `dataloader.py` and the export format, with none of the lead's table scripts read or imported: `reports/verifier_work_2/common.py`, `agg.py`, `logs.py`, `pairs.py`, `split.py`, `diag.py`, `member.py`, `build.py` (this report's tables). Intermediate outputs: `agg.json`, `logs.json`, `pairs.json`, `perm.json` in the same folder.

Definitions I used. Per-example squared error is the mean over the 4 channels and L steps of (float64(pred_scaled) minus target_scaled) squared. "Batch mean" is the mean over consecutive batches of 10 in file order (last batch short) of the batch's mean, as upstream's `test` computes it. Repeat-last-bar holds each channel at the last value of `seq_scaled`. Paired z by example is mean(d) over sd(d, ddof 1)/sqrt(n). Paired z by date is the cluster-robust version: mean(d) over sqrt(G/(G-1) times the sum over dates of (sum of d minus n_g mean(d)) squared)/n, with dates from the eight digits of the folder name. I also computed a t over per-date means as a cross-check.

## 1. Recomputed numbers beside the lead's

### 1a. Every run with an export (lead's section 1)

Differences are absolute. The lead printed these at full precision, so the differences are float summation noise (largest 2.1e-17). The last three columns compare my own parse of the cluster log with the lead's columns.

{{T1}}

### 1b. Pairs of arms (lead's section 2)

For the derived tables the lead printed rounded values, so I give my values rounded to the same digits and the largest difference in units of the last printed digit (0.5 or less means exact agreement after rounding).

{{T2}}

### 1c. Date overlap (lead's section 3)

{{T3}}

### 1d. Text permutation (lead's section 4)

The lead's "forecast shift / factual MSE" is the batch mean of the per-example squared shift over the batch-mean factual MSE. With plain means instead the values move by up to 0.010 (for example x35_type_zip_shuf_s1 0.148 instead of 0.138). The ranges in K7 hold under both definitions.

{{T4}}

### 1e. Released checkpoints by split (lead's section 5, first table)

{{T5}}

### 1f. Random 20 percent draws (lead's section 5, second table)

20,000 draws of 305 examples without replacement from the pooled train, test and validation exports of the released checkpoint, numpy `default_rng(20261124)`. Statistic: plain mean over the drawn examples (the batch mean in draw order gives the same to within 2e-7). To size the Monte Carlo error I repeated the draws with generator seeds 1, 2 and 3.

| horizon | quantity | lead | mine (seed 20261124) | abs diff | range over my 4 generator seeds |
|---|---|---|---|---|---|
| 35 | all examples | 0.00043172 | 0.00043172 | 0 | exact |
| 35 | mean of draws | 0.00043189 | 0.00043164 | 2.5e-7 | 0.00043164 to 0.00043210 |
| 35 | sd of draws | 0.00006161 | 0.00006120 | 4.1e-7 | 0.0000612 to 0.0000619 |
| 35 | 2.5th to 97.5th percentile | 0.00032533 to 0.00056235 | 0.00032599 to 0.00056215 | 6.6e-7, 2.0e-7 | |
| 35 | share at or above paper | 0.179 | 0.177 | 0.002 | 0.176 to 0.183 |
| 35 | share where model beats repeat-last-bar | 0.0000 | 0.0000 | 0 | 0 |
| 70 | all examples | 0.00056971 | 0.00056971 | 0 | exact |
| 70 | mean of draws | 0.00056896 | 0.00056926 | 3.0e-7 | 0.00056926 to 0.00057047 |
| 70 | sd of draws | 0.00006868 | 0.00006898 | 3.0e-7 | 0.0000689 to 0.0000699 |
| 70 | 2.5th to 97.5th percentile | 0.00044638 to 0.00071179 | 0.00044543 to 0.00071470 | 9.5e-7, 2.9e-6 | |
| 70 | share at or above paper | 0.133 | 0.131 | 0.002 | 0.131 to 0.136 |
| 70 | share where model beats repeat-last-bar | 0.0000 | 0.0000 | 0 | 0 |
| 140 | all examples | 0.00094327 | 0.00094327 | 0 | exact |
| 140 | mean of draws | 0.00094499 | 0.00094132 | 3.7e-6 | 0.00094132 to 0.00094496 |
| 140 | sd of draws | 0.00011877 | 0.00011911 | 3.4e-7 | 0.0001189 to 0.0001197 |
| 140 | 2.5th to 97.5th percentile | 0.00073037 to 0.00119338 | 0.00072982 to 0.00119020 | 5.5e-7, 3.2e-6 | |
| 140 | share at or above paper | 0.140 | 0.135 | 0.005 | 0.134 to 0.142 |
| 140 | share where model beats repeat-last-bar | 0.0000 | 0.0000 | 0 | 0 |

The Monte Carlo standard error of the mean of draws is about 4e-7 at 35 bars, 5e-7 at 70 and 8e-7 at 140, and of a share about 0.0025. Every lead value lies inside the range of my four generator seeds. The largest gap (140 bars, mean of draws, 3.7e-6) comes from my first seed sitting 2.3 standard errors below the population mean. My seed 2 gives 0.00094496.

### 1g. Released full model against retrained text-removed (addendum, claim K15)

{{T6}}

## 2. Checklist items

### Item 1. Aggregates

What I did: recomputed the batch mean, the plain mean and the repeat-last-bar batch mean for all 111 runs in the lead's section 1 from `pred.npz` in float64, and compared with the lead's columns and with `upstream_mse` in each `meta.json`.

Found: all 111 runs agree. Largest difference to the lead: 2.1e-17 (batch mean), 6.9e-18 (plain mean), 2.2e-19 (repeat-last-bar). Largest difference between my batch mean and `upstream_mse`: 6.9e-18. These are summation-order effects. Every n matches. The `tf433` runs are bit-identical to their `e` counterparts. There is no export in the evidence folder that the lead's table leaves out.

### Item 2. Identical examples

What I did: for every pair the lead compares (section 2 pairs, the `notextcl` arm, the released checkpoint on the same examples, sections 3 and 4, and the addendum) I asserted equal `ids` in the same order, equal `target_scaled` and equal `seq_scaled`. All passed. I then recomputed relative difference, paired z by example and by date, and the share where the full arm is better (table 1b).

Found: every value matches the lead at printed precision. Grouping by date never moves a z across 2 in either direction in sections 2 or K15. The largest shrinkage is 140 bars shuffled seed 0 (by example -1.56, by date -1.28). In K15, 140 bars shuffled seed 0 is the marginal case: -2.47 by example, -2.02 by date, -2.38 as a t over date means, so it stays beyond 2 on all three versions but only just on the lead's. In the overlap table one sign differs between my two date-grouped versions (140 bars seed 0, dates not in train: -0.35 cluster-robust, +0.12 over date means), both near zero, so no reading changes.

### Item 3. Export against training log

What I did: parsed every training cluster log myself. For each epoch block (line `Epoch: k/N, loss:`) I took the first following `Vali ... MSE Loss` and `Test ... MSE Loss`. I read `train` in `CAMEF/model/CAMEF.py`: after each epoch it sets `lastest_loss = float(vali_mse_loss)` and saves `best_model.pth` only when `lastest_loss < best_loss`, so the kept checkpoint is the first epoch with the lowest validation MSE. I applied that rule and compared the test MSE printed at that epoch with `upstream_mse`.

Found: in all 51 training runs with an export the two are equal to the last bit (difference 0.0). My best epoch equals the last `Saving Best Model @ iterK` line in every log and the lead's best epoch in every row. Every one of the 51 logs has 10 complete epochs and a `DONE` line. No row is void.

### Item 4. What each run was

What I did: checked the `RUN` and `LAUNCH` lines of all 58 training logs against the run name: horizon (`len`, `--seq-len`, `--pred-len`), listing order (`order`, `listdir`), seed, `--epochs` (10, or 30 for `_e30`), `--shuffle` present exactly for `_shuf`, batch size 10, output path equal to the run's own folder, the code commit, and the `MOMENT_INIT` line (present for every `stage1` run, absent for every `hf` run, matching `moment_init` in `LAUNCH`). The export metas name the run's own `best_model.pth`, the same listing order, and `shuffle: true` with the run's seed for the shuffled exports.

Found: all checks pass for all 58 logs. Commits used: full arm `49d1f55` (README), `bd54bbf` (shuffled), `4bada28` (30 epochs). Text-removed arm `2367fe9`, `ceea3dc`, `5f74f68`. Table-flag variant `ffca271`.

Read-only git: `git diff --stat` between each full and text-removed pair (49d1f55 and 2367fe9, bd54bbf and ceea3dc, 4bada28 and 5f74f68) shows one file, `CAMEF/model/CAMEF.py`, 5 lines in and 5 out, and the three diffs are byte-identical (same md5). The upstream `CAMEF/` tree is identical across 49d1f55, bd54bbf and 4bada28, identical across 2367fe9, ceea3dc and 5f74f68, and 49d1f55 does not change `CAMEF/` relative to upstream `bd31b0c`. So README, shuffled and 30-epoch runs of an arm ran the same model code.

What the text-removed patch does, in my words. In `predict_batch_contrastive` (used by both training and evaluation) it comments out the full-model line that passes the concatenated [text embedding, series embedding] pair through `fuse_project`, and uncomments the authors' labeled "Ablation (No Textual Modality)" line, so GPT-2 receives the series embedding (MOMENT embedding through `embed_project` plus the `residual_project` MLP of the raw window) alone. In `train` it replaces `combined_loss = mse_loss + mae_loss + contrastive_loss` with the authors' labeled ablation line `mse_loss + mae_loss`. The contrastive term is still computed and RoBERTa still encodes every text, but neither reaches the forecast or the gradient, so `fuse_project` and `bert_linear` receive no gradient. The patch only switches the two pairs of lines the authors themselves labeled.

The `notextcl` tree (`ffca271` against `49d1f55`) makes only the forward-pass change and keeps the loss with the contrastive term. That term pulls the series embedding toward the `bert_linear` embeddings of the example's own sentence reports and away from other-type negatives, so in this variant the text still shapes the series path during training, though it never enters the forecast.

Against the paper: I had no access to the paper (no network). SPEC section 7 item F says Table 3 marks the text-removed row as keeping causal and feature fusion. Neither variant keeps feature fusion, since `fuse_project` is bypassed in both. The primary patch matches the authors' own commented ablation in the code, not the literal table flags. The `notextcl` variant is closer to the table flags (it keeps the contrastive term) but still has no fusion. This is how SPEC item F describes them, and the code agrees.

### Item 5. README split

Found: all 33 README-protocol training exports hold exactly the ids of `e{L}_full_zip` (zip runs) or `e35_full_sorted` (sorted runs), in the same order, with identical targets, inputs and scaler. The 30-epoch runs have no export yet, so for them item 5 cannot be checked.

### Item 6. Shuffled split

What I did and found
- For every horizon and seed the test ids of the full arm, the text-removed arm, `e{L}_full_zip_shuf_s{seed}` and `shuffled_splits.json` are the same list in the same order.
- In the JSON, train, test and validation are disjoint and their union is exactly the 1527 (35, 70) or 1526 (140) examples of the README split. Sizes are 916, 305, 306 (915, 305, 306 at 140), which are upstream's `int(0.6 n)` and `int(0.8 n)` borders. The three seeds give different test sets (pairwise overlaps 56, 63, 64 at 35 and 70, and 51, 63, 62 at 140, close to the 61 expected by chance).
- Scaler: from `SP500.csv` I rebuilt each train example's window (row index by upstream's `b_search` on `date + 083000`, input rows i-L+1 to i, target rows i+1 to i+L), stacked inputs and targets, and took column means and population standard deviations. Against `scaler_mean` and `scaler_scale` of all three runs per seed the largest absolute difference is 8.7e-11 on values near 2400, so the JSON's train membership is what training used. The README exports' scaler matches the README train ids the same way (largest 7.2e-11).
- Rebuild from the seed: done, with my own code, and it reproduces the JSON exactly for all nine horizon and seed splits (train, test and validation lists in order). The pieces: the event list in zip order with upstream's date filter and window filter, `random.seed(seed)`, then one `random.shuffle` of a five-element list for every in-range event (1527 calls, the draws that upstream's `negative_event_based_on_type` makes before the data shuffle, since every other event type always has files near the date), then `random.shuffle` of the example list and the positional 60/20/20 split. I got the same result with Python 3.14's `random.shuffle` and with my own Fisher-Yates over `getrandbits`, so the result does not depend on the Python version.
- Extra check: for every export (all 111) the raw input and target windows equal the CSV rows exactly, and `target_scaled` equals the raw target transformed with the saved scaler.

Note: at 35 and 70 bars the shuffled splits are identical for each seed (same 1527 events, same seed, same random draws). See item 13.

### Item 7. Date overlap

Found: the counts (43, 40, 52 at 35 and 70 bars, 46, 47, 45 at 140), both arms' means, the relative differences, the date-grouped z, the share where full is better and the repeat-last-bar values all match the lead (table 1c). The 35 and 70 bar counts are equal because the splits are equal.

### Item 8. Text permutation

Found, for all 36 `p` and `x` runs: ids, targets and inputs equal the factual run's, `text_ids` differs from `ids` for every example, `text_ids` is a permutation of the test ids, `event_type` equals the type in each id's path, and for the `type` scheme every replacement text has the example's own type (share 1.000). Under the `all` scheme 21 to 36 percent of replacements happen to have the same type. The `checkpoint_sha256` in each permutation meta equals that of the factual export it is compared with, and `text_perm` and `perm_seed` match the run name. The changes in MSE, the paired z, the share worse and the shift ratio match (table 1d).

From the export code (`eventtslm_repro/export_eval.py` at bd54bbf, read with git show) only the summary file path is swapped. The sentence reports and negatives stay the example's own, but in `predict_batch_contrastive` those enter only the contrastive term. The forecast reads only the summary text, so the swap changes every text the forecast sees.

### Item 9. Membership and random draws

Found: all 33 rows of the by-split table match (table 1e). The draws are in table 1f. Differences from the lead are Monte Carlo error: at most 3.7e-6 on a mean (140 bars), 0.005 on a share, all inside the range of my four generator seeds.

### Item 10. Upstream history

Confirmed with `git show` and `git ls-tree`. At `21ab5f4` ("Add model folder", 2025-08-08, the commit that adds `CAMEF/data/dataloader.py`, `CAMEF/model/CAMEF.py`, `CAMEF/test.py`, `CAMEF/train.py`) both `train.py` and `test.py` pass `shuffle = True` at line 40, and no file of the four contains `seed`. `dataloader.py` runs `random.shuffle(self.data)` (line 141) before computing the 60/20/20 borders, and the middle block is test. At `bd31b0c` both scripts have `--shuffle` as `store_true` (off by default), the loader default is `shuffle=False`, and the README training command (`python train.py --moment-model ... --epochs 10 --output-path ...`) does not pass `--shuffle`. The README does not mention shuffling at all.

### Item 11. Determinism

Found: the six 30-epoch logs had printed 14, 14 and 15 epochs (full arm, seeds 0, 1, 2) and 13, 13 and 13 (text removed). For each, the validation and test MSE of epochs 1 to 10 are exactly equal (float equality of the printed values) to the 10-epoch run of the same arm and seed (`t35_full_zip_s1_stage1_r2` for full seed 1). The cancelled first attempt `t35_full_zip_s1_stage1` (job 2190649) was cancelled during epoch 1 at 02:33 before any validation or test line was printed, so the rerun was not chosen after seeing a score.

### Item 12. The lead's readings

K1. Supported, with one overstated bound. The full arm is 6.49 to 34.5 times the paper's Table 2 value and the text-removed arm 3.74 to 14.9 times the Table 3 value. Against repeat-last-bar the 18 runs are 10.7 to 63.0 times above, not 11 to 63: `t140_notext_zip_s1_stage1` is 10.69 and `t140_notext_zip_s0_stage1` 10.93. The sign pattern (text removed ahead in seeds 0 and 1, full ahead in seed 2, at every horizon) holds on point estimates, but three of the nine cells are within two standard errors (z by date +1.82 at 35 seed 1, -1.08 at 35 seed 2, +1.73 at 140 seed 0).

K2. Supported. Public MOMENT: +198.3, +473.3, +53.8 percent (one seed). Sorted order: +179.0, +35.9, +66.9 percent. Table-flag variant: 0.00532 to 0.01410.

K3. Supported. Shuffled runs 0.000454 to 0.002778, README runs of K1 0.00521 to 0.02237. Full arm 0.93 to 2.87 times the paper value. Text-removed arm 0.75 to 1.86 times at 35 and 140 bars and 0.167 to 0.254 times at 70 bars. "Same code" is confirmed by git (item 4).

K4. Supported as computed, with two notes. The numbers, the A6 labels and the counts (full ahead in 4 of 9 on the batch-mean aggregate, beyond two standard errors ahead in 2 and behind in 4) are right. First, the 70-bar "contradicts" rests on seed 1 at +0.7 percent with z -0.15 and the opposite sign on the plain mean, which the lead itself discloses. Second, the nine horizon and seed pairs are not nine independent splits: at 35 and 70 bars each seed uses the identical train, validation and test sets (item 6), so the "2 ahead and 4 behind" tally counts each of those test sets twice.

K5. Supported. 0.0034 is 5.98, 4.47 and 3.94 times the shuffled text-removed arm and 1/4.09, 1/4.22 and 1/3.74 of the README text-removed arm.

K6. Supported. 40 to 52 overlapping examples (45 to 47 at 140). Same sign on both parts in 7 of 9, different in 70 seed 1 and 140 seed 1. None of the three horizons is determined on the not-in-train part by the A6 rule. The 35 and 70 bar counts are identical because the splits are identical.

K7. Supported. Over the 18 evaluations: -9.59 to +5.77 percent, z -1.78 to +1.83, 44.9 to 53.8 percent worse, 9 negative and 9 positive. Shift ratio 0.138 to 0.259, 0.076 to 0.164 and 0.016 to 0.077 by horizon (lead's batch-mean definition). The "3.7 to 25 times" holds when each pair's gap is set against the larger of its two schemes' changes (3.74, 20.3, 15.1, 12.8, 6.55, 7.37, 25.1). Set against each scheme's change separately the range is 3.7 to 170, so the claim is the conservative reading. In the level pairs the wrong-text change exceeds the arm gap at 70 seed 1 (gap 5.4e-6 against changes 1.6e-5 and 3.1e-5) and is comparable at 140 seed 1 (gap 5.9e-5 against 4.6e-5 and 1.0e-5).

K8. Supported. No run of the 111 has a batch mean below its repeat-last-bar batch mean. The closest is `x35_all_zip_shuf_s1` at 1.30 times, and among factual runs `t35_full_zip_s1_stage1_shuf` at 1.32 times.

K9. Supported. Test MSE over epochs 7 to 10: 0.000480 to 0.000988, 0.000887 to 0.002106 and 0.001212 to 0.003183. These ranges are as large as the arm gaps on the same splits (for example 35 bars seed 2: within-run span 0.00051 against an arm gap of 0.00039).

K10. First bullet supported only as a weaker statement. The three ratios (1.325, 1.487, 1.432) are right, and on that pre-declared ratio-of-means statistic the train-against-test difference is not clear: relabeling train and test examples at random gives a gap at least as large as the observed +0.16 in 18 percent of 5000 relabelings at 35 bars (+0.31 and 9 percent at 70, -0.02 at 140). But the median per-example ratio is lower on train than on test at every horizon (2.34 against 3.40, 2.62 against 3.63, 2.15 against 2.68), and within GDP, the only type on both sides of the boundary, the train median is lower at every horizon (2.88 against 4.14, 3.52 against 4.21, 1.71 against 3.10), with a relabeling p of 0.20, 0.22 and 0.002. The pooled medians are confounded by type composition, and CPI shows a similar test-against-validation spread (1.91 against 2.94 at 35), so this is not proof of a held-out gap either. What the evidence supports is "no clear gap on the ratio of means", not "no train-against-test gap of the kind a held-out test set would show". Second bullet supported within Monte Carlo error (table 1f).

K11. Supported (item 10).

K12. Supported for epochs 1 to 10 in all six 30-epoch runs (item 11). The comparison covers 10 epochs because the logs had reached 13 to 15.

K13. Supported. 51 of 51, difference exactly 0.0 (item 3).

K14. Supported. -6.68 to +3.99 percent at 35 bars, -1.11 to +6.14 at 70, +4.69 to +8.44 at 140.

K15. Arithmetic and identity confirmed: in all 18 rows ids and targets are identical on both sides, and all values match (table 1g). README: the released checkpoint is 86.3 to 95.7 percent below the retrained text-removed arm. Shuffled: below in 8 of 9 (above only at 70 seed 0, +10.0 percent, z +0.79), beyond two standard errors by date in 5 (35 seeds 1 and 2, 70 seed 2, 140 seeds 0 and 2), with 140 seed 0 marginal at -2.02.
On the caveat: the evidence supports it, and supports a stronger version of its first half. On the same examples the released checkpoint is also far ahead of our own retrained full arm, which reads the text: 87.6 to 97.2 percent below it under the README protocol in all nine pairs, and under the shuffled split below it in 7 of 9 pairs (-4.2 to -66.4 percent, beyond two standard errors by date in 5) and above it in 2 (+6.8 and +1.5 percent, z +0.82 and +0.27). So most of the K15 margin separates the released checkpoint from any 10-epoch retrain of this code, whether or not that retrain reads the text, and K15 cannot be read as a text effect. The second half, that the released train set most likely contained most of these test examples, is an inference the files do not establish. K11 shows the original scripts drew an unseeded random split, so under the lead's hypothesis about 60 percent of any of our test sets would be in that train set by chance. K10's ratio of means is consistent with that, but the median check under K10 gives mild evidence the other way. I would keep it labeled as the leading hypothesis, not as a finding.

### Item 13. Other observations

1. The 35 and 70 bar shuffled splits are identical for each seed. Each seed's 35 and 70 bar pairs are trained and tested on the same events, so cross-horizon tallies (K4) are not independent replications.
2. Upstream `train` calls `model.train()` once before the epoch loop, and `test` sets `model.eval()` after every epoch, with no return to train mode. From epoch 2 on every retrained run (both arms, every protocol) trains with dropout off. This is upstream's code, used unchanged, and it applies to both arms equally. I report it because it bears on how the released recipe behaves, not as a defect of the reproduction.
3. Sharing a seed does not make the two arms a matched pair in training. They have different forward paths and losses from the first step, so seed s of one arm and seed s of the other are separate training runs that happen to see the same split. The paired z in sections 2 and 3 measures differences on the same test examples. It does not include run-to-run training variance, which K9 shows is as large as the arm gaps. A z beyond 2 for one seed is therefore not evidence of a difference between the arms in general.
4. `meta.json` of the `m` exports records `perm_seed: 0` with `text_perm: null`. That is a default and has no effect. Their `text_ids` equal `ids`.

## 3. What I could not check, and why

- The paper itself (no network). Paper values (Table 2: 0.00048860, 0.00064780, 0.0010756, Table 3: 0.00074, 0.00340, 0.00120) are taken from the lead's file and SPEC. My reading of item F rests on SPEC's description of Table 3's flags.
- The checkpoints and the cluster's code trees. I can confirm that each log names a commit whose `CAMEF/` tree is as described, that each export's meta names the run's own `best_model.pth`, and that each export's MSE equals its log at the best epoch to the last bit. I cannot confirm directly that the cluster ran exactly that commit or that the logs are unedited, beyond this internal consistency.
- The content of the stage-1 MOMENT weights (`moment_stage1.pt`). Only the `MOMENT_INIT` line is checkable.
- Items 1, 2, 3 and 5 for the six 30-epoch runs, which have no export and unfinished logs. As the brief says, only item 11 applies to them, and it passes.
