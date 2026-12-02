# Verification 2, follow-up: own-split exports, the 30-epoch runs at 35 bars and the checks on their checkpoints

VERDICT: CONFIRMED WITH NOTES. Every number in `lead_numbers_followup.md` recomputes from the saved exports, logs and raw files with my own code ({{NCELLS}} compared cells, {{NMISMATCH}} mismatches at printed precision), and F1 to F6, F8, F9 and F11 hold, but the inference of F7 and the statement in D30 that "the evidence leans to candidate A" claim more than the evidence shows, and F10's reading and one sentence of D30 need narrowing.

Verifier: the same independent subagent as `verification_retrained.md`. CPU only, no network, no GPU, no model run. Date 2026-11-24.
Scripts: `reports/verifier_work_2/fu.py` (all recomputations, my own code, sharing only my own `common.py`), `fu_report.py` (assembles this file). None of the lead's table scripts was read or imported, including the versions at `cb7db62`.

Definitions are as in my earlier report: per-example squared error over 4 channels and L steps in float64, batch mean over consecutive batches of 10 in file order, repeat-last-bar from the last input bar, paired z by example, and the cluster-robust paired z grouped by announcement date. Where the lead uses plain means (section 2), I use plain means. GDP is event type 3.

## 1. Recomputed numbers beside the lead's

### 1a. New runs with an export (lead's section 1)

The lead printed these at full precision, so differences are float summation noise. The last three columns compare my own parse of the cluster log with the lead's.

{{T1}}

### 1b. Own-split exports, README checkpoints at 35 bars (section 2, first table)

For derived tables the lead printed rounded values. I give mine at the same digits and the largest difference in units of the last printed digit (0.5 or less is exact agreement after rounding).

{{T2a}}

### 1c. Shuffled full checkpoints on their own splits (section 2, second table)

{{T2b}}

### 1d. The same examples regrouped by the README split (section 2, third table)

For each shuffled model I pooled its own train, test and validation exports and selected the README train ids (`m{L}_train_zip`) and README test ids (`e{L}_full_zip`). For the released checkpoint I used `m{L}_train_zip` and `e{L}_full_zip`.

{{T2c}}

### 1e. Pair tables with the new released-against-arm columns (section 3)

{{T3}}

### 1f. Wrong-text check on the 30-epoch full checkpoints (section 4)

{{T4}}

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
