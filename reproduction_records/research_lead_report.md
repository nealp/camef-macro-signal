# CAMEF reproduction: research lead report

To the CEO, from Research Lead 2 (CAMEF). Written 2026-11-24 23:10, Eastern time. State: final. Every declared run has finished and every result in this report has been checked by an independent verifier.

Paper: arXiv 2502.04592v2 (KDD 2025), Table 3, S&P 500 columns. Upstream code: `lakebodhi/CAMEF` at commit `bd31b0c`. All numbers below are ours unless a cell says "paper". Paper values are copied, not reproduced.

## 1. Outcome

The CEO's question was whether the original CAMEF announcement-text component improves S&P 500 forecasting under the paper's 35-bar setup. On the authors' own code, data and released weights, the evidence does not support that it does. Table 3 is not reproduced as a table. At 35 bars each of its two cells can be matched in size, each by a different procedure, and the gap between them disappears when both arms are trained the same way.

1. The published recipe does not train either model to the paper's error. Under the README command at the 10 epochs that the paper and the README state (both arms, three seeds, three horizons), the retrained full model ends 6.5 to 35 times above the paper's value and the text-removed model 3.7 to 15 times above it. Which arm is ahead follows the seed, not the text. At 35 bars neither arm has even fitted the events it was trained on.
2. Two changes bring the same code to the paper's error size, and neither is in the paper or the README. Shuffling the events before the split, as the authors' first code commit did with no seed, does it in 10 epochs at all three horizons. Running the README command for 30 epochs does it at all three horizons too. What the authors ran for the tables is not recorded. The unseeded shuffle has the most direct support, because it is the default of their first code commit. A longer or otherwise changed run of the README split is not excluded, and the released checkpoints do not separate the two.
3. Where both arms are fitted, the full model is not reliably better than the text-removed model. Shuffled split, 10 epochs: ahead in 2 of 3 seeds at 35 bars, in 0 of 3 at 70 bars and in 2 of 3 at 140 bars. README split, 30 epochs, 35 bars: behind by 41 percent in seed 0 and ahead by 4 and 10 percent in seeds 1 and 2. At 70 bars: behind by 34 and 21 percent in seeds 0 and 2 and ahead by 34 percent in seed 1. At 140 bars: ahead in all three seeds, by 1, 3 and 12 percent, with only the last beyond two standard errors. By the reading rule fixed before these numbers were seen, no horizon in either setting reads "agrees with the paper's direction". Five of the six cells read "not determined by three seeds", and the shuffled split at 70 bars reads "contradicts" (with one of its seeds level).
4. At 35 bars each of the paper's two cells can be produced from the release, but not as a pair. The released checkpoint gives the full cell (0.00047 against 0.00049). The text-removed path retrained for 30 epochs gives the text-removed cell (0.00066 to 0.00082 against 0.00074). The full model retrained the same way gives 0.00069 to 0.00093, on the text-removed side. The paper's 34 percent is the distance between the released checkpoint and a retrained model, with or without text. At 140 bars the 30-epoch retrain lands both cells 5 to 21 percent above the paper's, with the full model 1 to 12 percent ahead where the paper has 10 percent. It is the only row in which all three seeds have the paper's sign on one test set. Two of the three shuffled 140-bar seeds are as close to the paper in level. It is still short of the rule (item 3), and it does not depend on which announcement the model reads (item 6).
5. The paper's largest gap, at 70 bars (text removed 0.00340 against full 0.00065), appears in no seed of the shuffled runs, where our text-removed model reaches 0.00057 to 0.00086. It appears in no seed of the 30-epoch runs either: there the text-removed model reaches 0.00068 to 0.00118 and stands at 0.75, 1.51 and 0.82 times the full model, against 5.2 times in the paper.
6. A fitted full model does not need the right announcement. When every test example is given another example's text, the error of our nine shuffled full models changes by -9.6 to +5.8 percent and never by more than two standard errors, while the two arms differ by up to 227 percent on the same examples. The nine full models trained for 30 epochs behave the same way (-1.7 to +3.5 percent, all within one standard error). At 140 bars, where the full model of seed 2 is 12 percent ahead, it stays 11 to 13 percent ahead with the wrong text. The one model that does respond is the authors' released 140-bar checkpoint: its error rises in all six permutations, by 5 to 8 percent, beyond two standard errors in two of them. That can be use of content or recall of text and window pairs it was trained on, and the release does not say which (section 5).
7. No model in this study, released or retrained, beats a forecast that repeats the last bar. The best run is 1.3 times above it.
8. The released checkpoints do give errors of the paper's size (within 2 to 19 percent of Table 2 on the README split). That is agreement with released weights. It cannot be called a held-out score, because how those weights were trained is not recorded.

Evidence levels reached (campaign brief section 5)
- Level 1, released-checkpoint evaluation: done at 35, 70 and 140 bars and independently verified (CONFIRMED WITH NOTES).
- Level 2, retraining the published configuration: done for both arms at all three horizons with seeds 0, 1 and 2, under the README protocol (primary, 33 runs) and under the original-script protocol (labeled, 18 runs). A labeled 30-epoch extension of the README protocol: 18 runs, both arms at all three horizons with seeds 0, 1 and 2. Every run has saved per-example outputs.
- Level 3, independent verification of the comparison against its control: done for the 51 ten-epoch runs and their diagnostics. Verdict CONFIRMED WITH NOTES: all 1770 compared numbers agree, every export equals its training log, and every split was rebuilt independently. The notes weakened three of my readings, and this report uses the corrected versions (section 9). The runs made after that verification (the own-split exports, the 30-epoch extension at 35 bars and the checks on its checkpoints) were checked by the same verifier in a follow-up: CONFIRMED WITH NOTES, 1264 compared numbers with no mismatch. Its notes narrowed four more of my readings, corrected here (section 9). The 30-epoch runs at 70 and 140 bars and their wrong-text check were checked in a second follow-up: CONFIRMED WITH NOTES, 836 compared numbers with no mismatch. Its notes corrected five statements about those runs, mostly on 140 bars, and this report uses the corrected versions (section 9).

What the result supports, in the brief's three terms: only agreement with released weights. It does not support incremental information from event text. A gain from the broader multimodal architecture is not established: at 140 bars the full model is ahead in 5 of the 6 fitted runs, which meets the rule fixed in advance in neither setting, and no model beats repeating the last bar.

## 2. Primary table: README protocol at the published 10 epochs (frozen in `SPEC.md` version 1 before any score)

Common to every row
- Paper cell: arXiv 2502.04592v2, Table 3 "Ablation Study Results (MSE)", SPX columns, row with the Textual flag crossed out ("text removed") and row "Full CAMEF Model". The full model's value is taken at Table 2 precision.
- Asset: S&P 500 five-minute bars, `SP500.csv` of the authors' `dataset.zip`, with the six macro announcement types of the release.
- Forecast origin and horizon: the last bar at or before 08:30 on the announcement date, lookback and horizon both 35, 70 or 140 bars, all four OHLC columns.
- Score units: MSE of z-scored index levels (one scaler fitted on the train split), upstream's mean over batches of 10 of the batch mean. 305 test examples in 31 batches.
- Protocol: the README training and test commands, events in the order of the authors' zip (which fixes the positional split), 10 epochs, checkpoint with the lowest validation MSE. Retrained arms start from the stage-1 MOMENT weights found in the released checkpoints.
- Evidence: `reproduce_camef\_local\evidence\runs\<run name>\eval_test\pred.npz` with `meta.json` and `recomputed.json`, and the cluster log of each run. Every aggregate is recreated by `eventtslm_repro\recompute.py` and `pair_table.py`.

