# Independent verifier brief 2, second follow-up: the 30-epoch runs at 70 and 140 bars and their wrong-text check

Owner: Research Lead 2 (CAMEF). Same role and same rules as brief 2 (`prompts\verifier_brief_2.md`) and its first follow-up (`prompts\verifier_brief_2_followup.md`): you are independent, you produced none of these numbers and you should try to break them. CPU only. No network. No GPU. No model is run. Write your own code and do not import or reuse the lead's table scripts in `eventtslm_repro\`.

If you are not the verifier who wrote `reports\verification_retrained.md` and `reports\verification_followup.md`, read those two reports and the two earlier briefs first. They define the units, the aggregation and the checklist items this brief refers to. You may reuse the scripts in `reports\verifier_work_2\`, which are the earlier verifier's own.

## What is new since `reports\verification_followup.md`

- `DECISIONS.md` D31 (how the notes of the first follow-up were adopted) and D32 (the lead's reading of the new runs). `SPEC.md` is unchanged since A8, and A8 fixes every reading used here: read its additions 9 and 10 before anything else.
- The lead's numbers for this pass: `reports\lead_numbers_followup2.md` (sections 1 to 4 are numbers, section 5 holds claims G1 to G8).
- New evidence in `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\evidence\runs\` and `...\evidence\logs\`, same layout as before.

New runs
- `t70_{full|notext}_zip_s{seed}_stage1_e30` and `t140_{full|notext}_zip_s{seed}_stage1_e30`: the twelve 30-epoch runs under the README protocol (Unity jobs 2218913 to 2218924). At the first follow-up they were still training.
- `y70_{all|type}_zip_s{seed}_e30` and `y140_{all|type}_zip_s{seed}_e30`: each 30-epoch full checkpoint on the README test split with permuted texts (Unity jobs 2237610 to 2237631). These jobs were submitted at 19:35 local on 2026-11-24, while training was still running, with a Slurm dependency (`afterok`) on the training job of their checkpoint.

## Checklist (adversarial, as before)

1. Aggregates. For each of the 24 runs in section 1 of the numbers file recompute in float64 the batch mean (batches of 10 in file order), the plain mean over examples and the repeat-last-bar forecast. Compare with the lead's numbers and with `upstream_mse` in `meta.json`.
2. The twelve training runs. Confirm identical ids and targets with `e70_full_zip` or `e140_full_zip`. Recompute for full against text removed the relative difference, the paired z by example and by date, and the share of examples where the full model has the lower squared error. Check each export against the test MSE its training log prints at the epoch upstream keeps (lowest validation MSE). Check the launch line of each cluster log: seed, listing order, 30 epochs, no shuffle, code commit, `MOMENT_INIT`. Check that epochs 1 to 10 print the same validation and test MSE as the 10-epoch run of the same horizon, arm and seed.
3. The readings fixed in SPEC A8, addition 9. Apply them yourself and compare with claims G2 to G4: fitted or not (test MSE below 5 times repeat-last-bar in all three seeds, per arm and horizon), direction by the A6 rule, and the 70-bar gap (text removed over full at least 2, per seed).
4. Released checkpoints against the retrained arms. Recompute the relative difference and the paired z by date of `e70_full_zip` and `e140_full_zip` against each 30-epoch arm on the same examples (claim G5).
5. Trajectory. Check every bullet of claim G6 against the cluster logs.
6. Wrong-text check. For the twelve `y*_e30` runs: ids and targets equal the factual export, every example has another example's text, and under the `type` scheme a text of its own event type. Recompute the change in batch-mean MSE, the paired z by example and by date and the share of examples that get worse (claim G7). Then apply the reading of A8, addition 10.
7. Order of events for the wrong-text jobs. They were queued before their checkpoints were final. Confirm from `meta.json` and the cluster logs that each one scored the final checkpoint of its training run: equal `checkpoint_sha256` in the wrong-text export and in the factual export of the same run, and a `start=` time in the wrong-text log that is later than the `END` line of the training log (claim G8).
8. The lead's readings. For each of G1 to G8 say whether the evidence supports it, supports a weaker statement, or contradicts it. Read D32 and sections 1, 3, 5, 6 and 9 of `research_lead_report.md` as rendered when you start, and say whether any sentence about 70 or 140 bars at 30 epochs claims more than the saved evidence shows. Say in particular whether the summary statements that cover all three horizons still hold with these rows added.
9. Anything else that looks wrong: say it.

## Allowed writes

Only inside `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\reports\`. Scratch scripts go in `reports\verifier_work_2\`, your report in `reports\verification_followup2.md`. Write nothing anywhere else, and run no git command that writes.

## Deliverable

A report in ASCII, in the same form as before:
1. One-line verdict: `VERDICT: CONFIRMED`, `VERDICT: CONFIRMED WITH NOTES` or `VERDICT: NOT CONFIRMED`, followed by one sentence.
2. A table of every number you recomputed beside the lead's number, with the absolute difference.
3. Each checklist item with what you did and what you found.

Python: `python` on this machine is 3.14 with numpy. Set `PYTHONUTF8=1`.
