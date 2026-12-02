# CAMEF reproduction: status

Research Lead 2. Updated at every change. Times are laptop local (EST, UTC-5).

## Now (2026-11-24 23:11)

- State: every declared run has finished. Nothing is running or queued on Unity, and no further run is planned. Everything is independently verified, CONFIRMED WITH NOTES in each of the four passes (D14, D27, D31, D33), and every note is adopted. The campaign is closed.
- Done: README protocol at all three horizons (33 runs), shuffled split at 35, 70 and 140 bars (18 runs) with the date-overlap breakdown, the 30-epoch extension of the README protocol at 35 bars (D29) and at 70 and 140 bars (D32, 18 runs in all), the wrong-text check on all 18 fitted full checkpoints (36 evaluations) and on the released checkpoints, the own-split exports (D28, D30), the weight-drift checks, and the independent verification with its follow-ups (D27, D31).
- Deliverables in this folder: `research_lead_report.md` and `project_pitch.md`, rendered by `finalize.py` from `report_draft.md` and `pitch_draft.md` in the session scratchpad with the values of `build_vals_final.py`. If the scratchpad is gone, edit the two files directly.
- How to check anything after a restart: `JOBS.md` has every job id (U001 to U184, all closed). In WSL from the codebase, `bash eventtslm_repro/pull_evidence.sh` refreshes the local evidence, and `python eventtslm_repro/pair_table.py _local/evidence/runs` (also `perm_table.py`, `member_table.py`, `overlap_table.py`, `own_split_table.py`) recreates every table. The retrained checkpoints exist only in the Unity workspace (337 GB, expires 2026-12-08, left for the orchestrator to release).
- Open steps: none for the lead. The CEO's open choices are in section 17 of `research_lead_report.md`: a seed study, the provenance question to the authors, and whether to keep the retrained checkpoints beyond 2026-12-08.

Answer to the CEO's question (decisions D22 to D33)
- The released README command at the published 10 epochs does not reproduce Table 3 at any horizon: both arms end 4 to 35 times above the paper, and at 35 bars both are 24 to 44 times above a repeat-last-bar forecast on their own train split.
- Two changes bring the same code to the paper's error scale. Shuffling the events before the split, as the authors' first scripts did, does it in 10 epochs at all three horizons. Running the README command for 30 epochs does it at all three horizons too. Which of the two the paper used, if either, is not recorded. The unseeded shuffle has the most direct support, because it is the default of the first commit. The other is not excluded, and the checkpoints do not separate them (D31).
- In neither setting is the full model reliably better than the text-removed model. Shuffled split: ahead in 2 of 3 seeds at 35 bars, in none at 70 bars and in 2 of 3 at 140 bars. README split at 30 epochs: +41, -4, -10 percent at 35 bars, +34, -34, +21 percent at 70 bars and -1, -3, -12 percent at 140 bars (full against text removed, seeds 0, 1, 2). By the A6 rule no cell reads "agrees with the paper's direction".
- 140 bars is the one horizon where the runs lean the paper's way: the full model is ahead in all three seeds at 30 epochs (one beyond two standard errors where the rule asks for two) and in two of three under the shuffle, 5 of 6 runs in all, which chance alone gives about one time in nine. The sixth run is 24 percent behind. The lead does not change when the model reads another announcement. Not established, not excluded (D33).
- The paper's largest gap (70 bars, text removed 0.00340 against full 0.00065, a ratio of 5.2) appears in no seed of either fitted setting. Our text-removed model reaches 0.00057 to 0.00118 there, and the largest ratio in a fitted pair is 1.51.
- At 35 bars the paper's two cells can each be produced from the release, but not as a pair from one procedure: the released checkpoint gives the full cell (0.00047297 against 0.00048860), and the text-removed path retrained for 30 epochs gives the text-removed cell (0.00066 to 0.00082 against 0.00074). The full model retrained the same way lands at 0.00069 to 0.00093. At 140 bars the 30-epoch retrain lands both cells 5 to 21 percent above the paper's.
- A fitted retrained full model's accuracy does not depend on reading the right announcement: with another example's text the error of the nine shuffled full models changes by -9.6 to +5.8 percent and that of the nine 30-epoch README models by -1.7 to +3.5 percent, never beyond two standard errors (D24, D26, D30, D32). The one model that responds is the released 140-bar checkpoint (+4.7 to +8.4 percent, z 1.1 to 2.9). That may be recall of text and window pairs it was trained on (D33).
- No model, released or retrained, beats a repeat-last-bar forecast.

README protocol run for 30 epochs (labeled extension, SPEC A4 and A8, decisions D29 and D32). Same 305 test examples per horizon as the 10-epoch rows