| horizon | model | paper MSE | observed MSE | observed minus paper | observed over paper | examples, seeds | provenance | GPU-hours |
|---|---|---|---|---|---|---|---|---|
| 35 | full, released checkpoint | 0.00048860 | 0.00047297 | -0.00001563 | 0.968 | 305, deterministic | inference, job 2190644 | 0.18 |
| 35 | full, retrained | 0.00048860 | 0.01164199 (0.01207578, 0.01288838, 0.00996180) | +0.01115339 | 23.8 | 305, seeds 0 to 2 | retraining, jobs 2190647, 2191755, 2190651 | 10.1 |
| 35 | text removed, retrained | 0.00074 | 0.00932454 (0.00630991, 0.01066502, 0.01099868) | +0.00858454 | 12.6 | 305, seeds 0 to 2 | retraining, jobs 2190646, 2190648, 2190650 | 11.1 |
| 70 | full, released checkpoint | 0.00064780 | 0.00063260 | -0.00001520 | 0.977 | 305, deterministic | inference, job 2190654 | 0.18 |
| 70 | full, retrained | 0.00064780 | 0.01657148 (0.02213389, 0.02236996, 0.00521057) | +0.01592368 | 25.6 | 305, seeds 0 to 2 | retraining, jobs 2190740, 2190744, 2190746 | 9.9 |
| 70 | text removed, retrained | 0.00340 | 0.01365886 (0.01390622, 0.01436064, 0.01270970) | +0.01025886 | 4.0 | 305, seeds 0 to 2 | retraining, jobs 2190739, 2190743, 2190745 | 10.9 |
| 140 | full, released checkpoint | 0.0010756 | 0.00086787 | -0.00020773 | 0.807 | 305, deterministic | inference, job 2190656 | 0.15 |
| 140 | full, retrained | 0.0010756 | 0.00836013 (0.00708478, 0.01101505, 0.00698057) | +0.00728453 | 7.8 | 305, seeds 0 to 2 | retraining, jobs 2190742, 2190748, 2190750 | 11.2 |
| 140 | text removed, retrained | 0.00120 | 0.00941659 (0.00649351, 0.00635486, 0.01540142) | +0.00821659 | 7.8 | 305, seeds 0 to 2 | retraining, jobs 2190741, 2190747, 2190749 | 10.6 |

One sentence per kind of row
- Released checkpoint: the released weights give the paper's error size on this split (3.2, 2.3 and 19.3 percent below Table 2), and rounding to the printed digits does not explain the difference. An exact match was not to be expected under any split: the release holds fewer events than the paper's Table 1 for five of six types, so the paper's test examples cannot be exactly these.
- Retrained arms: the README command at the paper's 10 epochs leaves both arms far from the paper, and far on their own training examples too (24 to 44 times repeat-last-bar, section 6, step 5). That is a failure to fit, not a failure to generalize, and section 3 shows it is a matter of training length. Rounding is irrelevant at this size.

The comparison the paper makes, full against text removed, on identical examples

| horizon | paper, full against text removed | seed 0 | seed 1 | seed 2 | mean of three seeds |
|---|---|---|---|---|---|
| 35 | -34.0% | +91.4% (z +8.80) | +20.8% (z +1.82) | -9.4% (z -1.08) | +24.9% |
| 70 | -80.9% | +59.2% (z +10.03) | +55.8% (z +7.56) | -59.0% (z -8.01) | +21.3% |
| 140 | -10.4% | +9.1% (z +1.73) | +73.3% (z +5.07) | -54.7% (z -6.33) | -11.2% |

- A negative value means the full model has the lower error. z is the paired difference of per-example squared errors over its standard error, with examples grouped by announcement date.
- On point estimates the text-removed model is ahead in seeds 0 and 1 and the full model in seed 2, at every horizon. Three of the nine cells are within two standard errors. Seeds were fixed in advance and all are reported.
- z describes the test examples of one pair of runs. It does not include the randomness of training, so a large z in one seed is not evidence about the arms in general. The same holds in sections 3 and 4.
- Repeat-last-bar forecast on the same examples: 0.00031692, 0.00035484, 0.00059425. Every retrained run under this protocol is 10.7 to 63 times above it.
- Completion: all 33 runs of this protocol finished with exit code 0, and every exported test MSE equals the value the training log prints at the selected epoch.

## 3. The same protocol run for 30 epochs (labeled extension, `SPEC.md` amendments A4 and A8)

What differs from section 2: 30 epochs instead of 10. The command, the split, the listing order, the seeds, the starting weights and the 305 test examples are the same. The extension was declared for 35 bars before any retrained arm had finished, with a trigger on validation only. Its use at 70 and 140 bars was made conditional on the 35-bar result, and I judged that condition met with the 35-bar scores in view (A8). The epoch count comes from the learning-rate schedule (10 epochs cover 67 percent of the summed learning rate, 30 epochs cover 96.5 percent), not from a score. The paper and the README both state 10 epochs, so these rows extend section 2 and replace nothing in it.

| horizon | seed | full retrained | text removed | full against text removed | paired z by date | selected epoch, full / removed | released against full retrained | released against text removed |
|---|---|---|---|---|---|---|---|---|
| 35 | 0 | 0.00092737 | 0.00065604 | +41.4% | +3.53 | 30 / 28 | -49.0% (z -5.89) | -27.9% (z -2.31) |
| 35 | 1 | 0.00078245 | 0.00081547 | -4.0% | -0.31 | 26 / 30 | -39.6% (z -3.52) | -42.0% (z -3.10) |
| 35 | 2 | 0.00068753 | 0.00076522 | -10.2% | -1.18 | 30 / 30 | -31.2% (z -4.46) | -38.2% (z -4.47) |
| 35 | mean | 0.00079912 | 0.00074558 | +7.2% | | | | |
| 70 | 0 | 0.00091741 | 0.00068415 | +34.1% | +5.30 | 30 / 30 | -31.0% (z -3.43) | -7.5% (z -0.87) |
| 70 | 1 | 0.00078196 | 0.00118234 | -33.9% | -3.26 | 30 / 30 | -19.1% (z -2.20) | -46.5% (z -3.80) |
| 70 | 2 | 0.00097782 | 0.00080633 | +21.3% | +2.19 | 25 / 30 | -35.3% (z -3.74) | -21.5% (z -1.92) |
| 70 | mean | 0.00089240 | 0.00089094 | +0.2% | | | | |
| 140 | 0 | 0.00130126 | 0.00131187 | -0.8% | -0.12 | 30 / 30 | -33.3% (z -4.35) | -33.8% (z -3.82) |
| 140 | 1 | 0.00125481 | 0.00128718 | -2.5% | -0.60 | 30 / 30 | -30.8% (z -3.29) | -32.6% (z -3.97) |
| 140 | 2 | 0.00112643 | 0.00127783 | -11.8% | -2.10 | 30 / 30 | -23.0% (z -2.65) | -32.1% (z -2.71) |
| 140 | mean | 0.00122750 | 0.00129229 | -5.0% | | | | |

