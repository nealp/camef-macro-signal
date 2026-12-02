# Verification: released CAMEF checkpoints on S&P 500 (six evaluations)

VERDICT: CONFIRMED WITH NOTES. Every number and all six claims reproduce from the saved files and the raw data with my own code, except one transcription slip in the lead's table (e140_full_sorted MAE printed as 0.02021019, the true value is 0.0202101672, which rounds to 0.02021017).

Verifier: independent Opus subagent, CPU only, no network, no model run. Date 2026-11-23.
Scripts (mine, written from `dataloader.py`, none of the lead's code read or imported): `reports/verifier_work/split_rebuild.py`, `check_runs.py`, `diffs_and_example.py`, `bsearch_check.py`. Their outputs: `split_rebuild.json`, `check_runs.json`.

## 1. Recomputed numbers beside the lead's

All values float64. "batch" is the mean of per-batch means over batches of 10 in file order (31 batches, the last of 5). "example" is the plain mean over all elements. Upstream's printed value is the `Evaluation results:` line of each cluster log, and it equals `upstream_mse` / `upstream_mae` in `meta.json` to every printed digit in all six runs.

| run | quantity | mine | lead | abs diff |
|---|---|---|---|---|
| e35_full_zip | MSE batch | 0.0004729724390061358 | 0.0004729724390061357 | 1.1e-19 |
| e35_full_zip | MSE example | 0.0004790087324040342 | 0.00047900873240403424 | 5.4e-20 |
| e35_full_zip | MAE batch | 0.014953367893976853 | 0.014953367893976853 | 0 |
| e35_full_zip | MAE example | 0.01504232123446099 | 0.015042321234460986 (recomputed.json) | 3.5e-18 |
| e35_full_zip | persistence MSE batch | 0.0003169213106842553 | 0.00031692 | 1.3e-09 (rounding) |
| e35_full_sorted | MSE batch | 0.00037219352510064015 | 0.0003721935251006402 | 5.4e-20 |
| e35_full_sorted | MSE example | 0.00037715592092781323 | 0.00037715592092781323 | 0 |
| e35_full_sorted | MAE batch | 0.014210191823149839 | 0.01421019182314984 | 1.7e-18 |
| e35_full_sorted | MAE example | 0.014333927577436251 | 0.014333927577436251 (recomputed.json) | 0 |
| e35_full_sorted | persistence MSE batch | 0.0002171789896804947 | 0.00021718 | 1.0e-09 (rounding) |
| e70_full_zip | MSE batch | 0.000632598224595974 | 0.000632598224595974 | 0 |
| e70_full_zip | MSE example | 0.00064244720435498 | 0.00064244720435498 | 0 |
| e70_full_zip | MAE batch | 0.0169623547848553 | 0.016962354784855298 | 3.5e-18 |
| e70_full_zip | MAE example | 0.01716690974359918 | 0.01716690974359918 (recomputed.json) | 0 |
| e70_full_zip | persistence MSE batch | 0.00035483721502607484 | 0.00035484 | 2.8e-09 (rounding) |
| e70_full_sorted | MSE batch | 0.0004895803062577353 | 0.0004895803062577352 | 1.1e-19 |
| e70_full_sorted | MSE example | 0.0004955156977176229 | 0.000495515697717623 | 1.1e-19 |
| e70_full_sorted | MAE batch | 0.016085965776912788 | 0.01608596577691279 | 3.5e-18 |
| e70_full_sorted | MAE example | 0.016208844989938357 | 0.016208844989938357 (recomputed.json) | 0 |
| e70_full_sorted | persistence MSE batch | 0.00027105098575222697 | 0.00027105 | 9.9e-10 (rounding) |
| e140_full_zip | MSE batch | 0.0008678698269153418 | 0.0008678698269153418 | 0 |
| e140_full_zip | MSE example | 0.0008793375794829861 | 0.0008793375794829861 | 0 |
| e140_full_zip | MAE batch | 0.019949857544668093 | 0.019949857544668093 | 0 |
| e140_full_zip | MAE example | 0.02008280156564277 | 0.020082801565642773 (recomputed.json) | 3.5e-18 |
| e140_full_zip | persistence MSE batch | 0.0005942549402151904 | 0.00059425 | 4.9e-09 (rounding) |
| e140_full_sorted | MSE batch | 0.0008409772584284418 | 0.0008409772584284418 | 0 |
| e140_full_sorted | MSE example | 0.0008528814416619716 | 0.0008528814416619715 | 1.1e-19 |
| e140_full_sorted | MAE batch | 0.020210167231919783 | 0.02021019 | **2.3e-08, lead's table is wrong** |
| e140_full_sorted | MAE example | 0.02040148775582087 | 0.020401487755820867 (recomputed.json) | 3.5e-18 |
| e140_full_sorted | persistence MSE batch | 0.0004980337321681711 | 0.00049803 | 3.7e-09 (rounding) |

Differences of 1e-19 to 3.5e-18 are one or two units in the last place of float64 (summation order). The lead gives no MAE example mean in the table, so I compared with `recomputed.json`.

Percent below the paper (Table 2), batch-mean MSE, (paper - ours) / paper

| run | mine | lead | abs diff |
|---|---|---|---|
| e35_full_zip | 3.1984 | 3.20 | 0.0016 (lead rounds to 2 decimals) |
| e70_full_zip | 2.3467 | 2.35 | 0.0033 |
| e140_full_zip | 19.3130 | 19.31 | 0.0030 |
| e35_full_sorted | 23.8245 | 23.82 | 0.0045 |
| e70_full_sorted | 24.4242 | 24.42 | 0.0042 |
| e140_full_sorted | 21.8132 | 21.81 | 0.0032 |

Scaler (zip, 35 bars), mine against `scaler_mean` / `scaler_scale` in `pred.npz`

| channel | my mean | npz mean | my scale | npz scale |
|---|---|---|---|---|
| Open | 2379.7982306612835 | 2379.7982306612603 | 1298.1443427807412 | 1298.1443427807449 |
| High | 2381.1910207423366 | 2381.191020742358 | 1298.8262463636754 | 1298.826246363673 |
| Low | 2378.380743917657 | 2378.3807439176544 | 1297.4486694349657 | 1297.4486694349662 |
| Close | 2379.7966168122316 | 2379.796616812227 | 1298.15186600108 | 1298.151866001079 |

Largest absolute scaler difference over all six runs and all channels: 7.2e-11 (mean) and 1.9e-11 (scale), summation order only. The lead's rounded values (2379.80, 2381.19, 2378.38, 2379.80 and 1298.14, 1298.83, 1297.45, 1298.15) agree.

## 2. Hand-inspected example

Chosen by me: run e70_full_zip, index 247 (0-based), id `data/event/5/20230214.txt/20230214.txt_full_summary.txt`, event type 5.

- Event stamp built by the loader: 20230214 plus 083000, so 2023-02-14 08:30:00.
- Origin row (0-based data row of SP500.csv, file line 307251): 307249, 2023-02-13 16:10:00, O H L C all 4137.29. `seq_raw[247][:, -1]` is 4137.29 in all four channels.
- First input row 307180, 2023-02-13 10:25:00, 4113.15 4118.7 4113.14 4118.7. Equals `seq_raw[247][:, 0]`.
- First target row 307250, 2023-02-14 09:30:00, 4126.7 4126.7 4105.61 4112.18. Equals `target_raw[247][:, 0]`.
- Last target row 307319, 2023-02-14 15:15:00, 4139.2 4140.78 4136.68 4139.71. Equals `target_raw[247][:, -1]`.
- So `seq_raw` is the 70 rows ending at the origin and `target_raw` is the next 70 rows. Every element of all 305 examples in all six runs also matches the CSV exactly at my rebuilt origins (max abs diff 0.0).
- `target_scaled[247][:, 0]` = 1.34547924, 1.34386309, 1.3308771, 1.3342847, equal to (raw - scaler_mean) / scaler_scale by hand. The forecast's first column is 1.3473579, 1.3599956, 1.3589748, 1.3587054. Example MSE 0.000428593.
- Text: an LLM-written summary of the BLS Consumer Price Index release for January 2023 (CPI-U +0.5 percent in January, core +0.4 percent, +6.4 percent over 12 months, energy +2.0 percent, gasoline +2.4 percent). That release is published at 08:30 ET on the event date, so it is public one hour before the first target bar (09:30) and 16 hours 20 minutes after the last input bar. The summary contradicts itself in one place (it also says "Energy prices decreased 0.5% in January 2023"). That is the text the model saw, not an error of the reproduction.

A second text, read only to confirm the type label: `event/4/20211013.txt` summarizes the FOMC minutes of the September 21-22, 2021 meeting. Those minutes were released on 2021-10-13 at 14:00 ET, after the 35-bar target window of 09:30 to 12:20 (already noted in SPEC item H).

## 3. Checklist

1. Aggregates. Done for all six runs, both aggregations, squared and absolute error, in float64 from `pred.npz` (pred cast from float32). All agree with the lead, with `meta.json` and with the log line to within 3.5e-18, except the lead's table entry for e140_full_sorted MAE batch mean (0.02021019 against 0.020210167231919783, diff 2.28e-08). The log and meta value for that run is 0.02021016723191978, so claim 1 holds for the log and meta and fails only for that one cell of the lead's table. Each log has exactly one `Evaluation results:` line (the README `test.py` pass) and one `EXPORT` line (the export pass), with identical MSE and MAE to all digits. Combined and Contrastive differ between the two passes by about 4e-9 (for example 1.0186883756413285 in the log against 1.0186883717958677 in meta for e35_full_zip). They do not enter the reported metrics.

2. Direction and units. Errors are `pred_scaled - target_scaled`. `target_scaled` equals `(target_raw - scaler_mean) / scaler_scale` per channel with max abs difference exactly 0.0 in all six runs, and the same holds for `seq_scaled`. The inverse formula is off by about 6.7e6, so the direction is unambiguous. Units are squared and absolute z-scores of index levels, as the lead says.

3. Counts. Every run has n = 305, 31 batches (30 of 10 and one of 5), arrays (305, 4, L) with L = 35, 70 or 140, `ids` and `event_type` of length 305, scaler of length 4. No NaN or infinite values in any array. No duplicated ids. `event_type` equals the type folder in every id. Duplicated numeric targets inside the test set do exist: 10 pairs under zip and 8 pairs under sorted (identical at every horizon). Every pair is two event types on the same date with the same origin row (for example GDP and FOMC on 2020-11-25, FOMC and CPI on 2021-10-13). Each such window is counted twice in the aggregates. `meta.json` counts train/test/vali are 916/305/306 at 35 and 70 and 915/305/306 at 140, matching my rebuild and the `Data Loaded` lines.

4. Split. Rebuilt from directory listings, `series/SP500.csv` and `zip_order.json`, following `event_set` lines 76 to 182 including `b_search` and the `id < seq_len - 1 or id + pred_len - 1 > len(dates)` filter. `zip_order.json` lists exactly the same children as the filesystem for every event directory used. 2147 date folders, each with exactly one `txt_full_summary.txt`. 1527 events lie strictly inside the series range. At 140 bars one event is dropped (`event/1/20080103.txt`, origin row 80 < 139), so 1526. No example has a short target. Result: for each of the six runs, 305 of 305 test ids agree with `ids` in `pred.npz` at the same position (same set and same order). Test type counts are 106 type 3, 125 type 4, 74 type 5 under both orders and all horizons (claim 4 confirmed). `b_search` returns the same row as a plain "last row with date_int <= stamp" for all 1340 distinct event stamps, despite the two places where the series steps backward (the duplicated days 2011-11-07 and 2012-02-02).

5. Scaler. `StandardScaler` fit reproduced as the column mean and population standard deviation (ddof 0) of the train examples' input rows and target rows stacked together, using my own train split. Agreement within 7.2e-11 for all six runs (table above). Claim 6 confirmed.

6. Hand example. See section 2.

7. Not applicable: only the full model is involved in this assignment, so there is no pair of arms to compare on identical examples.

8. Paper comparison. Against Table 2 (0.00048860, 0.00064780, 0.0010756), batch-mean MSE is 3.20, 2.35 and 19.31 percent below under zip and 23.82, 24.42 and 21.81 percent below under sorted (claim 2 confirmed to two decimals). Table 2 is printed to five significant digits, so its rounding half-width is 5e-9 at 35 and 70 bars and 5e-8 at 140, far smaller than any gap (the smallest gap is 1.52e-5 at e70_full_zip). Table 3 prints 0.00048, 0.00064, 0.00107, which are Table 2 truncated, not rounded, to five decimals. Under either rounding or truncation to five decimals our values give 0.00047, 0.00063, 0.00087/0.00086 (zip) and 0.00037, 0.00049/0.00048, 0.00084 (sorted), none of which equals the printed cell. Five-decimal rounding explains none of the six gaps. MAE against Table 2 (0.0154050, 0.0178691, 0.0210284): 2.93, 5.07, 5.13 percent below under zip and 7.76, 9.98, 3.89 percent below under sorted. Against Table 4's 35-bar MAE 0.0152405 (SPEC item K): 1.88 percent below under zip, 6.76 percent below under sorted.

9. Other findings.
   - The lead's table cell for e140_full_sorted MAE batch mean is a transcription error (0.02021019 instead of 0.02021017). Every other cell matches.
   - Claim 3 confirmed. The last-bar persistence forecast (each channel's last input value held for the horizon, built from `seq_scaled[:, :, -1]`, which I verified is the origin row) has a lower batch-mean MSE than the model in all six runs. Model over persistence: 1.49 (35 zip), 1.78 (70 zip), 1.46 (140 zip), 1.71 (35 sorted), 1.81 (70 sorted), 1.69 (140 sorted). The persistence values round to the lead's eight-decimal figures.
   - Claim 5 confirmed. Test examples whose origin row equals that of some train example: 61 under zip (34 type 3, 10 type 4, 17 type 5) and 72 under sorted (45, 10, 17), the same at all three horizons. Validation examples with the same property: 60 of 306 under both orders.
   - `checkpoint_sha256` in each `meta.json` equals the SPEC pin for its horizon, and `pred_npz_sha256` equals the sha256 of the `pred.npz` file on disk. Each run's `meta.json` args match its name (listing order, seq and pred length, checkpoint folder, batch 10, split test, no split by time, no limit).
   - The forecasts in `pred.npz` come from the export pass, while the `Evaluation results:` line comes from the separate README pass. Their MSE and MAE agree to every printed digit, and the batch-mean statistic is order-sensitive, which ties the saved forecast-target pairing to upstream's own loop.
   - Some event folders hold a counterfactual file named like `20230214.txt_report_sent4[X].txt`, which the loader's `????????.txt_report_sent{i}.txt` pattern does not match. Counterfactuals do not enter the forecast (SPEC section 4), so this does not affect any number here.

## 4. What I could not check

- That the saved forecasts were produced by the pinned checkpoints. No model may be run here. I could only confirm the checkpoint hashes recorded in `meta.json` and that the forecasts reproduce upstream's printed scores.
- That the cluster's "sorted" listing equals Python's name sort. All names are digit strings plus `.txt`, so any byte-order or locale sort agrees, and the 305 of 305 id match supports it.
- Whether the authors trained the released checkpoints under the zip order. Nothing in the release records it (SPEC section 5).
- The timing claims in SPEC ("written before any score") cannot be checked from the files given to me.
