# Independent verifier brief: CAMEF reproduction

Owner: Research Lead 2 (CAMEF). You are an independent verifier. You produced none of the numbers below and you should try to break them. CPU only. No network. No GPU.

## What is being verified

A reproduction of arXiv 2502.04592v2 (CAMEF), Table 3 and Table 2, S&P 500 columns. The lead ran upstream's evaluation on a university cluster and saved, per evaluation, the model's forecasts and targets for every test example. The lead reports aggregates computed from those files. Your job is to recompute the reported aggregates yourself, from the saved files and with your own code, and to inspect one aligned example against the raw data.

## Where things are (read only)

- Specification: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\SPEC.md`. Read sections 1, 4, 5, 6 and the amendments.
- Evidence pulled from the cluster: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\evidence\runs\<run name>\eval_test\` with `pred.npz`, `meta.json` and `recomputed.json`. Cluster logs: `...\_local\evidence\logs\slurm-<run name>-<job id>.out`.
- Raw release as extracted: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\_local\data\` with `series\SP500.csv`, `event\<type>\<date>.txt\...`, `zip_order.json`, `manifest.sha256`.
- Upstream code, for reference only: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef\CAMEF\` (`data\dataloader.py`, `model\CAMEF.py`, `test.py`).
- The lead's own recompute script, which you must not reuse or import: `...\reproduce_camef\eventtslm_repro\recompute.py`. Write your own.

`pred.npz` arrays: `ids` (path of each example's summary file as the loader saw it), `event_type`, `pred_scaled` (n, 4, L), `target_scaled` (n, 4, L), `seq_scaled` (n, 4, L), `target_raw`, `seq_raw`, `scaler_mean` (4), `scaler_scale` (4). Channel order is Open, High, Low, Close. L is the horizon.

Python: `python` on this machine is 3.14 with numpy. Set `PYTHONUTF8=1`. Write scratch scripts only in the folder named under "Allowed writes".

## The runs to verify

The lead's message that comes with this brief lists the run names and the numbers the lead reports for them.

## Checklist (adversarial: assume each item is wrong until you have shown otherwise)

1. Recompute, in float64, for each run: the mean of per-batch means with batches of 10 in file order (the last batch may be short), and the plain mean over all elements, for squared error and absolute error. Compare with the lead's reported numbers and with `upstream_mse` and `upstream_mae` in `meta.json`. Report every difference with its size.
2. Check the direction of the metric and the units: errors are between `pred_scaled` and `target_scaled`. Confirm from `scaler_mean`, `scaler_scale`, `target_raw` and `target_scaled` that the scaled target is (raw - mean) / scale, per channel.
3. Check counts: number of examples, number of batches, array shapes, no NaN or infinite values, no duplicated ids, and whether duplicated numeric targets exist inside the test set.
4. Check the split: rebuild the list of test examples from the raw files yourself, following `dataloader.py` and the listing order named in the run (`zip` means the order in `zip_order.json`, `sorted` means name order). Compare ids and their order with `ids` in `pred.npz`. Say exactly how many agree.
5. Check the scaler: recompute the mean and standard deviation that `StandardScaler` would fit on the train examples' input and target rows, and compare with `scaler_mean` and `scaler_scale`.
6. Inspect one aligned example by hand, chosen by you and not the first one: find its event date, locate the origin row in `SP500.csv`, and confirm that `seq_raw` is the L rows ending at the origin and `target_raw` is the next L rows. Read the event's summary text and state what it is and when such a release is published relative to the first target bar.
7. If two runs are to be compared (for example a full model and a text-removed model), confirm that both `pred.npz` files hold the same ids in the same order and identical `target_scaled`, so the comparison is on identical examples and targets. Recompute the difference and the relative change yourself.
8. Compare with the paper's values that the lead quotes. Say whether five-decimal rounding could explain a difference. Do not judge whether a gap is acceptable. Just state it.
9. Anything else that looks wrong: say it.

## Allowed writes

Only inside `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\reports\`. Put scratch scripts in `reports\verifier_work\` and your report in the file the lead names. Write nothing anywhere else. Do not edit, move or delete any file outside that folder. Do not run git commands that write.

## Deliverable

A report in ASCII with these parts, in this order:
1. One-line verdict: `VERDICT: CONFIRMED`, `VERDICT: CONFIRMED WITH NOTES` or `VERDICT: NOT CONFIRMED`, followed by one sentence.
2. A table of every number you recomputed beside the lead's number, with the absolute difference.
3. The hand-inspected example.
4. Each checklist item with what you did and what you found.
5. Anything you could not check, and why.

Writing rules for the report: plain ASCII, no em dashes or en dashes, no semicolons in prose, no emojis.

## Stopping condition

Stop when every checklist item has a finding or a stated reason it could not be checked. Do not start new experiments, do not run any model, and do not look for other runs than the ones listed.
