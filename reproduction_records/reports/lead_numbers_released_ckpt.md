# Lead's reported numbers: released full-model checkpoints (2026-11-23 21:25)

These are the numbers Research Lead 2 reports for the released CAMEF checkpoints on S&P 500. They are for the independent verifier to check. Units are squared and absolute errors of z-scored index levels, as upstream reports them.

"batch mean" is upstream's aggregation: the mean over batches of 10 (in file order, last batch short) of the batch's mean error. "example mean" is the plain mean over all elements.

| run name | horizon | listing order | n | batches | MSE batch mean | MSE example mean | MAE batch mean | MAE example mean |
|---|---|---|---|---|---|---|---|---|
| e35_full_zip | 35 | zip (primary) | 305 | 31 | 0.0004729724390061357 | 0.00047900873240403424 | 0.014953367893976853 | see recomputed.json |
| e35_full_sorted | 35 | sorted (sensitivity) | 305 | 31 | 0.0003721935251006402 | 0.00037715592092781323 | 0.01421019182314984 | see recomputed.json |
| e70_full_zip | 70 | zip (primary) | 305 | 31 | 0.000632598224595974 | 0.00064244720435498 | 0.016962354784855298 | see recomputed.json |
| e70_full_sorted | 70 | sorted (sensitivity) | 305 | 31 | 0.0004895803062577352 | 0.000495515697717623 | 0.01608596577691279 | see recomputed.json |
| e140_full_zip | 140 | zip (primary) | 305 | 31 | 0.0008678698269153418 | 0.0008793375794829861 | 0.019949857544668093 | see recomputed.json |
| e140_full_sorted | 140 | sorted (sensitivity) | 305 | 31 | 0.0008409772584284418 | 0.0008528814416619715 | 0.02021016723191978 (corrected 2026-11-23 21:28 after the verifier found the first entry, 0.02021019, was a typing slip of the lead) | see recomputed.json |

Paper values quoted by the lead (arXiv 2502.04592v2, Table 2, CAMEF, SP500): MSE 0.00048860, 0.00064780, 0.0010756 and MAE 0.0154050, 0.0178691, 0.0210284 at 35, 70 and 140 bars. Table 3 prints the same full model as 0.00048, 0.00064, 0.00107.

Lead's claims to check
1. The batch-mean MSE and MAE above equal what upstream's own README command printed (the `Evaluation results:` line in each cluster log) and equal `upstream_mse` and `upstream_mae` in `meta.json`.
2. Under the zip order the released checkpoint's batch-mean MSE is 3.20 percent below the paper at 35 bars, 2.35 percent below at 70 and 19.31 percent below at 140. Under the sorted order it is 23.82, 24.42 and 21.81 percent below. Five-decimal rounding does not explain any of these.
3. A forecast that repeats the last input bar (each of the four channels held at its last input value for the whole horizon) scores lower than the released model on the same examples and in the same units. Batch-mean MSE of that forecast: 0.00031692 (35, zip), 0.00035484 (70, zip), 0.00059425 (140, zip), 0.00021718 (35, sorted), 0.00027105 (70, sorted), 0.00049803 (140, sorted).
4. The test set under either order is 106 GDP, 125 FOMC and 74 CPI events (types 3, 4 and 5), 305 in all.
5. Under the zip order, 61 of the 305 test examples have a train example with the identical numeric window (same origin row). Under the sorted order, 72.
6. Scaler under the zip order at 35 bars: mean about 2379.80, 2381.19, 2378.38, 2379.80 and scale about 1298.14, 1298.83, 1297.45, 1298.15 for Open, High, Low, Close.
