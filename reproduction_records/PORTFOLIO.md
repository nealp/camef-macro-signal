# CAMEF reproduction: portfolio

One question, tracked as pairs. Each pair is the full model against the text-removed variant on S&P 500 at one horizon. Paper values are from arXiv 2502.04592v2 Table 3 (five decimals) and Table 2 (full model, more digits). Observed values are filled only from saved per-example outputs after `SPEC.md` exists.

Evidence levels (campaign brief section 5)
- L1: released-checkpoint evaluation
- L2: retraining a published configuration
- L3: independent verification of the comparison against its specified control

Last update: 2026-11-24 23:11.

## Pairs under the README protocol (primary, frozen in SPEC version 1)

Observed values are upstream's batch-mean MSE, recomputed from saved per-example outputs, zip listing order, 305 test examples. Retrained values are the mean of seeds 0, 1, 2 with the three seeds in brackets.

| pair | arm | paper MSE | observed MSE | source of our number | state | level reached |
|---|---|---|---|---|---|---|
| 35 bars | full, released | 0.00048 (Table 2: 0.00048860) | 0.00047297 | released `CAMEF_SP500_Len35/best_model.pth`, job 2190644 | verified, CONFIRMED WITH NOTES. Not a held-out score (SPEC A5) | L1 and L3 for the number, with that reading |
| 35 bars | full, retrained | same | 0.01164199 (0.01207578, 0.01288838, 0.00996180) | jobs 2190647, 2191755, 2190651 | done, verified (CONFIRMED WITH NOTES, D27) | L2 |
| 35 bars | text removed | 0.00074 | 0.00932454 (0.00630991, 0.01066502, 0.01099868) | jobs 2190646, 2190648, 2190650 | done, verified (CONFIRMED WITH NOTES, D27) | L2 |
| 70 bars | full, released | 0.00064 (Table 2: 0.00064780) | 0.00063260 | job 2190654 | verified, same reading | L1 and L3 |
| 70 bars | full, retrained | same | 0.01657148 (0.02213389, 0.02236996, 0.00521057) | jobs 2190740, 2190744, 2190746 | done, verified (CONFIRMED WITH NOTES, D27) | L2 |
| 70 bars | text removed | 0.00340 | 0.01365886 (0.01390622, 0.01436064, 0.01270970) | jobs 2190739, 2190743, 2190745 | done, verified (CONFIRMED WITH NOTES, D27) | L2 |
| 140 bars | full, released | 0.00107 (Table 2: 0.0010756) | 0.00086787 | job 2190656 | verified, same reading | L1 and L3 |
| 140 bars | full, retrained | same | 0.00836013 (0.00708478, 0.01101505, 0.00698057) | jobs 2190742, 2190748, 2190750 | done, verified (CONFIRMED WITH NOTES, D27) | L2 |
| 140 bars | text removed | 0.00120 | 0.00941659 (0.00649351, 0.00635486, 0.01540142) | jobs 2190741, 2190747, 2190749 | done, verified (CONFIRMED WITH NOTES, D27) | L2 |

Outcome of the primary rows: failed reproduction of Table 3 under the README command at the published 10 epochs (decisions D18, D21, D22). Neither arm reaches the paper's scale and the arms cannot be ranked. Decision D29 restates the localization: the same command reaches that scale at all three horizons when it runs for 30 epochs (next section, decisions D29 and D32), so the failure at 10 epochs is one of fitting speed and not of the split alone.

## Pairs under the README protocol run for 30 epochs (labeled extension, SPEC A4 addition 1 and A8 addition 9)

Same 305 README test examples as the primary rows. Everything as in the primary rows except 30 epochs instead of 10.