Paper, full / text removed: 35 bars 0.00048860 / 0.00074, 70 bars 0.00064780 / 0.00340, 140 bars 0.0010756 / 0.00120. Repeat-last-bar and released checkpoint on these examples: 0.00031692 and 0.00047297 at 35 bars, 0.00035484 and 0.00063260 at 70 bars, 0.00059425 and 0.00086787 at 140 bars.

Reading at 35 bars
- Fit: both arms stand at 2.1 to 2.9 times repeat-last-bar, against 20 to 40 times at 10 epochs. Epochs 1 to 10 reproduce the 10-epoch runs to the last printed digit. The test error is still above 5 times repeat-last-bar at epoch 20 and first falls below 0.001 at epochs 23 to 27, when the learning rate has decayed to under 9 percent of its start.
- Against the paper: the text-removed arm is at 0.89 to 1.10 times the paper's text-removed cell (mean 1.01). The full arm is at 1.41 to 1.90 times the paper's full cell (mean 1.64).
- Direction, by the rule of `SPEC.md` A6 (stated in section 4): not determined by three seeds. The text-removed model is ahead in seed 0 beyond three standard errors, and the full model is ahead in seeds 1 and 2 within 1.2 standard errors. In every seed the full model has the lower error on a minority of the examples (23 to 39 percent), so where its mean is lower, in seeds 1 and 2, the lead comes from a minority of examples.
- The released checkpoint against both retrained arms, on the same examples: 28 to 42 percent below the text-removed model and 31 to 49 percent below the full model. The paper's 34 percent gap is reproduced in size as "released checkpoint against a retrained model", and it does not depend on whether the retrained model reads the text.
- Instability: training in the README order is unstable well into the run. The full model of seed 1 rises from 0.0040 at epoch 13 to 0.030 at epoch 15 before it falls again. Over epochs 26 to 30 the test error of one run still moves by up to 23 percent (0.000815 to 0.001001 for the text-removed model of seed 1). In 4 of the 6 runs the selected epoch is the last one, so the lowest validation error of the run came at its end.

Reading at 70 and 140 bars, by the rules fixed in `SPEC.md` A8 before these runs were started
- Fit: an arm counts as fitted when its test error is below 5 times repeat-last-bar in all three seeds. Both arms are, at both horizons: 1.9 to 3.3 times at 70 bars and 1.9 to 2.2 times at 140 bars, against 14.7 to 63 times and 10.7 to 26 times at 10 epochs.
- Direction at 70 bars: not determined by three seeds. The text-removed model is ahead in seeds 0 and 2 (z +5.30 and +2.19) and the full model in seed 1 (z -3.26). The three-seed means of the two arms differ by 0.2 percent.
- Direction at 140 bars: not determined by three seeds. The full model is ahead in all three seeds, by 0.8, 2.5 and 11.8 percent, where the paper reports 10.4 percent. The rule asks for z beyond 2 in at least two seeds and finds it in one (-2.10). Seeds 0 and 1 are within 0.6 standard errors. This is the only cell of this study in which the sign matches the paper in every seed. Section 5 shows that the lead does not depend on which announcement the model reads. Under the shuffled split the 140-bar result is mixed: the full model is ahead in seeds 0 and 1 (19 and 5 percent) and behind in seed 2 (24 percent, at 4 standard errors, section 4). Over both settings it is ahead in 5 of 6 runs.
- The 70-bar gap: the paper has the text-removed error at 5.2 times the full model's. Ours is at 0.75, 1.51 and 0.82 times, so by the rule fixed in advance (at least 2) the gap is present in 0 of 3 seeds. The text-removed model reaches 0.00068 to 0.00118, a fifth to a third of the paper's 0.00340.
- Against the paper: at 140 bars both arms land near the paper's cells (full 1.05 to 1.21 times, text removed 1.06 to 1.09 times). At 70 bars the full arm is at 1.21 to 1.51 times the paper's full cell.
- The released checkpoint against both retrained arms, on the same examples: 19 to 35 percent below the full model and 7.5 to 46.5 percent below the text-removed model at 70 bars, 23 to 33 percent and 32 to 34 percent below at 140 bars. As at 35 bars, its margin does not depend on whether the retrained model reads the text.
- Instability: in 11 of the 12 runs the selected epoch is the last one, so the lowest validation error of the run came at its end. Over epochs 26 to 30 the test error of one run moves by up to 30 percent (0.000782 to 0.001014 for the full model of seed 1 at 70 bars).

All three horizons
- Completion: all 18 runs finished with exit code 0, every exported test MSE equals the value the training log prints at the selected epoch, and epochs 1 to 10 of every run reproduce the 10-epoch run of the same horizon, arm and seed to the last printed digit. Independently verified in the two follow-ups.

## 4. Original-script protocol: shuffled split (labeled variant, `SPEC.md` amendments A5 and A6)

What differs from section 2: upstream's `--shuffle` flag is on, with our launcher seeding the shuffle, so the 1527 events are shuffled before the 60/20/20 split and batches mix event types and dates. Everything else is the same code, data, epochs and learning rates. Each seed has its own random test set of 305 examples, shared by its two arms. None of them is the paper's test set. The 35 and 70 bar runs of a seed share one split, because the same events and the same seed give the same shuffle. Only the 140-bar splits differ. The nine rows below are therefore not nine independent test sets.

| horizon | seed | full retrained | text removed | full against text removed | paired z by date | repeat-last-bar | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|
| 35 | 0 | 0.00086137 | 0.00055255 | +55.9% | +3.75 | 0.00031737 | 0.00044628 |
| 35 | 1 | 0.00045417 | 0.00098505 | -53.9% | -3.19 | 0.00034503 | 0.00048486 |
| 35 | 2 | 0.00049905 | 0.00089102 | -44.0% | -4.35 | 0.00034114 | 0.00047808 |
| 35 | mean | 0.00060486 | 0.00080954 | -25.3% | | | |
| 70 | 0 | 0.00186075 | 0.00056843 | +227.3% | +8.24 | 0.00037478 | 0.00062536 |
| 70 | 1 | 0.00076645 | 0.00076104 | +0.7% | -0.15 | 0.00045403 | 0.00072169 |
| 70 | 2 | 0.00125576 | 0.00086347 | +45.4% | +5.13 | 0.00040015 | 0.00057282 |
| 70 | mean | 0.00129432 | 0.00073098 | +77.1% | | | |
| 140 | 0 | 0.00101202 | 0.00125441 | -19.3% | -1.28 | 0.00059908 | 0.00090060 |
| 140 | 1 | 0.00122476 | 0.00128362 | -4.6% | -0.89 | 0.00082642 | 0.00124323 |
| 140 | 2 | 0.00277802 | 0.00223325 | +24.4% | +4.04 | 0.00075658 | 0.00123405 |
| 140 | mean | 0.00167160 | 0.00159043 | +5.1% | | | |