| horizon | seed | full retrained | text removed | full against text removed | paired z by date | selected epoch full / removed | repeat-last-bar | released checkpoint |
|---|---|---|---|---|---|---|---|---|
| 35 | 0 | 0.00092737 | 0.00065604 | +41.4% | +3.53 | 30 / 28 | 0.00031692 | 0.00047297 |
| 35 | 1 | 0.00078245 | 0.00081547 | -4.0% | -0.31 | 26 / 30 | | |
| 35 | 2 | 0.00068753 | 0.00076522 | -10.2% | -1.18 | 30 / 30 | | |
| 35 | mean | 0.00079912 | 0.00074558 | +7.2% | | | | |
| 70 | 0 | 0.00091741 | 0.00068415 | +34.1% | +5.30 | 30 / 30 | 0.00035484 | 0.00063260 |
| 70 | 1 | 0.00078196 | 0.00118234 | -33.9% | -3.26 | 30 / 30 | | |
| 70 | 2 | 0.00097782 | 0.00080633 | +21.3% | +2.19 | 25 / 30 | | |
| 70 | mean | 0.00089240 | 0.00089094 | +0.2% | | | | |
| 140 | 0 | 0.00130126 | 0.00131187 | -0.8% | -0.12 | 30 / 30 | 0.00059425 | 0.00086787 |
| 140 | 1 | 0.00125481 | 0.00128718 | -2.5% | -0.60 | 30 / 30 | | |
| 140 | 2 | 0.00112643 | 0.00127783 | -11.8% | -2.10 | 30 / 30 | | |
| 140 | mean | 0.00122750 | 0.00129229 | -5.0% | | | | |

- Epochs 1 to 10 reproduce the 10-epoch runs to the last printed digit in all 18 runs, and every export equals its training log at the selected epoch.
- Both arms are fitted at every horizon by the A8 threshold: 1.9 to 3.3 times repeat-last-bar, against 10.7 to 63 times at 10 epochs.
- On their own train split at 35 bars the 30-epoch models stand at 2.7 to 3.2 (full) and 1.8 to 2.5 (text removed) times repeat-last-bar, against 24 to 44 at 10 epochs and 1.33 for the released checkpoint.
- Reading by the A6 rule: not determined by three seeds at all three horizons. The 70-bar gap of the paper is present in 0 of 3 seeds.

Shuffled split (original-script protocol), 10 epochs: test MSE of the best-validation checkpoint. Each horizon and seed has its own test set of 305 examples

| horizon | seed | full retrained | text removed | full against text removed | paired z by date | full with another example's text (any type / same type) | repeat-last-bar | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|
| 35 | 0 | 0.00086137 | 0.00055255 | +55.9% | +3.75 | -9.6% / +4.1% | 0.00031737 | 0.00044628 |
| 35 | 1 | 0.00045417 | 0.00098505 | -53.9% | -3.19 | -1.3% / +5.8% | 0.00034503 | 0.00048486 |
| 35 | 2 | 0.00049905 | 0.00089102 | -44.0% | -4.35 | +5.2% / -5.0% | 0.00034114 | 0.00047808 |
| 35 | mean | 0.00060486 | 0.00080954 | -25.3% | | | | |
| 70 | 0 | 0.00186075 | 0.00056843 | +227.3% | +8.24 | +5.4% / -2.5% | 0.00037478 | 0.00062536 |
| 70 | 1 | 0.00076645 | 0.00076104 | +0.7% | -0.15 | -2.0% / -4.0% | 0.00045403 | 0.00072169 |
| 70 | 2 | 0.00125576 | 0.00086347 | +45.4% | +5.13 | +4.8% / -0.2% | 0.00040015 | 0.00057282 |
| 70 | mean | 0.00129432 | 0.00073098 | +77.1% | | | | |
| 140 | 0 | 0.00101202 | 0.00125441 | -19.3% | -1.28 | -1.7% / -3.3% | 0.00059908 | 0.00090060 |
| 140 | 1 | 0.00122476 | 0.00128362 | -4.6% | -0.89 | +3.7% / +0.8% | 0.00082642 | 0.00124323 |
| 140 | 2 | 0.00277802 | 0.00223325 | +24.4% | +4.04 | +0.8% / +0.3% | 0.00075658 | 0.00123405 |
| 140 | mean | 0.00167160 | 0.00159043 | +5.1% | | | | |

- Paper Table 3, full / text removed: 35 bars 0.00048860 / 0.00074 (full 34 percent below), 70 bars 0.00064780 / 0.00340 (81 percent below), 140 bars 0.0010756 / 0.00120 (10 percent below).
- Reading by the rule fixed in A6: 35 bars not determined by three seeds. 70 bars "contradicts" on upstream's aggregate, with seed 1 level (0.7 percent), and not determined on the held-out part. 140 bars not determined.
- Every export equals its training log. The test ids equal a CPU rebuild of the split. The difference between the arms has the same sign on test examples whose date is in train (40 to 52 per seed) and on the rest, except in the two level pairs (70 bars seed 1, 140 bars seed 1).
- One run's test MSE moves between epochs by as much as the arms differ (for example 0.00048 to 0.00099 over the last four epochs of the full model at 35 bars, seed 2, and 0.00121 to 0.00318 at 70 bars, seed 2).

