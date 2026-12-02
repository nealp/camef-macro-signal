# Configurations where announcement text lowered MSE

**Hypothesis.** Does adding macroeconomic announcement text lower MSE when forecasting the next 35, 70 or 140 five-minute S&P 500 OHLC bars from the last bar at or before 8:30 a.m. on each announcement date, compared with the same model with text removed?

This file lists only the configurations and horizons where the model with text had a lower test MSE than the same model with text removed. It does not cover every run. The full record is in [`MACRO_SIGNAL_HYPOTHESES.md`](MACRO_SIGNAL_HYPOTHESES.md) and [`reproduction_records/research_lead_report.md`](reproduction_records/research_lead_report.md).

> **Before citing these results.** The numbers below support the hypothesis on point estimates. Two facts about these same configurations limit what they show:
> 1. **None is statistically established.** For the BGE-Small configurations, every 95% interval includes zero. In configuration A, only one of three seeds is beyond two standard errors.
> 2. **The improvement doesn't depend on reading the correct announcement.** In each configuration, giving every test example another date's announcement of the same type lowers MSE about as much as the correct text does (see the "wrong text" columns).
>
> An accurate one-line summary: *"Adding a text pathway lowered MSE in these settings, but the gain was not significant and did not depend on which announcement was read."*

---

## Shared setup (all configurations)

| Item | Value |
|---|---|
| Data | Authors' CAMEF release `dataset.zip`, SHA-256 `1ed2278b9ebc1fe1954af15d305168e0ac7f7b21db3bff0803d89c93cee6c545`. Prices come from `SP500.csv`, which has five-minute bars (09:30–16:10 exchange time, 81 bars per full day). |
| Announcements | 1,527 events of six types: jobless claims, employment report, GDP, FOMC minutes, CPI and PPI. Text is the authors' Llama 3 summary `<date>.txt_full_summary.txt`, not the original release. |
| Forecast origin | Every event is time-stamped 08:30. The origin is the last series row at or before that time, which is usually the **previous session's 16:10 bar**. The first target bar is 09:30 on the announcement day. |
| Horizon / lookback | 35, 70 or 140 bars, which is **175, 350 or 700 minutes** of trading. Lookback equals the horizon, and all four OHLC channels are used. The 140-bar target runs into the next session. |
| Scaling | One `StandardScaler` per OHLC column, fitted on the train split's input and target rows. |
| Metric | MSE in scaled units, averaged over the batch means of batches of 10, over the 305 test examples (31 batches). This matches upstream `test.py`. |
| Split ("README split") | Upstream's positional 60/20/20 split (train/test/validation) of events in the authors' zip listing order (`_local/data/zip_order.json`). Train has 916 examples (915 at 140 bars), validation 306 and test 305. |
| Text-removed control | The same architecture and training with the text input removed, compared on the same 305 test examples. |
| Wrong-text control | Each test example gets the text of another test example of the same event type from a different date. |

---

## A. CAMEF, retrained for 30 epochs, README split — 140 bars

**Architecture** (upstream `lakebodhi/CAMEF`, commit `bd31b0cc327081f309d3f1510efa8855e351bb75`)

| Component | Model / revision | Trained? |
|---|---|---|
| Text encoder | `FacebookAI/roberta-base` @ `e2da8e2f811d1448a5b465c236feacd80ffbac7b`. Reads the summary in 500-token windows with stride 400 and averages over tokens and windows, followed by `bert_linear`. | Frozen. `bert_linear` is trained. |
| Series encoder | `AutonLab/MOMENT-1-large` @ `4e13083190ff6072880878f307b0bae62967aecc`, loaded with the **stage-1 MOMENT state taken from the released checkpoint** (digest `fec71287…4c42`, `launch.py --moment-init`). Followed by `embed_project` and `residual_project` (an MLP on the flattened input). | Frozen. Both projections are trained. |
| Fusion | `fuse_project` over the concatenated text and series vectors | Trained |
| Decoder | `openai-community/gpt2` @ `607a30d783dfa663caf39e06633721c8d4cfcd7e`, 12 blocks run on a length-1 sequence, then `ln_f` and `output_project` to a (4 × H) output | Blocks and `ln_f` trained. Token and position embeddings frozen. |
| Text-removed arm | Patch `a6b7887` turns on upstream's commented "No Textual Modality" path: the series embedding goes straight to GPT-2 and the contrastive term is dropped. | — |

