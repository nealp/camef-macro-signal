# Macro announcement forecasting and trading-signal checks

This follow-up uses the saved CAMEF S&P 500 data. A bar is five minutes of market prices. The forecast covers every bar in its horizon. The primary follow-up horizon is 140 bars because it had the strongest original CAMEF result and the strongest new price-only calibration result. That choice was informed by earlier experiments, so these tests are exploratory.

## Hypotheses and tests

| ID | Hypothesis | What would support it |
|---|---|---|
| H1 | Reading the correct announcement improves price forecasts. | With the same price input, correct text beats a matched no-text model and same-type wrong announcements. Check the saved full, no-text and wrong-text CAMEF runs at all three horizons. |
| H2 | The apparent text benefit survives checking what was public at the forecast origin. | Compare the old results with results after excluding FOMC minutes at the benchmark's 8:30 a.m. origin. Treat that filter as a timing diagnostic. A full real-time test requires the publication timestamps and versions of every source document. |
| H3 | Price forecast gains hold on later dates. | At 140 bars, train the correction head through 2018, select its regularization on 2019–2021, and score 2022 onward. Use one price window per date, exclude 14 calendar days around each split boundary, verify no shared raw bars across split partitions, and fit the scaler on training rows. Compare models against repeating the last observed bar. |
| H4 | The forecast predicts a market move large enough to survive assumed trading costs. | On the H3 test period, go long if the predicted last close exceeds the predicted first open. Enter at the second bar's recorded open and exit at the last bar's recorded close. Use one trade opportunity per nonoverlapping window. Compare with staying flat and going long on every eligible date. Report 0, 2, 5 and 10 basis points of round-trip costs. One basis point is 0.01 percentage points. This is an index-price simulation. A tradable backtest needs instrument quotes and execution assumptions. |
| H5 | Changing the text encoder or the price forecaster produces a better signal. | Cross FinBERT, BGE-M3 and Qwen3-Embedding-0.6B with TimesFM 3, Chronos-2 and TiRex-2. Use equal text feature dimensions, the same small correction model, train-only feature transforms and identical examples. Compare each pair with its own no-text and wrong-text controls. Include RoBERTa with the same correction head as a reference when weights are available. Rank by price error and report whether direction or simulated returns also improve. |
| H6 | Updating pretrained weights helps beyond training the correction head. | After the frozen model sweep, compare head-only training and small trainable adapters on the chosen pair, with the split fixed and hyperparameters selected on validation. Score on new dates before calling an observed edge confirmed. |

## What CAMEF fine-tuned

Fine-tuning means updating some of a pretrained model's weights for the new task. Freezing a model means leaving its weights fixed.

- The paper describes training the MOMENT time-series model on the training segments in stage one. Stage two freezes MOMENT and trains the text and time-series system together. The paper lists RoBERTa's final hidden layer, most of GPT-2, and the new projection, fusion, and output layers as trainable. [CAMEF Appendix C.2](https://arxiv.org/html/2502.04592v2#A3.SS2)
- The released checkpoints tell a more specific story. RoBERTa's token embeddings and all 12 encoder layers matched the public weights bit for bit. The MOMENT weights differed from the public checkpoint and were identical across the three released horizons, consistent with training once and freezing afterward. GPT-2's blocks and final normalization changed. The released training script lacks the separate MOMENT training stage. [Reproduction SPEC, amendment A3](reproduction_records/SPEC.md)

## H1 and H2 — Correct text and release timing

The table shows percent changes in batch-weighted MSE versus the matched CAMEF no-text arm. Negative numbers mean lower error. Each cell compares the average MSE across the same three 30-epoch seeds. The saved shuffled-split experiment also found that none of its 18 wrong-text runs moved MSE by more than two standard errors. [Reproduction report](reproduction_records/research_lead_report.md)

| Horizon | Examples | Correct text | Wrong text, any type | Wrong text, same type |
|---|---:|---:|---:|---:|
| 35 | 305, all | +7.18% | +9.39% | +5.98% |
| 70 | 305, all | +0.16% | +0.83% | +1.08% |
| 140 | 305, all | −5.01% | −5.62% | −4.92% |
| 35 | 180, excluding FOMC | +3.63% | +5.35% | +3.09% |
| 70 | 180, excluding FOMC | −4.96% | −2.55% | −2.31% |
| 140 | 180, excluding FOMC | −5.47% | −6.48% | −4.96% |