Paper, full / text removed: 35 bars 0.00048860 / 0.00074, 70 bars 0.00064780 / 0.00340, 140 bars 0.0010756 / 0.00120.

Reading, by the rule written into `SPEC.md` (A6) before any of these final numbers was read
- The rule: "agrees with the paper's direction" needs the full model ahead in all three seeds with z beyond 2 in at least two. "Contradicts" needs the text-removed model ahead in all three. Anything else is "not determined by three seeds". No seed is added after the numbers are seen.
- 35 bars: not determined. Two seeds look like the paper (full 44 and 54 percent lower) and one is the reverse (full 56 percent higher), each beyond three standard errors on its own test set.
- 70 bars: the text-removed model is ahead in all three seeds on upstream's aggregate, which the rule calls "contradicts". I qualify that: in seed 1 the arms are level (0.7 percent, z -0.15). What both readings support is that the full model is clearly ahead in no seed and clearly behind in two.
- 140 bars: not determined. Seeds 0 and 1 sit on the paper's pair in size and sign but within 1.3 standard errors, and seed 2 is the reverse at 4 standard errors.
- Error size: the full model lies between 0.93 and 2.9 times the paper's value. The text-removed model lies between 0.75 and 1.9 times the paper's value at 35 and 140 bars, and at 0.17 to 0.25 times it at 70 bars.
- Completion: all 18 runs finished with exit code 0, every export equals its training log, and the test ids of every run equal a separate CPU rebuild of the split from the seed.

Two checks that go with this table
- Date overlap. Events of different types on one date share their input and target windows, and a random split puts 40 to 52 of the 305 test examples on a date that is also in train. The arm difference has the same sign on those examples and on the rest in 7 of the 9 pairs. The two exceptions are the two level pairs (70 and 140 bars, seed 1). Same-date recall does not explain any of the signs.
- Instability. Within one run the test error moves between late epochs by as much as the arms differ: 0.00048 to 0.00099 over epochs 7 to 10 for the full model at 35 bars, seed 2, and 0.00121 to 0.00318 at 70 bars, seed 2. A single table cell from one run and one selected epoch cannot carry a 34 percent claim. This also explains how one seed can show z beyond 3 in each direction: z measures the test examples, not the randomness of training.

The comparison declared in `SPEC.md` as "paper-style": released full checkpoint against our retrained text-removed model, same examples

| horizon | seed 0 | seed 1 | seed 2 |
|---|---|---|---|
| 35 | -19.2% (z -1.60) | -50.8% (z -3.28) | -46.3% (z -4.92) |
| 70 | +10.0% (z +0.79) | -5.2% (z -0.75) | -33.7% (z -3.24) |
| 140 | -28.2% (z -2.02) | -3.1% (z -0.58) | -44.7% (z -6.62) |

- On the shuffled test sets the released full model is below our text-removed model in 8 of 9 pairs. Under the README split at 10 epochs it is 86 to 96 percent below in all nine.
- This is not a controlled comparison and I do not count it as support for the text. The released model comes from another training run whose train set is unknown. The verifier added the decisive point: on the same examples the released model is just as far ahead of our own retrained full model, which does read the text (87.6 to 97.2 percent below it under the README split at 10 epochs in all nine pairs, and below it in 7 of 9 shuffled pairs). Section 3 shows the same at 30 epochs. The margin separates the released weights from a retrain of this code. It is not a text effect.
- At 35 bars the shuffled full models of seeds 1 and 2 are level with the released checkpoint on the same examples (the released model is 6.8 percent above the first and 4.2 percent below the second). In seed 0 the released model is 48 percent below ours. These are test sets the released checkpoint may partly have been trained on, so this says nothing about how it was trained.

## 5. Does a fitted full model use the announcement? (labeled diagnostic, not the published ablation)

Each retrained full model is scored again on its own test set, with every example given the announcement text of another test example. Series input, targets, batches and metric are unchanged. "Any type" permutes across all test examples, "same type" within the event type.

| protocol | horizon | seed | full, own text | wrong text, any type | wrong text, same type | text-removed model | gap between the arms |
|---|---|---|---|---|---|---|---|
| shuffled, 10 epochs | 35 | 0 | 0.00086137 | -9.6% (z -1.78) | +4.1% (z +0.68) | 0.00055255 | full 55.9% above |
| shuffled, 10 epochs | 35 | 1 | 0.00045417 | -1.3% (z -0.28) | +5.8% (z +1.83) | 0.00098505 | full 53.9% below |
| shuffled, 10 epochs | 35 | 2 | 0.00049905 | +5.2% (z +0.99) | -5.0% (z -1.07) | 0.00089102 | full 44.0% below |
| shuffled, 10 epochs | 70 | 0 | 0.00186075 | +5.4% (z +1.04) | -2.5% (z -0.65) | 0.00056843 | full 227.3% above |
| shuffled, 10 epochs | 70 | 1 | 0.00076645 | -2.0% (z -0.46) | -4.0% (z -0.96) | 0.00076104 | level |
| shuffled, 10 epochs | 70 | 2 | 0.00125576 | +4.8% (z +1.11) | -0.2% (z -0.00) | 0.00086347 | full 45.4% above |
| shuffled, 10 epochs | 140 | 0 | 0.00101202 | -1.7% (z -0.67) | -3.3% (z -1.63) | 0.00125441 | full 19.3% below |
| shuffled, 10 epochs | 140 | 1 | 0.00122476 | +3.7% (z +1.46) | +0.8% (z +0.25) | 0.00128362 | full 4.6% below |
| shuffled, 10 epochs | 140 | 2 | 0.00277802 | +0.8% (z +0.64) | +0.3% (z +0.08) | 0.00223325 | full 24.4% above |
| README, 30 epochs | 35 | 0 | 0.00092737 | +1.9% (z +0.73) | -0.9% (z -0.45) | 0.00065604 | full 41.4% above |
| README, 30 epochs | 35 | 1 | 0.00078245 | +1.1% (z +0.42) | -1.0% (z -0.43) | 0.00081547 | full 4.0% below |
| README, 30 epochs | 35 | 2 | 0.00068753 | +3.5% (z +0.85) | -1.6% (z -0.39) | 0.00076522 | full 10.2% below |
| README, 30 epochs | 70 | 0 | 0.00091741 | +1.3% (z +0.46) | +0.5% (z +0.23) | 0.00068415 | full 34.1% above |
| README, 30 epochs | 70 | 1 | 0.00078196 | -1.6% (z -0.81) | +0.6% (z +0.39) | 0.00118234 | full 33.9% below |
| README, 30 epochs | 70 | 2 | 0.00097782 | +1.9% (z +0.58) | +1.6% (z +0.55) | 0.00080633 | full 21.3% above |
| README, 30 epochs | 140 | 0 | 0.00130126 | +0.6% (z +0.36) | -0.3% (z -0.20) | 0.00131187 | level |
| README, 30 epochs | 140 | 1 | 0.00125481 | -1.7% (z -0.65) | -0.3% (z -0.26) | 0.00128718 | full 2.5% below |
| README, 30 epochs | 140 | 2 | 0.00112643 | -0.9% (z -0.40) | +1.0% (z +0.53) | 0.00127783 | full 11.8% below |