**Training**

| Item | Value |
|---|---|
| Optimizer | Adam with per-module learning rates from paper Table 5 (1e-5 for every trained module except `fuse_project` and `bert_linear`) |
| Schedule | `StepLR(step_size=2, gamma=0.8)`, stepped every epoch |
| Epochs | **30**. The README states 10. The 30 comes from the schedule: 30 epochs cover 96.5% of the summed learning rate. |
| Loss | MSE + MAE + triplet (contrastive) loss. The full model gets ten counterfactuals and five other-type negatives per event. |
| Batch | 10, no shuffling |
| Checkpoint | Lowest validation MSE (`best_model.pth`) |
| Seeds | 0, 1, 2 (Python, NumPy and torch, set in `launch.py`) |
| Software | Python 3.11.9, torch 2.3.0 (cu121), transformers 4.43.1, momentfm 0.1.4 (`eventtslm_repro/requirements.txt`) |
| Runs | `t140_{full,notext}_zip_s{0,1,2}_stage1_e30`, launched with `run_arm.sh train … 140 zip <run> <seed> stage1` and `EPOCHS=30`, on Unity (1080 Ti) |

**Results: % change in MSE versus text removed (negative = text helped)**

| Test set | Seed 0 | Seed 1 | Seed 2 | Seed mean | Same-type wrong text (seed mean) |
|---|---:|---:|---:|---:|---:|
| All 305 | −0.81% | −2.51% | −11.85% (z −2.10) | **−5.01%** | −4.92% |
| 180, FOMC excluded | −3.11% | +1.36% | −14.39% | **−5.47%** | −4.96% |

Text-removed MSE: 0.00131187, 0.00128718 and 0.00127783. Full MSE: 0.00130126, 0.00125481 and 0.00112643. Sources: [`text_timing_audit.json`](_local/macro_benchmark/text_timing_audit.json) and research lead report §3.

**Same setup at 70 bars with FOMC excluded:** the seed-mean MSE is −4.96% versus text removed. The individual seeds are +21.9%, −34.1% and +12.4%, so the mean comes from a single seed.

---

## B. CAMEF, shuffled split, 10 epochs — 35 bars (seeds 1 and 2) and 140 bars (seeds 0 and 1)

Architecture and training are the same as in A, with two exceptions: upstream's `--shuffle` flag is on (seeded by the launcher), and training runs for **10 epochs**. Each seed gets its own random 305-example test set.

| Horizon | Seed | Full | Text removed | Change | z (date-clustered) |
|---|---|---:|---:|---:|---:|
| 35 | 1 | 0.00045417 | 0.00098505 | **−53.9%** | −3.19 |
| 35 | 2 | 0.00049905 | 0.00089102 | **−44.0%** | −4.35 |
| 140 | 0 | 0.00101202 | 0.00125441 | −19.3% | −1.28 |
| 140 | 1 | 0.00122476 | 0.00128362 | −4.6% | −0.89 |

At 35 bars, the mean across all three seeds is −25.3%. **Wrong text:** permuting the announcements moved these models' MSE by −9.6% to +5.8% and never by more than two standard errors, so the seed-0 140-bar lead remains with the wrong text. Source: research lead report §4–5.

---

## C. Frozen BGE-Small + frozen TSFM + ridge correction head — 35 and 70 bars

Runner: [`eventtslm_repro/macro_encoder_matrix.py`](eventtslm_repro/macro_encoder_matrix.py), which calls `evaluate_case` in `macro_encoder_benchmark.py`.