The 140-bar edge survives excluding FOMC minutes and also survives replacing the text. At 70 bars in the filtered sample, the full model beats the no-text arm in one of three seeds. For same-type swaps, removing FOMC recipients also removes FOMC donors. In the any-type swap, a remaining recipient may still receive an FOMC document. These checks use predictions from models already trained under the original timing convention, and they leave publication timestamps and summary provenance for the other 180 documents unverified. The Fed's release notice confirms a 2 p.m. timestamp for an example in the study period. [Federal Reserve release notice](https://www.federalreserve.gov/newsevents/pressreleases/monetary20240221a.htm) · [Per-seed results](_local/macro_benchmark/text_timing_audit.json)

## H3 — Test on later dates

The chronological split contained 902 train dates, 226 validation dates and 196 test dates. The test ran from January 2022 to April 2024. The boundary check found one validation window with a raw OHLC row identical to an earlier split, so that window was removed conservatively. No identical OHLC rows remained across partitions. The scale is fitted on the earlier chronological data, so compare MSE values within this table. The frozen backbones' pretraining coverage is unknown for these dates.

| Price-only model | 140-bar MSE | Change vs. repeat-last-bar | Exploratory 95% interval for change |
|---|---:|---:|---:|
| Repeat last bar | 0.01024846 | 0.00% | — |
| Chronos-2 | 0.01040368 | +1.51% | −5.93% to +9.51% |
| Chronos-2, calibrated | 0.01030863 | +0.59% | −1.79% to +3.28% |
| TimesFM 3 | 0.01497539 | +46.12% | +22.23% to +73.22% |
| TimesFM 3, calibrated | 0.01021925 | −0.28% | −4.90% to +3.91% |

The previous 4.9% calibrated Chronos-2 gain on the original split did not carry over to these dates. The uncertainty intervals resample calendar months, keeping events in a month together. These are unadjusted, exploratory comparisons. [Chronological results](_local/macro_benchmark/chronological_140_audit.json)

## H4 — Simulated trading rule

Results are average basis points per eligible opportunity, including dates when the rule stayed flat. There were 137 nonoverlapping opportunities. The rule uses only the forecast to decide whether to enter. Price changes and costs are measured on the simulated position. The underlying data are index levels, so these results do not capture tradable ETF or futures prices, spreads, order fills, or market impact.

| Rule | Entered | Gross | Net at 2 bps | Net at 5 bps | Net at 10 bps |
|---|---:|---:|---:|---:|---:|
| Stay flat | 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| Always long | 137 | −0.78 | −2.78 | −5.78 | −10.78 |
| Chronos-2 | 88 | +17.01 | +15.73 | +13.80 | +10.59 |
| Chronos-2, calibrated | 18 | +8.12 | +7.85 | +7.46 | +6.80 |
| TimesFM 3 | 78 | +1.44 | +0.30 | −1.41 | −4.25 |
| TimesFM 3, calibrated | 31 | +0.34 | −0.11 | −0.79 | −1.92 |

At 5 bps, the exploratory 95% interval versus staying flat was −3.18 to +30.01 bps for raw Chronos-2 and +2.16 to +13.57 bps for calibrated Chronos-2. The calibrated rule entered only 18 times. Raw Chronos-2 beat the always-long comparator in this sample, with an exploratory interval of +3.94 to +35.57 bps per opportunity. These are historical, unadjusted estimates for an index simulation. [Trading results](_local/macro_benchmark/chronological_140_audit.json) · [Independent verification script](_local/macro_benchmark/verify_signal_audit.py)

On the original CAMEF split, I also applied the same rule to 179 non-FOMC opportunities at 140 bars. Average net results across seeds at 5 bps were −5.17 bps with correct text, −6.00 bps with no text, and −5.24 bps with same-type wrong text. Correct and wrong text gave identical reported net returns in two of three seeds. [CAMEF text trading diagnostic](_local/macro_benchmark/text_trading_audit.json)

## H5 and H6 — Encoder swaps and fine-tuning

The original 3×3 model grid and fine-tuning comparison remain incomplete. BGE-M3, Qwen3-Embedding-0.6B, and TiRex-2 are outside the local cache, and the shell still cannot reach Hugging Face. The frozen-weight matrix below uses the verified author archive with the four locally available pairs. The workspace has no Git checkout, so the requested branch remains pending. All outputs are local and the source evidence was read-only.