- Shuffled models: over the 18 evaluations the error changes by -9.6 to +5.8 percent, negative in 9 and positive in 9, with 45 to 54 percent of the examples getting worse.
- 30-epoch README models: over the 18 evaluations the error changes by -1.7 to +3.5 percent (up in 10, down in 8), never by more than 0.9 standard errors, with 44 to 56 percent of the examples getting worse. In seed 0 at 35 bars, where the text-removed model is 41 percent ahead, the wrong text moves the full model's error by under 2 percent. In seed 2 at 140 bars, where the full model is 12 percent ahead, it moves it by about 1 percent in either direction, so that lead does not come from the content of the announcement.
- z in the table is by example. Grouping by announcement date changes no z by more than 0.05.
- The forecast itself does move with the text (for the shuffled models the squared shift is 14 to 26 percent of the squared error at 35 bars, 8 to 16 percent at 70 and 2 to 8 percent at 140), so the text path is active. It moves the forecast without making it more accurate. In the 30-epoch models the shift is smaller (5 to 14 percent at 35 bars, 4 to 10 percent at 70 and 2 to 5 percent at 140), so there part of the null is a text path that does little.
- Reading fixed in advance (A6): if neither permutation moves the error, a gap between the arms comes from what the text path does to training (more parameters in the forward path, a contrastive term in the loss, a different optimization path from the same seed) and not from the content of the announcement.
- The same check on the authors' released checkpoints (README split, 18 evaluations): -6.7 to +4.0 percent at 35 bars, -1.1 to +6.1 percent at 70 bars and +4.7 to +8.4 percent at 140 bars (z 1.1 to 2.9 at 140 bars). The released 140-bar checkpoint is the one model here whose error rises in every permutation, beyond two standard errors in two of the six. The six permutations reshuffle one checkpoint on the same 305 examples, so they are not six independent tests. The rise has two readings that the release cannot separate: use of the announcement's content, or recall of window and text pairs the checkpoint was trained on (under candidate A of section 6 it was trained on about 60 percent of these examples with their own texts). The rise does not appear in our own 140-bar models, shuffled or 30-epoch. For the 30-epoch ones these examples are held out.
- Limit: this tests whether a fitted model uses the announcement at test time. It is not the retrained ablation and does not replace sections 2 to 4.

## 6. The key discrepancy and how it was localized

The discrepancy: the published recipe, which is the README command at the 10 epochs that the paper and the README state, produces neither the published numbers nor the released checkpoints. Something the authors did is not in the release. Two candidate changes each bring the released code to the paper's error size.