README protocol, zip order, stage-1 MOMENT, 10 epochs: test MSE of the best-validation checkpoint (evidence level 2, independently verified)

| horizon | seed | full retrained | text removed | full against text removed | paper full / text removed | repeat-last-bar | released checkpoint |
|---|---|---|---|---|---|---|---|
| 35 | 0 | 0.01207578 | 0.00630991 | +91.4% | 0.00048860 / 0.00074 | 0.00031692 | 0.00047297 |
| 35 | 1 | 0.01288838 | 0.01066502 | +20.8% | | | |
| 35 | 2 | 0.00996180 | 0.01099868 | -9.4% | | | |
| 70 | 0 | 0.02213389 | 0.01390622 | +59.2% | 0.00064780 / 0.00340 | 0.00035484 | 0.00063260 |
| 70 | 1 | 0.02236996 | 0.01436064 | +55.8% | | | |
| 70 | 2 | 0.00521057 | 0.01270970 | -59.0% | | | |
| 140 | 0 | 0.00708478 | 0.00649351 | +9.1% | 0.0010756 / 0.00120 | 0.00059425 | 0.00086787 |
| 140 | 1 | 0.01101505 | 0.00635486 | +73.3% | | | |
| 140 | 2 | 0.00698057 | 0.01540142 | -54.7% | | | |

- The README command at the paper's 10 epochs reproduces neither row of Table 3 at any horizon. Both arms are 4 to 35 times above the paper and 10.7 to 63 times above a repeat-last-bar forecast, and the sign of their difference follows the seed.
- Labeled variants (public MOMENT weights, sorted listing order, contrastive term kept) show the same picture. Full tables in `RUN_LEDGER.md` and decision D22.
- Every export equals its training log at the selected epoch.

The main finding so far (SPEC amendment A5, decision D18)
- Upstream's first code commit (21ab5f4, 2025-08-08) hardcodes `shuffle = True` with no seed in both `train.py` and `test.py`. The README command of the pinned commit, which the specification froze as the primary protocol, does not shuffle. One hypothesis is that the paper's test set was a random 20 percent of all events that cannot be rebuilt, and that the released checkpoints were trained on most of the README test examples. After the second verification this is a hypothesis, not a finding (SPEC A7, decision D27). After the 30-epoch runs it is one of two candidates, the other being the README split with more epochs than the 10 the paper and README state (decision D29). The follow-up verification narrowed the comparison of the two: the code history supports the shuffle, the weight drift leans weakly the same way, and nothing else separates them (decision D31).
- From the checkpoints: on the README split the released 35-bar model shows no clear train-against-test gap on the ratio of means (1.33 on train, 1.49 on test, 1.43 on validation). The median per-example ratio is lower on train at every horizon, and the own-split exports show that models trained on a random 60 percent have the same difference (D28). The membership table cannot tell how the released checkpoints were trained.
- Over random 20 percent draws of all examples the released model scores 0.000432 (35 bars), 0.000569 (70) and 0.000945 (140) on average. The paper's values sit at the 82nd, 87th and 86th percentile of the draws. In no draw does the model beat the repeat-last-bar forecast.

Released full-model checkpoints on the README split (evidence level 1, verifier verdict CONFIRMED WITH NOTES)

| horizon | paper Table 2 MSE | ours, zip order (primary) | gap | ours, sorted order | repeat-last-bar forecast, same examples (zip) |
|---|---|---|---|---|---|
| 35 | 0.00048860 | 0.00047297 | 3.20 percent below | 0.00037219 | 0.00031692 |
| 70 | 0.00064780 | 0.00063260 | 2.35 percent below | 0.00048958 | 0.00035484 |
| 140 | 0.0010756 | 0.00086787 | 19.31 percent below | 0.00084098 | 0.00059425 |

- All values are upstream's batch-mean MSE in z-scored index levels, 305 test examples, one deterministic evaluation each.
- After A5 these rows read as: the released checkpoint gives errors of the paper's size on this population. They are not a reproduction of the paper's held-out score.

Text-permutation diagnostic on the released checkpoints (labeled, not the published ablation)
- Each test example gets another test example's announcement text. MSE changes by -6.7 to +4.0 percent at 35 bars, -1.1 to +6.1 percent at 70 bars and +4.7 to +8.4 percent at 140 bars over 18 evaluations. Paired z is below 1.2 at 35 and 70 bars and 1.1 to 2.9 at 140 bars.

