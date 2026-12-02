# CAMEF reproduction: data exposure

What each worker has seen of the CAMEF benchmark, and when. The benchmark is the authors' public release, so no EventTSLM one-read guard applies. The rule that does apply: `SPEC.md` is written before any test score of ours is inspected, and no configuration is chosen from a score.

No EventTSLM data is used anywhere in this reproduction. `fresh_confirmation` and every reserved panel are unread.

| time (local) | who | what was seen | scores seen |
|---|---|---|---|
| 2026-11-23 19:37 | lead, via web-fetch subagent | arXiv 2502.04592v2 text and Tables 1 to 4 (paper numbers) | paper numbers only |
| 2026-11-23 19:41 | lead | upstream code at bd31b0c, README, `moment.yml` | none |
| 2026-11-23 19:43 | lead | Drive checkpoint folder listing (names, sizes, hashes, dates) | none |
| 2026-11-23 19:46 | lead | repo sample `dataset_sample/Time-Series/SP500.csv`: row count, date range, bars per day | none |
| 2026-11-23 19:55 | lead | `dataset.zip` listing: structure, entry order, modification times | none |
| 2026-11-23 19:57 | lead | split membership under zip and sorted order from a replica of the loader logic (counts by type, shared windows, date ranges). One GDP summary text and its sentiment report read for the hand trace | none |
| 2026-11-23 20:07 | lead | checkpoint tokenizer files and backbone config files | none |
| 2026-11-23 20:50 to 20:57 | lead | score-free checks: upstream `event_set` output under both orders (membership, windows, scaler mean and scale), checkpoint tensors against public weights, checkpoint pairs | none |
| 2026-11-23 21:03 | lead | smoke job on the first 20 train examples of the released 35-bar checkpoint (hook equality check) | a train-subset MSE, labeled smoke, not a result |
| 2026-11-23 21:08 to 21:10 | lead | first test scores, after SPEC v1 and amendments A1 to A3: released checkpoints at 35, 70 and 140 bars under zip and sorted order (README command stdout) | test MSE and MAE of the released full model |
| 2026-11-23 21:10 | lead | PyPI release dates and source diff of momentfm 0.1.1 against 0.1.4, looked at after the first scores to explain a 2 to 3 percent gap to the paper. No code or configuration was changed as a result | none |
| 2026-11-23 21:20 to 21:32 | lead | saved per-example outputs of the six released-checkpoint evaluations: recomputed aggregates, repeat-last-bar scores, error by event type, shared-window and same-window-pair diagnostics | test MSE and MAE of the released full model, and labeled diagnostics from the same outputs |
| 2026-11-23 21:15 to 21:28 | verifier-1 | the same six exports, the split, the scaler and the lead numbers file, for the independent verification | the same released-checkpoint test scores |
| 2026-11-23 21:46 | lead | released checkpoints under transformers 4.33.3 (three evaluations, declared in A1) | test MSE and MAE, identical to the primary environment |
| 2026-11-23 21:30 to 22:59 | lead | training logs of the running jobs, read for health and convergence. Upstream prints validation and test MSE after every epoch | partial test MSE of the retrained arms at epochs 1 to 6 of 10. One job was cancelled and resubmitted at 21:33 for a throttled GPU (44 s per step), not for its score. Amendment A4 was written after this read and before any retrained arm finished |
| 2026-11-23 23:17 | lead | permutation diagnostic, released 35-bar checkpoint: six evaluations of the test examples with swapped texts (declared in A4 before the run) | test MSE of the released model under permuted texts |
| 2026-11-23 23:28 | lead | released 35-bar checkpoint on the train and validation splits of the zip order (declared in A4 before the run) | train and validation MSE of the released model, no new test score |
| 2026-11-23 23:30 | lead | upstream git history: `train.py`, `test.py` and `dataloader.py` at commit 21ab5f4, and the diff of the model file to the pinned commit | none |
| 2026-11-23 23:31 | lead | resampling of the three released 35-bar exports into random 20 percent draws (CPU, no model run) | a spread of released-model MSE over random draws, labeled diagnostic |
| 2026-11-24 00:01 | lead | released 35-bar checkpoint on three seeded shuffled test sets, and released 70 and 140 bar checkpoints on the train and validation splits (declared in A5 before the run) | reference test MSE of the released model on shuffled draws, train and validation MSE at 70 and 140 bars |
| 2026-11-24 00:02 to 00:52 | lead | training logs of the README-protocol and shuffled-split runs, read for progress | partial test MSE per epoch of the retrained arms |
| 2026-11-24 00:53 | lead | first finished README-protocol arms: exports and pair table for 35 bars (seeds 0 and 2 complete), partial 70 and 140 bar rows | test MSE of retrained full and text-removed arms |
| 2026-11-24 02:08 | lead | all 33 README-protocol runs: exports, pair table at 35, 70 and 140 bars, variants | test MSE of every retrained README-protocol arm |
| 2026-11-24 02:08 | lead | training logs of the six 35-bar shuffled runs at epochs 7 to 8, and of the six 30-epoch runs at epoch 3 | partial per-epoch test MSE. The condition of A5 for the 70 and 140 bar shuffled pairs was judged on this read (D22) |
| 2026-11-24 02:14 | lead | nothing new. SPEC amendment A6 written: reading rule for the shuffled pairs, date-overlap breakdown, wrong-text check on our own checkpoints | none beyond the partial read above |
| 2026-11-24 02:32 | lead | released 70 and 140 bar checkpoints on the six shuffled test sets (declared in A5), and the rebuilt shuffled splits (ids only) | reference test MSE of the released model on shuffled draws |
| 2026-11-24 03:07 | lead | the six finished 35-bar shuffled runs: exports, pair table, per-epoch test MSE of all 10 epochs, date-overlap breakdown | test MSE of both arms under the shuffled split, by seed and by overlap part |
| 2026-11-24 03:14 | lead | wrong-text check on our three 35-bar shuffled full checkpoints (declared in A6 addition 7 before the run): six evaluations with permuted test texts | test MSE of our retrained full model under permuted texts |
| 2026-11-24 05:50 | lead | the twelve finished 70 and 140 bar shuffled runs: exports, pair table, per-epoch test MSE of all 10 epochs, date-overlap breakdown. Their wrong-text checks were submitted at 05:49, before this read | test MSE of both arms under the shuffled split at 70 and 140 bars, by seed and by overlap part |
| 2026-11-24 05:55 | lead | training logs of the six 30-epoch runs at epochs 13 to 15, read to compare epochs 1 to 10 with the 10-epoch runs | partial per-epoch test MSE of the 30-epoch runs (0.0034 to 0.0175 at the last printed epoch) |
| 2026-11-24 05:57 | lead | wrong-text check on our six 70 and 140 bar shuffled full checkpoints (declared in A6 addition 7, submitted before the pair scores were read): twelve evaluations with permuted test texts | test MSE of our retrained full models under permuted texts |
| 2026-11-24 06:02 | lead | the declared paper-style comparison (released full checkpoint against retrained text-removed arm) computed from exports already read | no new test score, a new comparison of existing ones |
| 2026-11-24 06:12 | lead | the second verifier's report, including statistics the lead had not computed (median per-example ratios by split, relabeling tests, released checkpoint against our full arm) | no new test score, new statistics of existing exports |
| 2026-11-24 06:15 | lead | nothing new. SPEC amendment A7 written and 24 own-split export jobs submitted (2207949 to 2207972) | none yet |
| 2026-11-24 06:39 | lead | the 24 own-split exports of SPEC A7 addition 8: README-protocol checkpoints on their train split, shuffled full checkpoints on their own train and validation splits | train and validation MSE of retrained checkpoints. No new test score |
| 2026-11-24 12:00 | lead | the final exports and training logs of the six 30-epoch runs at 35 bars (jobs 2199176 to 2199181), read through `pair_table.py` and `summary.json` | test MSE of six retrained checkpoints on the README test split, per epoch and at the selected epoch. Declared in SPEC A4 before the runs started |
| 2026-11-24 12:05 | lead | nothing new. SPEC amendment A8 written with those scores in view, then wave 11 submitted at 12:06 (jobs 2218913 to 2218938 without 2218935) | none yet |
| 2026-11-24 12:20 | lead | the six wrong-text exports of SPEC A8 addition 10 (30-epoch full checkpoints, README test split, permuted texts) and the weight-drift log of CPU job 2218938 | test MSE of three retrained checkpoints under permuted texts. No new factual test score. The drift check involves no forecast |
| 2026-11-24 12:28 | lead | the six own-train exports of SPEC A8 addition 11 (30-epoch checkpoints on the README train split) | train MSE of retrained checkpoints. No new test score |
| 2026-11-24 19:34 | lead | training-loss lines and epoch counters of the twelve running 30-epoch runs at 70 and 140 bars (one remote grep, to estimate when they end) | none. No validation or test value was printed |
| 2026-11-24 22:54 | lead | the final exports and training logs of the twelve 30-epoch runs at 70 and 140 bars (jobs 2218913 to 2218924) and the twelve wrong-text exports on their full checkpoints (jobs 2237610 to 2237631), read through `pair_table.py`, `perm_table.py` and `summary.json` | test MSE of twelve retrained checkpoints on the README test split, per epoch and at the selected epoch, and of six of them under permuted texts. All declared in SPEC A8 before the runs started, with the readings fixed there |