| Component | Setting |
|---|---|
| Text encoder | `BAAI/bge-small-en-v1.5` @ `5c38ec7c405ec4b44b94cc5a9bb96e735b38267a`, frozen. Uses the CLS-token embedding, L2-normalized, with a 512-token limit (988 of 1,527 summaries truncated) and batches of 16. |
| Text reduction | PCA fitted on **train embeddings only**, keeping the top 32 components |
| Price forecaster (C1) | `amazon/chronos-2` @ `29ec3766d36d6f73f0696f85560a422f50e8498c`, frozen. Uses the median (q = 0.5) forecast with `cross_learning=False` and runs on CPU. |
| Price forecaster (C2) | `google/timesfm-3.0-pytorch` @ `43046b85ec22d584a13f8098c2ed39c889e129c2`, frozen, using `TimesFM3Forecaster.predict_batch` on CPU |
| Price features (24) | For each of the 4 OHLC channels: last − first input bar, last − 5th-from-last bar, std of first differences, forecast[0] − last, forecast[−1] − last, and mean(forecast) − last |
| Head | Ridge regression on the residual (target − TSFM forecast), plus an intercept, with features standardized on train. Inputs are the 24 price features, plus the 32 text components in the text arm. |
| Regularization | α ∈ {0.01, 0.1, 1, 10, 100, 1000}, chosen by validation MSE separately for each arm |
| Text-removed arm | The same head with only the 24 price features, on the same TSFM forecasts |
| Wrong text | 10 seeds of same-type, different-date shuffles within two-year blocks |
| Threads | `torch.set_num_threads(4)` |

**Results: % change in MSE versus text removed (negative = text helped)**

| Config | Horizon | Text MSE | No-text MSE | Change | 95% CI (month bootstrap) | Change vs. wrong text | α (no text / text) |
|---|---|---:|---:|---:|---|---:|---|
| C1 BGE-Small × Chronos-2 | 35 | 0.00031412 | 0.00032489 | **−3.32%** | −12.7% to +11.5% | −1.22% | 0.01 / 1000 |
| C1 BGE-Small × Chronos-2 | 70 | 0.00035868 | 0.00036245 | **−1.04%** | −11.5% to +9.6% | −1.66% | 10 / 1000 |
| C2 BGE-Small × TimesFM 3 | 35 | 0.00031250 | 0.00031613 | **−1.15%** | −3.9% to +2.1% | −1.28% | 1000 / 1000 |
| C2 BGE-Small × TimesFM 3 | 70 | 0.00034913 | 0.00035352 | **−1.24%** | −4.6% to +2.4% | −1.76% | 1000 / 1000 |

With FOMC excluded, the changes versus text removed are −3.10%, −2.42%, −2.33% and −2.13%.

**Later dates (140 bars, FOMC excluded, train ≤ 2018, validation 2019–2021, test 2022+;** runner `macro_encoder_chronological.py`**):** BGE-Small × Chronos-2 −0.03% (CI −0.56% to +0.42%), and BGE-Small × TimesFM 3 −0.17% (CI −1.51% to +1.02%).

Sources: [`author_matrix/verified_summary.json`](_local/macro_benchmark/author_matrix/verified_summary.json), [`author_matrix/chronological_non_fomc/verified_summary.json`](_local/macro_benchmark/author_matrix/chronological_non_fomc/verified_summary.json), and the per-case `metrics.json`.

---

## Reproducing

1. Download `dataset.zip` (the link is in `reproduction_records/ASSETS.md`) and check its SHA-256.
2. **A/B:** follow `eventtslm_repro/README.md`. Run `run_arm.sh` in `train` mode with `EPOCHS=30` (A), or with `SHUFFLE=1` and the default 10 epochs (B). Patch `a6b7887` creates the text-removed arm.
3. **C:** run `python eventtslm_repro/macro_encoder_matrix.py <dataset.zip> _local/evidence/runs <out>`, then `python eventtslm_repro/macro_encoder_chronological.py _local/evidence/runs <out>`. Both need the pinned Hugging Face snapshots in the local cache. The runners read the train, validation and test windows from the CAMEF evaluation exports (`pred.npz`).