Unity and Colab
- Unity: authorized by the CEO at 20:55 on 2026-11-23 for the general partitions (recorded by lead 1 in `UNITY.md`). 376.4 GPU-hours on GTX 1080 Ti for 182 Slurm jobs, by Slurm accounting, in `COMPUTE_LEDGER.md`. Every job has ended.
- Colab: not used, no units spent.

Findings that change how a result will read
- Only the full arm is released. The text-removed arm is retrained from the commented ablation path in the code.
- The released checkpoints carry a MOMENT state that differs from the public MOMENT weights in every block and is bit-identical across the three horizons: the stage-1 pre-training of the paper, which the released `train.py` does not contain. Retrained arms start from that state (primary) and from the public weights (labeled variant).
- The README split is by event type, not by time: train is claims, employment and 88 GDP events, test is 106 GDP, 125 FOMC and 74 CPI events (305 examples), validation is CPI and PPI.
- Every event is stamped 08:30, so events on one date share input and target windows. FOMC minutes are released at 14:00, after the 35-bar target window.
- The README split depends on directory listing order, which upstream does not fix. The same released checkpoint scores about 24 percent lower under sorted order than under the zip order at 35 and 70 bars.
- In the code the index level reaches the forecast only through `residual_project`, an MLP on the z-scored input window that starts from random weights and trains at 1e-5. MOMENT normalizes each window.

## First message back to the CEO (sent 2026-11-23 19:46, preliminary)

Paper row and source
- arXiv 2502.04592v2 (revised 2025-08-05, KDD 2025), Table 3 "Ablation Study Results (MSE) Evaluating the CAMEF Model Components at Forecasting Lengths of 35, 70, and 140", SPX columns. The row with the Textual flag crossed out reads 0.00074, 0.00340, 0.00120 and the row "Full CAMEF Model" reads 0.00048, 0.00064, 0.00107, for 35, 70 and 140 bars. The quoted table is confirmed.
- Table 2 gives the full model on SPX at more digits: MSE 0.00048860, 0.00064780, 0.0010756 and MAE 0.0154050, 0.0178691, 0.0210284.

Upstream entry point and shortest supported evaluation command
- `CAMEF/test.py` at upstream `bd31b0c`, run from inside `CAMEF/`:
  `python test.py --checkpoint <dir>/CAMEF_SP500_Len35/best_model.pth --moment-model AutonLab/MOMENT-1-large --event-dir data/event --series-dir data/series --series-id SP500 --seq-len 35 --pred-len 35 --batch-size 10 --split test`

Expected inputs
- `data/event/<type 1..6>/<date>/<date>.txt_full_summary.txt` plus ten `_report_sent<i>.txt` counterfactuals per event, and `data/series/SP500.csv` (date, date_int, Open, High, Low, Close). Both come from the authors' `dataset.zip`.
- RoBERTa `FacebookAI/roberta-base`, GPT-2 `openai-community/gpt2`, MOMENT `AutonLab/MOMENT-1-large` for the architecture. The checkpoint carries its own weights for all three.

Artifact status
- Checkpoint `CAMEF_SP500_Len35/best_model.pth`: 2,419,788,373 bytes, Drive md5 `2e4b5c84ef25f062717ca4fec2fda7e1`, Drive sha256 `bd458867a02ad95e3a69634db5b1ec1ca176360e6e92b1e4f47f368ebb0b0165`, modified 2024-11-30T15:18:30Z. Download in progress.
- Only the full arm exists as a checkpoint. The text-removed arm is a commented-out training path in `CAMEF/model/CAMEF.py` (lines 237 to 238 and 611 to 612). It has to be retrained with a four-line patch. No training logs were released.
- Dataset `dataset.zip` download in progress (about 3.8 GB).

Unresolved assumptions
- The default test split is positional in `os.listdir` order, with no sort and no seed, so the authors' exact test set depends on their filesystem. To be pinned in `SPEC.md` from score-independent evidence.
- Whether the Table 3 ablation was retrained, and with how many epochs and which seed. The paper is silent.
- The release carries no seed anywhere, so a retrained arm is a stochastic rerun.

Fastest informative first run
- Released-checkpoint evaluation of the full model at 35 bars with the README command, on the laptop GPU as a pilot.

Expected finish for the 35-bar pair
- Full arm: tonight (2026-11-23), minutes of GPU once the assets are local.
- Text-removed arm: first retrained result on 2026-11-24, assuming a training run of a few GPU-hours. Not measured yet. This estimate is replaced once the pilot gives a time per step.

## Open question for the CEO

- Answered. Is EventTSLM reproduction work authorized to run jobs against the Slurm account `pi_andrewlan_umass_edu`? Asked 2026-11-23 19:46. The CEO said yes at 20:55 in lead 1's session, general partitions only. Recorded for all leads in `..\UNITY.md`.