| pair | seed | full retrained | text removed | full against text removed | paired z by date | state |
|---|---|---|---|---|---|---|
| 35 bars | 0 | 0.00092737 | 0.00065604 | +41.4% | +3.53 | done, jobs 2199177 and 2199176, verified in the follow-up (CONFIRMED WITH NOTES, D31) |
| 35 bars | 1 | 0.00078245 | 0.00081547 | -4.0% | -0.31 | done, jobs 2199179 and 2199178, verified in the follow-up (CONFIRMED WITH NOTES, D31) |
| 35 bars | 2 | 0.00068753 | 0.00076522 | -10.2% | -1.18 | done, jobs 2199181 and 2199180, verified in the follow-up (CONFIRMED WITH NOTES, D31) |
| 70 bars | 0 | 0.00091741 | 0.00068415 | +34.1% | +5.30 | jobs 2218914 and 2218913, done, verified in the second follow-up (CONFIRMED WITH NOTES, D33) |
| 70 bars | 1 | 0.00078196 | 0.00118234 | -33.9% | -3.26 | jobs 2218916 and 2218915, done, verified in the second follow-up (CONFIRMED WITH NOTES, D33) |
| 70 bars | 2 | 0.00097782 | 0.00080633 | +21.3% | +2.19 | jobs 2218918 and 2218917, done, verified in the second follow-up (CONFIRMED WITH NOTES, D33) |
| 140 bars | 0 | 0.00130126 | 0.00131187 | -0.8% | -0.12 | jobs 2218920 and 2218919, done, verified in the second follow-up (CONFIRMED WITH NOTES, D33) |
| 140 bars | 1 | 0.00125481 | 0.00128718 | -2.5% | -0.60 | jobs 2218922 and 2218921, done, verified in the second follow-up (CONFIRMED WITH NOTES, D33) |
| 140 bars | 2 | 0.00112643 | 0.00127783 | -11.8% | -2.10 | jobs 2218924 and 2218923, done, verified in the second follow-up (CONFIRMED WITH NOTES, D33) |

Outcome at 35 bars (decision D29)
- Both arms are fitted: 2.1 to 2.9 times repeat-last-bar, against 20 to 40 times at 10 epochs. The text-removed arm is at 0.89 to 1.10 times the paper's text-removed cell. The full arm is at 1.41 to 1.90 times the paper's full cell.
- Direction by the A6 rule: not determined by three seeds.
- The released checkpoint is 28 to 42 percent below the retrained text-removed arm and 31 to 49 percent below the retrained full arm on the same examples.

Outcome at 70 and 140 bars (decision D32, readings fixed in SPEC A8 before the runs)
- Both arms are fitted at both horizons: 1.9 to 3.3 times repeat-last-bar at 70 bars and 1.9 to 2.2 times at 140 bars.
- Direction at 70 bars by the A6 rule: not determined by three seeds. The means of the two arms differ by 0.2 percent.
- Direction at 140 bars by the A6 rule: not determined by three seeds. The full model is ahead in all three seeds (0.8, 2.5 and 11.8 percent) with z beyond 2 in one seed, where the rule asks for two. With the shuffled pairs it is ahead in 5 of 6 runs at 140 bars, which the verifier puts at about 11 percent under no difference (D33).
- The paper's 70-bar gap (text removed 5.2 times the full model) is present in 0 of 3 seeds: 0.75, 1.51 and 0.82 times.
- The released checkpoint is below both retrained arms in all 12 comparisons (7.5 to 46.5 percent).

## Pairs under the original-script protocol (shuffled split, labeled variant, SPEC A5 and A6)

Each seed has its own random test set of 305 examples. Not the paper's test set, which was never saved.

| pair | seed | full retrained | text removed | full against text removed | paired z by date | state |
|---|---|---|---|---|---|---|
| 35 bars | 0 | 0.00086137 | 0.00055255 | +55.9% | +3.75 | done, verified (CONFIRMED WITH NOTES, D27) |
| 35 bars | 1 | 0.00045417 | 0.00098505 | -53.9% | -3.19 | done, verified (CONFIRMED WITH NOTES, D27) |
| 35 bars | 2 | 0.00049905 | 0.00089102 | -44.0% | -4.35 | done, verified (CONFIRMED WITH NOTES, D27) |
| 70 bars | 0 | 0.00186075 | 0.00056843 | +227.3% | +8.24 | done, verified (CONFIRMED WITH NOTES, D27) |
| 70 bars | 1 | 0.00076645 | 0.00076104 | +0.7% | -0.15 | done, verified (CONFIRMED WITH NOTES, D27) |
| 70 bars | 2 | 0.00125576 | 0.00086347 | +45.4% | +5.13 | done, verified (CONFIRMED WITH NOTES, D27) |
| 140 bars | 0 | 0.00101202 | 0.00125441 | -19.3% | -1.28 | done, verified (CONFIRMED WITH NOTES, D27) |
| 140 bars | 1 | 0.00122476 | 0.00128362 | -4.6% | -0.89 | done, verified (CONFIRMED WITH NOTES, D27) |
| 140 bars | 2 | 0.00277802 | 0.00223325 | +24.4% | +4.04 | done, verified (CONFIRMED WITH NOTES, D27) |

Jobs: 35 bars 2196505 to 2196510, 70 bars 2202278 to 2202283, 140 bars 2202284 to 2202289. Level reached: L2 with independent verification (L3 for the comparison against its control). The 35 and 70 bar pairs of a seed share one split.

