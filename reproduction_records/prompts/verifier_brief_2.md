# Independent verifier brief 2: CAMEF reproduction, retrained arms and diagnostics

Owner: Research Lead 2 (CAMEF). You are an independent verifier. You produced none of the numbers below and you should try to break them. CPU only. No network. No GPU. No model is run.

## What is being verified

A reproduction of arXiv 2502.04592v2 (CAMEF), Table 3, S&P 500 columns: the full model against the same model with the announcement text removed, at 35, 70 and 140 five-minute bars. The lead retrained both arms on a university cluster under two protocols and saved, for every run, the forecasts and targets of every test example. The lead also ran labeled diagnostics on the authors' released checkpoints and on the retrained ones. Your job is to recompute every reported number from the saved files with your own code, to check that each comparison is on identical examples and targets, and to check the lead's claims about what the runs were.

Protocol names the lead uses
- "README protocol": upstream's README training command, split by position in the event listing (zip order), no shuffle, 10 epochs.
- "30 epochs": the same with 30 epochs, a labeled extension.
- "shuffled split" or "original-script protocol": upstream's `--shuffle` flag with a fixed seed, so the events are shuffled before the 60/20/20 split. Each seed has its own test set.
- "text removed": the commented ablation path in `CAMEF/model/CAMEF.py`, enabled by a five-line patch.
- "released": the authors' published full-model checkpoint.

## Where things are (read only)

- Specification with amendments A1 to A6: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\SPEC.md`. Read the amendments A4 to A6 first.
- Decisions: `...\reproduction_coordination\camef\DECISIONS.md` (D16 to the end).
- The lead's numbers for this assignment: `...\reproduction_coordination\camef\reports\lead_numbers_retrained.md`.
- Evidence pulled from the cluster: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\evidence\runs\<run name>\eval_test\` with `pred.npz`, `meta.json`, `recomputed.json`, and for training runs `...\runs\<run name>\model\log.txt`. Cluster logs: `...\_local\evidence\logs\slurm-<run name>-<job id>.out`. The rebuilt shuffled splits: `...\_local\evidence\runs\shuffled_splits.json` (keys like `35_0` for horizon 35 and seed 0, each with `train`, `test`, `vali` lists of ids).
- Raw release as extracted: `...\reproduce_camef\_local\data\` with `series\SP500.csv`, `event\<type>\<date>.txt\...`, `zip_order.json`.
- Code: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef` is a git clone of upstream with the lead's wrappers in `eventtslm_repro\`. Branch `repro/camef` is the full arm, branch `repro/camef-notext` the text-removed arm. You may run read-only git commands there (`git log`, `git show`, `git diff`). Do not check out, commit or change anything.
- The lead's own table scripts, which you must not reuse or import: `eventtslm_repro\recompute.py`, `pair_table.py`, `perm_table.py`, `member_table.py`, `overlap_table.py`, `collect.py`. Write your own.
- Your earlier colleague's report on the released checkpoints, for context only: `...\reports\verification_released_ckpt.md`.

