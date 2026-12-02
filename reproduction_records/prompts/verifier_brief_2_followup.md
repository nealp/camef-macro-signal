# Independent verifier brief 2, follow-up: own-split exports, the 30-epoch runs at 35 bars and the checks on their checkpoints

Owner: Research Lead 2 (CAMEF). Same role and same rules as brief 2 (`prompts\verifier_brief_2.md`): you are independent, you produced none of these numbers and you should try to break them. CPU only. No network. No GPU. No model is run. Write your own code and do not import or reuse the lead's table scripts.

## What is new since your report `reports\verification_retrained.md`

- `SPEC.md` amendments A7 and A8, and `DECISIONS.md` D27 to D30. Read these first. D27 records how your notes were adopted.
- The lead's numbers for this follow-up: `reports\lead_numbers_followup.md` (sections 1 to 5 are numbers, section 6 holds claims F1 to F11).
- New evidence in `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\evidence\runs\` and `...\evidence\logs\`, same layout as before.
- The lead's table scripts changed at commit `cb7db62` on `repro/camef`. They are still off limits to you.

New run names
- `r35_{full|notext}_train_zip_s{seed}`: the 10-epoch README checkpoint of that arm and seed, exported on the README train split (916 examples). With the tail `_e30`: the 30-epoch checkpoint.
- `s{L}_full_{train|vali}_zip_shuf_s{seed}`: the shuffled full checkpoint of that horizon and seed on its own train or validation split.
- `t35_{full|notext}_zip_s{seed}_stage1_e30`: the six 30-epoch runs at 35 bars. They are finished now and have exports.
- `y35_{all|type}_zip_s{seed}_e30`: the 30-epoch full checkpoint of that seed on the README test split with permuted texts.
- `t70_*_e30` and `t140_*_e30`: twelve 30-epoch runs that are still training. Their logs are partial and they have no export. No claim concerns them. Do not treat them as a defect. A second short follow-up will cover them.

Event type codes are the folder numbers of the release. GDP is type `3`.

## Checklist (adversarial, as before)

1. Aggregates. For every run in section 1 of the numbers file recompute in float64 the batch mean (batches of 10 in file order), the plain mean over examples and the repeat-last-bar forecast. Compare with the lead's numbers and with `upstream_mse` in `meta.json`.
2. Own-split exports. Recompute every row of the three tables in section 2: ratio of means and median per-example ratio of model squared error to repeat-last-bar squared error, for all events and for GDP alone. Confirm that each `r35_*` export holds exactly the ids of `m35_train_zip` in the same order, that each `s*` export holds that seed's train or validation ids from `shuffled_splits.json`, that the three exports of one shuffled model are disjoint and cover every example once, and that the scaler stored in each own-split export equals the scaler in the same checkpoint's test export.
3. The A7 rules. Apply the thresholds written in SPEC A7 yourself and say whether readings F1 to F3 follow from them.
4. The six 30-epoch runs at 35 bars. Apply items 2, 3, 4, 5 and 11 of your original checklist to them: identical ids and targets with `e35_full_zip`, relative difference and paired z by example and by date for full against text removed, export against the training log at the epoch upstream keeps, the launch line of each cluster log (seed, listing order, 30 epochs, no shuffle, code commit, `MOMENT_INIT`), and equality of epochs 1 to 10 with the 10-epoch run of the same arm and seed.
5. Released checkpoint against the retrained arms. Recompute F4's last bullet and F6: relative difference and paired z by date of the released checkpoint against each 30-epoch arm, and against the shuffled full arm of every horizon and seed.
6. Trajectory. Check every bullet of F5 against the cluster logs.
7. Wrong-text check. Apply item 8 of your original checklist to the six `y35_*_e30` runs and recompute F9, with the paired z by example and by date. Check the last bullet of F9 over all permutation runs you can find.
8. Own-train export of the 30-epoch checkpoints. Recompute F8 and confirm from `meta.json` that each export used the checkpoint of the matching 30-epoch run.
9. Weight drift. The checkpoints are not on this machine, so only check section 5 and F10 against `logs\slurm-drift_final-2218938.out`, and say what the statistic can and cannot carry.
10. Order of events. From `SPEC.md`, `JOBS.md` and the `start=` field of the cluster logs confirm or refute F11: A8 was written before any wave 11 run started. Read A4's condition for extending the 30 epochs to 70 and 140 bars and say whether the lead's judgment in A8, and the way it is disclosed, is sound.
11. The lead's readings. For each of F1 to F11 say whether the evidence supports it, supports a weaker statement, or contradicts it. Then read the section "Where the localization stands" in D30 and say whether "the evidence leans to candidate A" is supported, overstated or wrong, and whether anything in D29 or D30 claims more than the saved evidence shows.
12. Anything else that looks wrong: say it.

## Allowed writes

Only inside `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\reports\`. Scratch scripts go in `reports\verifier_work_2\`, your report in `reports\verification_followup.md`. Write nothing anywhere else, and run no git command that writes.

## Deliverable

A report in ASCII, in the same form as before:
1. One-line verdict: `VERDICT: CONFIRMED`, `VERDICT: CONFIRMED WITH NOTES` or `VERDICT: NOT CONFIRMED`, followed by one sentence.
2. A table of every number you recomputed beside the lead's number, with the absolute difference.
3. Each checklist item with what you did and what you found.

Python: `python` on this machine is 3.14 with numpy. Set `PYTHONUTF8=1`.