Evidence, in the order it was found. Every run among these steps was declared in `SPEC.md` before it was started
1. Slow fit. Under the README command the retrained arms were still 40 to 400 times above the paper halfway through the 10 epochs. What the code shows: the only path that carries the index level is a randomly initialized MLP trained at 1e-5, and the train loader presents one event type after another without shuffling.
2. Upstream history. The first code commit `21ab5f4` (2025-08-08) writes `shuffle = True` into `train.py` and `test.py` with no seed anywhere, and the loader shuffles the event list before the positional split. It also sets 10 epochs. The rewrite `3553238` (2026-05-19) made shuffling an option that is off by default, and the README command does not pass it.
3. Membership, which turned out not to discriminate. On the README split the released 35-bar model stands at a ratio to repeat-last-bar of 1.33 on train, 1.49 on test and 1.43 on validation. I first read that as "no gap, so not trained on this split". The second verifier showed the reading was too strong: on the median per-example ratio the released model is better on the README train events at every horizon. I then measured the same thing on our own shuffled models, whose training membership is known (step 6).
4. Random draws. Over 20,000 random 20 percent draws of all examples the released models average 0.000432, 0.000569 and 0.000945. The paper's values sit at the 82nd, 87th and 86th percentile of the draws, inside the spread of what these weights score on a random 20 percent.
5. The shuffle test, and where the README command fails at 10 epochs. With the shuffle restored, the released code reaches 0.00045 to 0.00278 in 10 epochs (section 4) against 0.0052 to 0.0224 without it (section 2). Scored on their own training examples at 35 bars, the six 10-epoch README models are 24 to 44 times above repeat-last-bar on the ratio of means, against 20 to 40 times on their test examples. On the median per-example ratio they do better on train (35 to 60) than on test (49 to 127), and both are far above the threshold of 5 fixed in advance. At 10 epochs the README command has not fitted the very events it trains on. The released model is at 1.33 on those events, so the README command at 10 epochs did not produce it.
6. Calibration with known membership (declared in `SPEC.md` A7 before it was run). Our nine shuffled full models were trained on a known random 60 percent. They are only slightly better on their own training examples than on their own test examples (the ratio to repeat-last-bar on test is 0.85 to 1.23 times the ratio on train). Regrouped by the README split, they show the same README-test over README-train difference in the median ratio as the released model, often a larger one (for GDP events at 35 bars: 2.10, 1.56 and 1.53 against the released model's 1.44). By the rule fixed in advance this holds in all six rows (three horizons, all events and GDP), in three of them with 2 of 3 seeds. So that difference comes from which events the README splits hold, not from membership, and the membership table cannot tell how the released checkpoints were trained.
7. The 30-epoch test. Run to the end of its learning-rate schedule, the README command does fit, at all three horizons: 0.00066 to 0.00093 on test at 35 bars, 0.00068 to 0.00118 at 70 bars and 0.00113 to 0.00131 at 140 bars (section 3). The shuffle is therefore not the only way to the paper's error size, and step 5 is a statement about 10 epochs. On their own training examples at 35 bars the 30-epoch models stand at 2.7 to 3.2 times repeat-last-bar (full) and 1.8 to 2.5 times (text removed) on the ratio of means, against 24 to 44 times at 10 epochs and below the threshold of 5 fixed in advance. On the median per-example ratio they are better on train than on test (test over train 1.16 to 2.04). The released model is at 1.33 on the same examples: even at 30 epochs the README command has not fitted them as closely as the released model has.
8. Weight distance on final checkpoints (no forecast involved, one statistic of one module, `SPEC.md` A4 and A8). Root mean square change of the GPT-2 blocks from the public weights, 35 bars: released checkpoint 2.25e-4, closer to the public weights than every one of our 18 checkpoints. The nearest are two shuffled full runs (2.35e-4 and 2.47e-4). The other four shuffled runs stand at 3.18e-4 to 3.41e-4, the README runs at 3.82e-4 to 4.63e-4 at 10 epochs and at 3.99e-4 to 4.80e-4 at 30 epochs, each 30-epoch run 2 to 7 percent farther out than its 10-epoch run. This leans weakly toward the shuffle. It does not constrain a run with another learning rate or schedule.

What is a finding and what is a hypothesis
- Findings: the first commit shuffles without a seed and sets 10 epochs. The README command at 10 epochs does not fit its own training data and did not produce the released checkpoints. The same code reaches the paper's error size in 10 epochs with the shuffle, and in 30 epochs without it.
- Not determined: what the authors ran for the tables. Two candidates remain. Candidate A is an unseeded random split at 10 epochs, as in the first commit. The paper's test set was then never saved and cannot be rebuilt. Candidate B is the README split with more epochs than stated, or some other change that speeds up the fit. The paper's test set would then be the README test split.
- How the two compare: candidate A has the most direct support, since it is the default of the authors' first code commit (step 2). Candidate B is not excluded. The weight distance leans weakly toward A (step 8). Nothing else separates them. The error level of the released checkpoint does not, because candidate B allows any training length and most of our 30-epoch runs had their lowest validation error at the last epoch. The membership table does not (step 6). No record says what was run.
- The 30-epoch runs at 70 and 140 bars add nothing to that comparison. Both settings reach the paper's 140-bar error size in some seeds, and neither gives the paper's 70-bar text-removed cell (section 7).
- In decision D30 I had written that the evidence leans to candidate A on four grounds. The follow-up verification showed that two of the four do not discriminate. The bullet above is the corrected statement (decision D31).
- The shuffle flag changes two things at once, which events are in train and the order in which training sees them. I did not separate the two. The unmixed training order is the candidate cause of the slow fit.

Consequences
- Under candidate A no cell of Table 2 or Table 3 can be reproduced exactly from the release. Under candidate B the release still gives no command that produces those cells. Either way the published recipe is incomplete.
- Under candidate A a stand-alone evaluation with the original scripts draws a fresh random 20 percent, most of which a checkpoint trained by those scripts was trained or validated on. The released-checkpoint rows in section 2 would then be consistency with the paper, not a held-out score. Step 6 suggests the inflation from scoring trained examples is small for models of this kind.
- For the CEO's question the choice between the candidates does not matter. The text gives no dependable gain under either (sections 3 and 4).

Other differences between paper, documentation, code and data (all in `SPEC.md` section 7)
- Only the full model is released. The text-removed model is a commented-out path in `CAMEF/model/CAMEF.py`, switched on by a five-line patch and retrained. The code's own "No Textual Modality" path also drops the contrastive loss term and bypasses the fusion layer, which the table's flags do not say. The literal table-flag version was run as a variant (section 8).
- The paper's appendix describes a first training stage for MOMENT. The released `train.py` has none. The released checkpoints carry a MOMENT state that differs from the public weights in every block and is bit-identical across the three horizons. Our retrained arms start from that state. Public weights were run as a variant.
- The paper says RoBERTa's last layer is trainable. In the checkpoints RoBERTa is bit-identical to the public weights.
- Table 3 marks the text-removed row as keeping feature fusion. In the code neither form of the ablation does: the fusion layer is bypassed whenever the text is removed.
- Upstream's training loop never returns the model to training mode after the first per-epoch evaluation, so from epoch 2 on every retrained run, in both arms, trains without dropout. This is upstream's code used unchanged (found by the second verifier).
- The README labels the event folders in the wrong order, and the release has fewer events than paper Table 1 for five of six types (for example 178 FOMC events against 255). The series ends on 2024-04-17 and has 331,256 data rows, against "2024.06" and 331,257 points in Table 1.
- Every event is stamped 08:30. FOMC minutes are released at 14:00, so at 35 bars the whole target window of an FOMC event precedes the text. Kept as published in every row.
- The README split is by event type and depends on the directory listing order, which upstream does not fix. The same released checkpoint scores about 24 percent lower under name-sorted order than under the zip order at 35 and 70 bars.

## 7. Checks made before reading the 70-bar gap (brief, step 4)

- Article version and table: v2 of the arXiv paper, Table 3, read in the PDF. The quoted cells are confirmed. Table 3 prints Table 2's full-model values truncated to five decimals, not rounded.
- Sample counts: 1527 events inside the series range at 35 and 70 bars and 1526 at 140, so 305 test examples at every horizon under both splits. The 70-bar rows use the same events as the 35-bar rows.
- Scaling: one scaler per run, fitted on that run's train split, and scores stay in scaled units. The first verifier refitted the scaler from the raw file to 7e-11.
- Aggregation: mean of 31 batch means at every horizon. The plain mean over examples differs from it by up to 8 percent and changes no reading except the sign of the one level pair (70 bars, seed 1, shuffled).
- Initialization: the same recipe and seed for both arms of a pair (stage-1 MOMENT, public RoBERTa and GPT-2, randomly initialized projection layers). The two arms are still separate training runs.
- Named checkpoints: the 70 and 140 bar released rows use `CAMEF_SP500_Len70` and `CAMEF_SP500_Len140`, and every retrained run is scored with its own `best_model.pth` under the same forecast protocol.
- Result: the paper's 70-bar text-removed value of 0.00340 is produced by neither 10-epoch protocol. The README command gives 0.0127 to 0.0144 and the shuffled split gives 0.00057 to 0.00086. The 30-epoch runs give 0.00068 to 0.00118, with the text-removed error at 0.75, 1.51 and 0.82 times the full model's against 5.2 times in the paper, so by the rule fixed in advance (at least 2) the gap is present in 0 of 3 seeds. A gap of the paper's size (text removed 5.2 times the full model) appears in no seed of any setting. The largest ratio in a fitted run is 1.51. The largest of all is 2.4, in one run pair that has not fitted (README command at 10 epochs, seed 2).
- In the paper the 70-bar text-removed cell is higher than the 140-bar one (0.00340 against 0.00120). In every fitted run of ours it is the other way round: the 70-bar text-removed error is below the 140-bar one in every seed, under the shuffle and at 30 epochs. It is above it only in runs that have not fitted (README command at 10 epochs, seeds 0 and 1).

## 8. Other declared rows

All were declared in `SPEC.md` before they were run. None replaces a primary row.

| row | result | reading |
|---|---|---|
| Sorted listing order, released checkpoints | 0.00037219, 0.00048958, 0.00084098 at 35, 70, 140 bars | the listing order moves a deterministic checkpoint's score by up to 24 percent |
| Sorted listing order, retrained, 35 bars, seeds 0 to 2, 10 epochs | full 0.04324772, 0.01749337, 0.00637557. Text removed 0.01549863, 0.01287358, 0.00381899 | same failure as the zip order, text removed ahead in all three seeds |
| Public MOMENT weights ("release as is"), seed 0, 10 epochs | 35 bars 0.02583358 full and 0.00866104 text removed. 70 bars 0.03487527 and 0.00608295. 140 bars 0.00886450 and 0.00576416 | same failure, text removed ahead at all three horizons |
| Ablation with the contrastive term kept (literal table flags), 35 bars, seeds 0 to 2, 10 epochs | 0.00978367, 0.00531960, 0.01409741 | same error size as the primary text-removed arm |
| transformers 4.33.3 environment, released checkpoints | identical to the primary environment to the last digit | the 2 to 19 percent gap of the released rows is not a library effect |
| 10-epoch README checkpoints on their own train split, 35 bars, both arms, seeds 0 to 2 | ratio to repeat-last-bar 36.0, 43.7, 41.5 (full) and 24.0, 39.1, 36.1 (text removed), against 38.0, 40.1, 31.1 and 19.7, 33.3, 34.6 on test | at 10 epochs the README command does not fit its own training data |
| 30-epoch README checkpoints on their own train split, 35 bars, both arms, seeds 0 to 2 | ratio to repeat-last-bar 3.18, 2.94, 2.71 (full) and 2.20, 2.51, 1.78 (text removed), against 2.92, 2.47, 2.17 and 2.07, 2.57, 2.41 on test | at 30 epochs the README command fits its training data, though less closely than the released model (1.33 on the same examples) |
| Shuffled full checkpoints on their own train and validation splits, all horizons | ratio on own test is 0.85 to 1.23 times the ratio on own train | a model of this kind is only slightly better on examples it was trained on |

## 9. Failures and nulls kept on record

- The README protocol at the published 10 epochs is a failed reproduction at every horizon, in the primary arms and in every variant of it.
- The shuffled protocol gives no determined direction at 35 and 140 bars and the opposite direction at 70 bars.
- The 30-epoch extension gives no determined direction at any of the three horizons. At 140 bars the full model is ahead in all three seeds, with one seed beyond two standard errors where the rule asks for two.
- The wrong-text check is a null in 18 of 18 evaluations on our shuffled models. It is also a null in 18 of 18 evaluations on the 30-epoch models.
- One training job was cancelled by me and rerun: job 2190649 landed on a node whose GPU ran at a throttled clock (44 seconds per step). Its replacement is job 2191755. The cancelled job produced no epoch and no number.
- One number in a table I handed to the first verifier was mistyped (a 140-bar MAE under the sorted order). The verifier caught it. No reported MSE was affected.
- Three of my readings were stronger than the evidence, and the second verifier said so. A bound I had rounded (11 for 10.7). A statement that the released model shows "no train-against-test gap", which holds only on the ratio of means (section 6, step 3). And tallies over nine shuffled pairs as if they were nine independent test sets, when the 35 and 70 bar pairs of a seed share one split. All three are corrected in this report and recorded in decision D27.
- A fourth was corrected by a run of my own. The interim version of this report (2026-11-24 06:42) localized the failure to the shuffle flag alone and said the code reaches the paper's error size only with it. Only 10 epochs had been tried without the shuffle at that point. The 30-epoch runs showed the statement was too strong (decision D29).
- The second follow-up corrected five statements about the last runs (decision D33). That a 140-bar lead of the full model is "absent" under the shuffled split, when two of its three seeds have it. That the 30-epoch 140-bar row is the nearest to the paper's pair, when two shuffled seeds are as near in level. That cells of the paper are matched only under the 30-epoch extension. That the released 140-bar checkpoint's response to the wrong text is a sign of content use, without saying it may be recall of trained pairs. And an observation that a text-removed run passes the paper's 70-bar value while it is still fitting, which is true of every run and says nothing about the paper. It is removed.
- The follow-up verification narrowed four more (decision D31). That the evidence "leans to" the unseeded shuffle on four grounds, when two of them do not discriminate. That a deterministic evaluation argues against the README split, when the release holds fewer events than the paper's table and so argues nothing. That the released weights "sit with the shuffled runs" on weight distance, which is true of two of six shuffled runs. And that retrained models are as bad on their training events as on test events, which holds on the ratio of means and not on medians.

## 10. Uncertainty

- Three seeds per pair. By the rule fixed in advance they establish the paper's direction at no horizon in either fitted setting, and I did not add seeds after seeing the numbers. More seeds are the obvious follow-up and are listed in section 15.
- At 140 bars the runs lean in the paper's direction, and nothing is established. The full model is ahead in 5 of the 6 fitted runs: all three seeds at 30 epochs (0.8, 2.5 and 11.8 percent) and two of three under the shuffle (19 and 5 percent). The third shuffled seed is 24 percent behind, at 4 standard errors. With no true difference, 5 or more of 6 runs in the paper's direction happen about one time in nine (7 in 64, taking the runs as independent), and three of three on one test set one time in eight. Beyond two standard errors one run is ahead and one is behind, and the one ahead is barely so (z -2.10). The released 140-bar checkpoint also loses 5 to 8 percent with the wrong text, which is either use of content or recall of trained pairs (section 5). Our own 140-bar models do not respond to the wrong text. This is not evidence of an effect, and it is not evidence of none.
- The text-removed model is a reconstruction: the authors' commented path, the stage-1 MOMENT weights recovered from the release, and seeds of ours. Whether the paper's ablation was built this way is not recorded.
- What the authors ran for the tables is not known. This report names two candidates and cannot choose between them.
- Each shuffled seed is a different test set, so differences between seeds mix training randomness with the draw of the test set. The 30-epoch rows of a horizon share one test set, so there the differences between seeds are training randomness alone.
- In 15 of the 18 30-epoch runs the lowest validation error came at the last epoch, so most of them had probably not finished improving. "Fitted" in this report means near the paper's error size, not converged. For the 30-epoch runs it is the threshold fixed in advance (below 5 times repeat-last-bar). One shuffled model called fitted here is just inside it (70 bars, seed 0, 4.97 times).
- The stage-1 MOMENT weights were trained by the authors on windows of their own train split. Some of our test windows were probably among them, for both arms alike.
- The z values treat a fitted model as fixed. They say how sure the sign is on that run's test examples, not how sure it is across training runs. Two arms with the same seed are separate training runs that see the same split.
- The 35 and 70 bar shuffled pairs of a seed share their split, so the shuffled evidence rests on three test sets at 35 and 70 bars and three more at 140 bars.

## 11. Compute actually used

- Backend: Unity only, partition `gpu`, GTX 1080 Ti, one GPU per job, Slurm account `pi_andrewlan_umass_edu` (authorized by the CEO on 2026-11-23). Colab was never used and no units were spent. The local GPU was not used.
- GPU-hours allocated: 376.4 on GTX 1080 Ti, by Slurm accounting. Of that, 117.3 for the 33 README-protocol training runs at 10 epochs, 59.4 for the 18 shuffled-split training runs, 183.1 for the 18 README-protocol training runs at 30 epochs (62.9 at 35 bars and 120.2 at 70 and 140 bars), 16.0 for 108 evaluation jobs and one smoke test, and 0.5 for one cancelled job.
- Time per run: a 10-epoch training run takes 3.0 to 4.4 hours including its final export (about 20 minutes per epoch, whatever the horizon). A 30-epoch run takes 9.1 to 11.1 hours. An evaluation job takes 5 to 24 minutes.
- Queue wait: a few seconds to 17 minutes. The last twelve evaluations were submitted early and held by a Slurm dependency until their training jobs had ended. Wall time was never used as GPU time. `COMPUTE_LEDGER.md` separates queue wait, preprocessing, evaluation and training per group of jobs.
- Peak GPU memory, as the run logs report it: 3.6 to 3.7 GB in training and 4.5 GB in evaluation. Everything fits a GTX 1080 Ti (11 GB).
- Cached counterfactual texts: sufficient. Every event in the S&P 500 range has its summary and exactly ten counterfactual files. No LLM generation was run.
- The brief's planning estimate was 1 to 2 elapsed days for the first horizon. Measured: the first 35-bar pair was complete 3 hours 50 minutes after submission, and all three horizons under both 10-epoch protocols within 9 hours. The 30-epoch extension took two more rounds of about 11 hours each.

## 12. What the result supports

- Agreement with released weights: yes, in the limited sense of sections 2 and 6. The released checkpoints give the paper's error size on this population.
- Incremental information from event text: not supported. The retrained pair meets the rule fixed in advance at no horizon in either fitted setting, the largest published gap does not appear, and our fitted models are indifferent to which announcement they read (36 of 36 wrong-text evaluations). The one model that responds is the authors' released 140-bar checkpoint, which loses 5 to 8 percent with the wrong text. That may be recall of the text and window pairs it was trained on and not use of content (section 5).
- A gain from the broader multimodal architecture: not established. Its one sign is at 140 bars, where the full model is ahead in 5 of the 6 fitted runs (all three seeds at 30 epochs by 1 to 12 percent, two of three under the shuffle by 5 and 19 percent) without depending on which announcement it reads. Neither setting meets the rule fixed in advance, the sixth run is 24 percent behind, and 5 of 6 by chance is about one time in nine. Both arms, and the released model, are worse than repeating the last bar on every test set, by a factor of 1.3 or more.
- How close a retrained model comes to each cell of the paper. Our test error over the paper's value, range over the three seeds:

| cell | paper | README split, 30 epochs | shuffled split, 10 epochs |
|---|---|---|---|
| 35 bars, full | 0.00048860 | 1.41 to 1.90 | 0.93 to 1.76 |
| 35 bars, text removed | 0.00074 | 0.89 to 1.10 | 0.75 to 1.33 |
| 70 bars, full | 0.00064780 | 1.21 to 1.51 | 1.18 to 2.87 |
| 70 bars, text removed | 0.00340 | 0.20 to 0.35 | 0.17 to 0.25 |
| 140 bars, full | 0.0010756 | 1.05 to 1.21 | 0.94 to 2.58 |
| 140 bars, text removed | 0.00120 | 1.06 to 1.09 | 1.05 to 1.86 |

- The shuffled runs are scored on other test sets than the README runs, one per seed. The one cell no fitted run comes near is the 70-bar text-removed value. Under the 30-epoch extension no retrained model, with or without text, reaches the released checkpoint on the same examples.

## 13. Shared lineage with GS-FUSE (lead 1)

- Same GitHub owner and the same benchmark. The five series files that both releases ship (`SP500.csv`, `INDU.csv`, `NASDAQ.csv`, `USGG1M.csv`, `USGG5YR.csv`) have identical sha256 values in my `ASSETS.md` and in lead 1's. `SP500.csv` covers 2008-01-02 09:30 to 2024-04-17 16:15. CAMEF also ships `RTY.csv`.
- Lead 1 compared the event folders against my manifest and reports that event types 1 to 6 are the same files byte for byte in both releases (27,973 paths), with three sent-report files named differently. GS-FUSE adds six folders of news articles. I did not repeat that comparison.
- So the two reproductions share the bar series and the official announcement texts. Two successes on S&P 500 would not have been independent evidence. The two data releases were kept apart throughout: this work read only CAMEF's `dataset.zip`.
- The MOMENT backbone file is shared on Unity (`shared/hf_pinned`, one writer, hash checked).

## 14. What none of this shows

Nothing here bears on whether earnings-release content predicts EventTSLM's daily post-event target. CAMEF's task is intraday index levels after macro announcements, scored in z-scored levels on a benchmark whose published recipe does not produce its published table.

## 15. Recommendation

1. Do not transplant CAMEF's text component into EventTSLM on the strength of Table 3. The published gap is not reproducible from the release, and on the authors' own code the text path gives no dependable gain.
2. If the CEO wants the sign settled, the experiment is more seeds on one fixed test split. The cleaner design is now the README split at 30 epochs, where every seed and the released checkpoint share the same 305 test examples: 10 seeds per arm at one horizon is about 200 GPU-hours on the same nodes. The horizon where it would say most is 140 bars, the one cell where all three seeds agree in sign. The cheaper design is the shuffled split at 10 epochs on a single saved split, about 65 GPU-hours. I ran neither, because the specification fixed three seeds before any score. Such a study would say whether carrying the text path through training helps. It would not change the advice on announcement content, which the wrong-text check already answers. My expectation, stated as an expectation, is a small or null difference at 35 and 70 bars and at most a few percent at 140 bars.
3. One question to the authors would settle what this report can only infer: how many epochs, with the shuffle on or off and with which seed the released checkpoints and the text-removed row of Table 3 were trained. I sent nothing, as the brief requires. Whether to ask is the CEO's choice.
4. Whatever is tested next in this family should carry a repeat-last-bar row and a wrong-text row from the start. Both are cheap, and here both changed the reading more than the ablation did.

## 16. Map of directories, commits and sessions

- Codebase: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef`, a clone of upstream. Push is disabled. Branch `repro/camef` (HEAD `ad2469d`) holds the wrappers in `eventtslm_repro\` on top of upstream `bd31b0c`. Branch `repro/camef-notext` (`ceea3dc`) is the text-removed tree, from patch `a6b7887`. Branch `repro/camef-notext-cl` (`ffca271`) is the variant that keeps the contrastive term. Local commits only.
- How to recreate every reported number: `eventtslm_repro\README.md` in the codebase.
- Evidence on the laptop: `reproduce_camef\_local\evidence\` (untracked, per-example outputs and cluster logs of every run).
- Records: `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduction_coordination\camef\` with `SPEC.md` (version 1 and amendments A1 to A8), `DECISIONS.md` (D01 to D33), `PORTFOLIO.md`, `JOBS.md` (U001 to U184), `RUN_LEDGER.md`, `COMPUTE_LEDGER.md`, `DATA_EXPOSURE.md`, `ASSETS.md`, `WORKERS.md`, `STATUS.md`, `reports\` (the verification reports and the numbers handed to the verifiers) and `prompts\` (the verifier briefs).
- Unity: `/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro/camef/` (code trees, runs, logs, and the checkpoints of every training run, 337 GB). The workspace expires 2026-12-08 and is left for the orchestrator to release. The retrained checkpoints exist only there (two files of 2.4 GB per run).
- Session: Claude Code session "[RESEARCH LEAD 2 CAMEF] EventTSLM_2026.11.23", id `bfa5b1c9-8a36-4039-9b84-e7cb26dc1318`. Workers: one web-fetch assistant and two independent verifiers (Opus, high effort, the second with two follow-up passes), all ordinary subagents. No persistent Scientist session was used.

## 17. Waiting on the CEO

- Nothing blocks this report. Open choices: whether to run a seed study (recommendation 2), whether to put the provenance question to the authors (recommendation 3), and whether the retrained checkpoints on Unity should be kept beyond the workspace's expiry on 2026-12-08. The per-example outputs and logs of every run are already on the laptop. Nothing was pushed, published or sent to the authors.