Outcome by the rule fixed in A6 (decisions D23 and D25)
- All 18 runs reach the paper's error scale (0.00045 to 0.00278).
- 35 bars: direction not determined by three seeds.
- 70 bars: "contradicts the paper's direction" on upstream's aggregate, with seed 1 level, and "not determined" on the held-out part. The paper's fivefold gap appears in no seed.
- 140 bars: direction not determined by three seeds.

## Declared sensitivity and variant rows

- Sorted listing order, released checkpoints: 0.00037219, 0.00048958, 0.00084098 at 35, 70 and 140 bars. Retrained at 35 bars, seeds 0 to 2: full 0.04324772, 0.01749337, 0.00637557 and text removed 0.01549863, 0.01287358, 0.00381899.
- "Release as is" (public MOMENT weights), seed 0: 35 bars 0.02583358 full and 0.00866104 text removed, 70 bars 0.03487527 and 0.00608295, 140 bars 0.00886450 and 0.00576416.
- Table-flag reading of the ablation (contrastive term kept), 35 bars, seeds 0 to 2: 0.00978367, 0.00531960, 0.01409741.
- transformers 4.33.3 environment for the released checkpoints: identical numbers to the last digit.
- 30 epochs under the README protocol: moved to its own section above.

## Separately labeled diagnostics (not part of the pair rows)

| label | what | state |
|---|---|---|
| DIAG-persistence | repeat-last-bar forecast on the same test examples in the same units | done. Lower than every model in every row of this file |
| DIAG-split | sensitivity of the released checkpoint's score to the listing order | done for the two declared orders |
| DIAG-perm-released | released checkpoints with another example's announcement text (18 evaluations) | done. -6.7 to +4.0 percent at 35 bars, -1.1 to +6.1 at 70, +4.7 to +8.4 at 140 |
| DIAG-drift | distance of GPT-2 weights from the public weights, released against ours | done (decision D17) |
| DIAG-membership | released checkpoints on the README train, test and validation splits, and over 20,000 random 20 percent draws | done. No train-against-test gap. Paper values at the 82nd, 87th and 86th percentile of the draws |
| DIAG-overlap | shuffled pairs split by whether the test date also occurs in train | done at all horizons. Same sign on both parts in 7 of 9 pairs, different in the two level pairs (70 and 140 bars, seed 1) |
| DIAG-perm-retrained | our shuffled full checkpoints with another example's text | done at all horizons (18 evaluations). -9.6 to +5.8 percent, paired z between -1.78 and +1.83 |
| DIAG-own-split | README-protocol and shuffled checkpoints on their own train and validation splits (SPEC A7 addition 8) | done (decision D28). README-protocol models are 24 to 44 times above repeat-last-bar on their own train split. Models of known random membership show the same README-test over README-train difference as the released checkpoint |
| DIAG-perm-e30 | 30-epoch full checkpoints on the README test split with another example's text (SPEC A8 addition 10) | done at all three horizons. 35 bars (decision D30, verified in the follow-up): -1.6 to +3.5 percent, paired z between -0.45 and +0.86. 70 and 140 bars (decision D32, verified in the second follow-up): -1.7 to +1.9 percent, paired z between -0.81 and +0.58 |
| DIAG-own-train-e30 | 30-epoch checkpoints at 35 bars on the README train split (SPEC A8 addition 11) | done (decision D30, verified in the follow-up). Ratio to repeat-last-bar on train 2.7 to 3.2 (full) and 1.8 to 2.5 (text removed), against 24 to 44 at 10 epochs and 1.33 for the released checkpoint |
| DIAG-drift-final | GPT-2 weight distance from the public weights for final checkpoints at 35 bars (10 epochs, 30 epochs, shuffled) beside the released one | done (decision D30). Released 2.25e-4, shuffled 10-epoch runs 2.35e-4 to 3.41e-4, README runs 3.82e-4 to 4.63e-4 at 10 epochs and 3.99e-4 to 4.80e-4 at 30 epochs |

## Next decisions

- The verifier's follow-up on the own-split exports, the 35-bar 30-epoch runs and the wave 11 evaluations is done: CONFIRMED WITH NOTES, notes adopted in decision D31.
- The 70 and 140 bar 30-epoch runs and their wrong-text check are read and recorded (decision D32). The second short follow-up went to the verifier at 23:04 on 2026-11-24. No further run is planned. The verifier's verdict is in: CONFIRMED WITH NOTES, notes adopted in decision D33. The report and the pitch are final. The campaign is closed.