The remaining data-provenance step is to record the earliest verified public time for each source document and assess whether the authors' retrospective summaries contain information unavailable at forecast time. Earnings was excluded from this work.

### Encoder swap implementation and independent review

The authors' README links a 3,981,659,497-byte archive. The earlier reproduction recorded SHA-256 `1ed2278b9ebc1fe1954af15d305168e0ac7f7b21db3bff0803d89c93cee6c545`. The preserved price exports point to the authors' Llama 3 summaries, named `*.txt_full_summary.txt`. The original government releases would be different model inputs. The upstream sample text directory contains no usable announcements. [Author dataset link](https://drive.google.com/file/d/1ejmUgVOOiHST3RjHPqsn2P3i_woGPYX_/view) · [Archive record](reproduction_records/ASSETS.md)

The independent reviewer verified the source link, archive pin, and every exported event ID against the preserved archive listing. They reviewed the new runner's split handling, training-only feature transforms, validation-only tuning, CAMEF reference scores, and wrong-text controls. Their review flagged that the original shuffle fell back to the entire event type when a two-year group was too small. The revised version merges small groups with a neighboring group. The reviewer reran all 30 schedules and confirmed that every swap keeps the same event type, changes the date, and crosses the original two-year boundary for only 6 of 305 recipients.

The runner uses the README positional split. Its events are unevenly distributed by type, 61 test examples share an announcement date with training examples, and the retrospective summaries do not establish point-in-time availability. A separate chronological and timestamp-verified text run is needed to test whether a lift would hold on later announcements.

FinBERT and BGE-Small passed local inference smoke tests. BGE-Small is an exploratory alternative to BGE-M3. An end-to-end test used synthetic text and stub forecasts in a temporary directory to validate the archive join, score computation, and saved results. These checks generated no model-performance result. Those initial tests ran before the archive was available. The real-data results follow below. BGE-M3, Qwen3 and TiRex-2 are still outside the local cache. [Encoder runner](eventtslm_repro/macro_encoder_benchmark.py)

### Real data results on the CAMEF README split

The archive at `_local/data/dataset.zip` matched the pinned SHA-256. The independent reviewer decompressed every required archive member, verified all paths and strict decoding, and found no missing, empty, or duplicate documents among the examples. The two encoders each represented 1,527 author summaries, of which 988 were truncated to 512 tokens. At 140 bars, truncation affected 577 training, 246 validation, and 165 test documents. FinBERT and BGE-Small tokenized these documents to the same lengths. The results are about those 512-token inputs.

Each pair used a frozen text encoder and a frozen time-series forecaster. Fitting trained the small correction head only. A train-only projection reduced text embeddings to 32 dimensions. The correction strength was chosen on validation. The same price forecasts and matched no-text head were reused across encoders. Correct text and 10 wrong-text controls were scored on the same 305 examples at each horizon. The independent reviewer rescored saved predictions and checked exact ID alignment, same-type/different-date swaps, and identical no-text predictions across encoders.

| Text encoder | Price forecaster | 35 bars | 70 bars | 140 bars |
|---|---|---:|---:|---:|
| FinBERT | Chronos-2 | +6.64% | +7.74% | +13.77% |
| FinBERT | TimesFM 3 | +9.56% | +8.19% | +12.19% |
| BGE-Small | Chronos-2 | −3.32% | −1.04% | +4.00% |
| BGE-Small | TimesFM 3 | −1.15% | −1.24% | +3.45% |

The table shows percent change in MSE relative to the matched no-text head. Negative values favor text. BGE-Small's four short-horizon estimates also beat the average same-type wrong-text control. Their paired calendar-month bootstrap intervals include zero against both controls. At 140 bars, both encoders increased MSE on both backbones versus no text. BGE-Small with TimesFM 3 at 140 bars had a lower MSE than its own wrong-text control, by 2.79%, but remained worse than its price-only counterpart. The intervals use 20,000 month-level draws and are unadjusted.

All 12 text conditions beat the released CAMEF checkpoint on this same original test split, but the matched price-only conditions already did so. The released checkpoint's training membership is unknown. [Original-split metrics](_local/macro_benchmark/author_matrix/verified_summary.json) · [Matrix runner](eventtslm_repro/macro_encoder_matrix.py)