`pred.npz` arrays: `ids` (path of each example's summary file as the loader saw it, the announcement date is the eight digits of the folder name), `text_ids` (permutation runs only: whose text each example was given), `event_type`, `pred_scaled` (n, 4, L), `target_scaled` (n, 4, L), `seq_scaled` (n, 4, L), `target_raw`, `seq_raw`, `scaler_mean` (4), `scaler_scale` (4). Channel order is Open, High, Low, Close.

Run names: `t{L}_{full|notext|notextcl}_{zip|sorted}_s{seed}_{stage1|hf}` plus an optional tail (`_r2` a rerun of a cancelled job, `_e30` 30 epochs, `_shuf` shuffled split). `e{L}_full_zip` released checkpoint on the README test split, `e{L}_full_zip_shuf_s{seed}` released checkpoint on that seed's shuffled test set, `m{L}_{train|vali}_zip` released checkpoint on the README train or validation split, `p{L}_{all|type}_zip_s{k}` released checkpoint with test texts permuted, `x{L}_{all|type}_zip_shuf_s{seed}` the retrained shuffled full model of that seed with test texts permuted.

State of the runs: every run named in the lead's numbers file is finished and has an export, except the six 30-epoch runs (`..._e30`). Those are still training on the cluster, have no export, and their cluster logs hold only the epochs printed so far. Only checklist item 11 applies to them. Do not treat their missing exports or unfinished logs as a defect.

Python: `python` on this machine is 3.14 with numpy. Set `PYTHONUTF8=1`. Write scratch scripts only in the folder named under "Allowed writes".

## Checklist (adversarial: assume each item is wrong until you have shown otherwise)

1. Aggregates. For every run in the lead's file recompute in float64 the mean of per-batch means with batches of 10 in file order (last batch may be short) and the plain mean over all elements, for squared error. Compare with the lead's numbers and with `upstream_mse` in `meta.json`. Report every difference with its size. Recompute the repeat-last-bar forecast (each channel held at its last input value) on the same examples.
2. Identical examples. For every pair of arms the lead compares, confirm both `pred.npz` files hold the same ids in the same order and identical `target_scaled`. Recompute the relative difference, the paired z of the per-example squared-error difference, and the same z with examples grouped by announcement date. Say whether the grouping changes any reading.
3. Export against training log. For every training run parse the cluster log yourself: the per-epoch validation and test MSE lines. Find the epoch whose checkpoint upstream keeps (lowest validation MSE, first occurrence, read `CAMEF/model/CAMEF.py` `train` to confirm the rule). Compare that epoch's printed test MSE with the export's `upstream_mse`. Any mismatch voids the row. Also confirm each run finished all its epochs (the 30-epoch runs are exempt, see above).
4. What each run was. From each cluster log confirm the launch line: seed, listing order, epochs, shuffle flag, the code commit, and for `stage1` runs the `MOMENT_INIT` line (absent for `hf` runs). Confirm with read-only git that the two code trees named in the logs differ only in `CAMEF/model/CAMEF.py`, and read that diff: say in your own words what it removes from the forward pass and from the loss, and whether it matches the paper's description of the text-removed ablation (SPEC section 7, item F). Do the same for the `notextcl` tree.
5. README split. Confirm the README-protocol and 30-epoch runs score exactly the ids of `e{L}_full_zip` (zip) or `e{L}_full_sorted` (sorted), in the same order.
6. Shuffled split. For each horizon and seed confirm that the test ids of both arms, of `e{L}_full_zip_shuf_s{seed}` and of `shuffled_splits.json` are the same list. Confirm that train, test and validation in the JSON are disjoint, cover every example and have 60/20/20 sizes, and that the three seeds give different test sets. Recompute the scaler (column mean and population standard deviation of the train examples' input and target rows, from `SP500.csv`) for the JSON's train ids and compare with `scaler_mean` and `scaler_scale` in the runs' `pred.npz`. This ties the JSON's train membership to what the training process used. If you can also rebuild the shuffle from the seed with your own code, do it and say what you found. If not, say why.
7. Date overlap. For each shuffled pair recompute the breakdown into test examples whose announcement date also occurs in that seed's train split and the rest: counts, both arms' mean squared error, relative difference, repeat-last-bar.
8. Text permutation. For every `p` and `x` run confirm ids and targets equal the factual run's, `text_ids` differs from `ids` for every example, and for the `type` scheme the permuted text has the example's own event type. Recompute the change in MSE, the paired z and the share of examples that get worse.
9. Membership and random draws. Recompute the released checkpoints' MSE and the repeat-last-bar MSE on the README train, test and validation exports. Redo the random 20 percent draws with your own generator (20,000 draws) and report mean, standard deviation and the share of draws at or above the paper's value. Your figures will differ from the lead's by Monte Carlo error. Say by how much.
10. Upstream history. With read-only git confirm or refute: at upstream commit `21ab5f4` the training and test scripts set `shuffle = True` with no seed and the data loader shuffles the events before the positional split. At the pinned commit `bd31b0c` shuffling is an option that is off by default and the README command does not pass it.
11. Determinism. Confirm that the first 10 epochs of each 30-epoch run print the same validation and test MSE as the 10-epoch run with the same arm and seed.
12. The lead's readings. For each claim under "Lead's claims to check" in the numbers file say whether the saved evidence supports it, supports a weaker statement, or contradicts it. Do not judge whether the reproduction succeeded. State what the numbers show.
13. Anything else that looks wrong: say it.

## Allowed writes

Only inside `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\reports\`. Put scratch scripts in `reports\verifier_work_2\` and your report in `reports\verification_retrained.md`. Write nothing anywhere else. Do not edit, move or delete any file outside that folder. Do not run git commands that write.

## Deliverable

A report in ASCII with these parts, in this order:
1. One-line verdict: `VERDICT: CONFIRMED`, `VERDICT: CONFIRMED WITH NOTES` or `VERDICT: NOT CONFIRMED`, followed by one sentence.
2. A table of every number you recomputed beside the lead's number, with the absolute difference.
3. Each checklist item with what you did and what you found.
4. Anything you could not check, and why.

Writing rules for the report: plain ASCII, no em dashes or en dashes, no semicolons in prose, no emojis.

## Stopping condition

Stop when every checklist item has a finding or a stated reason it could not be checked. Do not start new experiments, do not run any model, and do not look for other runs than the ones listed.
