# Lead's reported numbers, addendum: released full model against retrained text-removed model (2026-11-24 06:01)

This comparison was declared in SPEC section 9 ("Paper-style: released full checkpoint against retrained text-removed"). It was left out of `lead_numbers_retrained.md` by oversight and is added here for the same verifier. Units and aggregation as in that file: batch-mean MSE in z-scored index levels. The paired z is on per-example squared errors (released minus text removed), with examples grouped by announcement date. Runs: released `e{L}_full_zip` against `t{L}_notext_zip_s{s}_stage1` (README protocol), and released `e{L}_full_zip_shuf_s{s}` against `t{L}_notext_zip_s{s}_stage1_shuf` (shuffled split).

| protocol | horizon | seed | released full | retrained text removed | released against text removed | paired z by date | examples where released is better |
|---|---|---|---|---|---|---|---|
| README | 35 | 0 | 0.00047297 | 0.00630991 | -92.5% | -7.08 | 95.7% |
| README | 35 | 1 | 0.00047297 | 0.01066502 | -95.6% | -9.86 | 95.1% |
| README | 35 | 2 | 0.00047297 | 0.01099868 | -95.7% | -12.69 | 94.1% |
| README | 70 | 0 | 0.00063260 | 0.01390622 | -95.5% | -14.14 | 97.4% |
| README | 70 | 1 | 0.00063260 | 0.01436064 | -95.6% | -10.74 | 95.7% |
| README | 70 | 2 | 0.00063260 | 0.01270970 | -95.0% | -8.78 | 94.1% |
| README | 140 | 0 | 0.00086787 | 0.00649351 | -86.6% | -6.98 | 90.8% |
| README | 140 | 1 | 0.00086787 | 0.00635486 | -86.3% | -5.83 | 92.5% |
| README | 140 | 2 | 0.00086787 | 0.01540142 | -94.4% | -9.05 | 93.8% |
| shuffled | 35 | 0 | 0.00044628 | 0.00055255 | -19.2% | -1.60 | 54.1% |
| shuffled | 35 | 1 | 0.00048486 | 0.00098505 | -50.8% | -3.28 | 54.1% |
| shuffled | 35 | 2 | 0.00047808 | 0.00089102 | -46.3% | -4.92 | 55.7% |
| shuffled | 70 | 0 | 0.00062536 | 0.00056843 | +10.0% | +0.79 | 53.4% |
| shuffled | 70 | 1 | 0.00072169 | 0.00076104 | -5.2% | -0.75 | 53.8% |
| shuffled | 70 | 2 | 0.00057282 | 0.00086347 | -33.7% | -3.24 | 49.5% |
| shuffled | 140 | 0 | 0.00090060 | 0.00125441 | -28.2% | -2.02 | 56.4% |
| shuffled | 140 | 1 | 0.00124323 | 0.00128362 | -3.1% | -0.58 | 55.4% |
| shuffled | 140 | 2 | 0.00123405 | 0.00223325 | -44.7% | -6.62 | 81.0% |

K15. Lead's claims to check
- Under the README protocol the released full checkpoint is 86 to 96 percent below the retrained text-removed arm at every horizon and seed.
- Under the shuffled split the released full checkpoint is below the retrained text-removed arm in 8 of the 9 horizon and seed pairs, and beyond two standard errors (grouped by date) in 5 of them: 35 bars seeds 1 and 2, 70 bars seed 2, 140 bars seeds 0 and 2.
- The lead does not read this as a controlled comparison. The released checkpoint comes from a different training run whose train set is unknown and which, by claims K10 and K11, most likely contained most of these test examples. The verifier is asked to check the arithmetic and the identity of examples and targets, and to say whether the evidence in the files supports or contradicts that caveat.
