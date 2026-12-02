# CAMEF reproduction: specification

Research Lead 2. Version 1, written 2026-11-23 20:00 local, before any test score of ours was computed or seen. Later changes are appended under "Amendments" with their time and reason, and never rewrite a choice after a score.

Everything here comes from the paper, the upstream code, file listings, file hashes and file dates. No model had been run when this was written.

## 1. Target rows

Paper
- arXiv 2502.04592v2 (revised 2025-08-05), "CAMEF: Causal-Augmented Multi-Modality Event-Driven Financial Forecasting by Integrating Time Series Patterns and Salient Macroeconomic Announcements", KDD 2025, DOI 10.1145/3711896.3736872.
- Read by the lead in the v2 PDF (pages 7, 8 and 11). v1 (2025-02-07) and v3 (2025-08-08) exist and were not read.

Table 3, "Ablation Study Results (MSE) Evaluating the CAMEF Model Components at Forecasting Lengths of 35, 70, and 140", SPX columns

| row (flags: Textual, Causal, Feature Fusion, GPT2 Decoder, Post-Regressor) | 35 | 70 | 140 |
|---|---|---|---|
| x, ok, ok, ok, ok (textual component removed) | 0.00074 | 0.00340 | 0.00120 |
| Full CAMEF Model | 0.00048 | 0.00064 | 0.00107 |

Table 2, CAMEF row, SP500 (SPX), the same full model at more digits

| horizon | MSE | MAE |
|---|---|---|
| 35 | 0.00048860 | 0.0154050 |
| 70 | 0.00064780 | 0.0178691 |
| 140 | 0.0010756 | 0.0210284 |

Table 3 has no MAE. The quoted cells in the campaign brief are confirmed.

Derived from the printed values (arithmetic, not from the paper)
- Text removed against full: 35 bars 0.00074 / 0.00048, full is 35.1 percent lower. 70 bars 81.2 percent lower. 140 bars 10.8 percent lower.
- With Table 2 precision for the full model at 35 bars (0.00048860) and the five-decimal ablation cell (0.000735 to 0.000745), the reduction is 33.5 to 34.4 percent.

## 2. Pins

Upstream code
- https://github.com/lakebodhi/CAMEF, branch `publish-camef-code`, commit `bd31b0cc327081f309d3f1510efa8855e351bb75`, 2026-05-26. No license file.

Checkpoints (public Drive folder `1nTRvr99YC_SezKXqvZ9px6sEWFW5uEvw`, hashes as reported by Drive)

| file | bytes | sha256 | modified (UTC) |
|---|---|---|---|
| `CAMEF_SP500_Len35/best_model.pth` | 2419788373 | bd458867a02ad95e3a69634db5b1ec1ca176360e6e92b1e4f47f368ebb0b0165 | 2024-11-30 15:18:30 |
| `CAMEF_SP500_Len70/best_model.pth` | 2421120661 | 2743f4e6767983c6f2d85317f329c2921a14c73fcffdd8301594b6dca6013d45 | 2024-11-29 19:52:18 |
| `CAMEF_SP500_Len140/best_model.pth` | 2424726037 | 05248bff4f09f1ef0fbe649c6633d9d502c00dd0cdbab3dbee7f342fdbc8d95c | 2024-11-29 21:36:21 |

- Each folder also has `tokenizer/` (merges.txt, special_tokens_map.json, tokenizer_config.json, vocab.json), byte-identical across the three SP500 folders.
- The folder holds 15 checkpoints (five series, three horizons). No ablation checkpoint, no `lastest_model.pth`, no `log.txt`.

Dataset
- `dataset.zip`, Drive file `1ejmUgVOOiHST3RjHPqsn2P3i_woGPYX_`, 3981659497 bytes, sha256 `1ed2278b9ebc1fe1954af15d305168e0ac7f7b21db3bff0803d89c93cee6c545`, modified 2025-08-08.
- Used parts: `dataset/time-sersseries/SP500.csv` (sha256 `6a873b1d72d27f9188c6bf12acb756775916be8ed9ff42d9e9dd98028f68de2a`, byte-identical to `dataset_sample/Time-Series/SP500.csv` in the repo) and `dataset/events/processed_events_and_counterfactuals/` (27,976 files).
- Extraction manifest (sha256 of every extracted file): `_local/data/manifest.sha256`, itself sha256 `d8add006ef39596f32bef46df18a612a4f26c57217c3a90da94d8a2b86d2b418`.
- `dataset/events/raw_dataset` (4.9 GB of source documents) is not read by the code and is not used.

Backbones (Hugging Face, all public and ungated)

| model | revision pinned | why this revision |
|---|---|---|
| `FacebookAI/roberta-base` | e2da8e2f811d1448a5b465c236feacd80ffbac7b | head since 2024-02-19, so also the head when the checkpoints were made |
| `openai-community/gpt2` | 607a30d783dfa663caf39e06633721c8d4cfcd7e | head since 2024-02-19, same reasoning |
| `AutonLab/MOMENT-1-large` | 4e13083190ff6072880878f307b0bae62967aecc | head on the checkpoint dates (2024-10-12 to 2025-02-17). `config.json` and both weight files have the same blob ids as today's head ca58581, whose later commits only touch the README |

- Upstream names no revision. The checkpoint carries its own weights for all three models, so the revisions matter for the architecture and tokenizer in evaluation and for the initial weights in retraining.

Software
- Python 3.11.9, torch 2.3.0 (CUDA 12.1 wheels), transformers 4.43.1, momentfm 0.1.4, numpy 1.25.2, pandas 2.2.2, scikit-learn 1.5.0, from upstream `CAMEF/moment.yml`. The exact list is `eventtslm_repro/requirements.txt`, installed with `--no-deps`.

## 3. Assets obtained and assets to reconstruct

Obtained
- Data, generated counterfactual texts, the full-model checkpoint at each horizon, and the code to train and evaluate.

To reconstruct
- The text-removed arm at every horizon. It is not released. The code holds it as a commented-out alternative (section 7, item F), so it is retrained. Evidence level 2 at best, with the reading of the ablation stated.
- The authors' split membership. It is not recorded anywhere (section 5).
- Seeds. None exist upstream.

Not needed
- New LLM generation. Every event in the S&P 500 range has its summary and exactly ten counterfactual files that the loader's pattern matches.

## 4. Trace from the entry point to the table number

Entry point: `CAMEF/test.py`, README command
`python test.py --checkpoint <dir>/CAMEF_SP500_Len35/best_model.pth --moment-model AutonLab/MOMENT-1-large --event-dir data/event --series-dir data/series --series-id SP500 --seq-len 35 --pred-len 35 --batch-size 10 --split test`
It must run from inside `CAMEF/` with the relative path `data/event`, because `dataloader.py:103` takes the event type from `event_folder.split('/')[2]`.

Data loading (`CAMEF/data/dataloader.py`, class `event_set`)
1. Lines 76 to 82: list `data/event/<type>/<date folder>` with `os.listdir`, type folders first and then date folders inside each, with no sort.
2. Lines 95 to 98: read `data/series/SP500.csv`. Columns date, date_int, Open, High, Low, Close. `d = 4`.
3. Lines 101 to 135: for each `<date>.txt_full_summary.txt`, the event stamp is the eight-digit date plus `083000` (line 110, because `event_id` is 0). Keep the event if the stamp lies strictly inside the series range. Collect the counterfactual files `????????.txt_report_sent{0..10}.txt` that exist (ten per event) and five summaries of other event types on the nearest dates (`negative_event_based_on_type`, uses unseeded `random`).
4. Lines 147 to 156: `id = b_search(stamp)` is the last series row with `date_int <= stamp`. Input is rows `id-seq_len+1 .. id`, target is rows `id+1 .. id+pred_len`, all four OHLC columns, by row position.
5. Lines 162 to 166: positional split of the event list, in listing order: first 60 percent train, next 20 percent test, last 20 percent validation (`ratio = [0.6, 0.2, 0.2]  # train : test : vali`). No shuffle and no time sort unless `--shuffle` or `--split-by-time` is passed. The README command passes neither.
6. Lines 168 to 175: one `StandardScaler` fitted on the train split's input and target rows together (per OHLC column, raw index levels), then applied to every example.
7. Line 316: `DataLoader(batch_size=10, num_workers=15)`, no shuffle, for all three splits.

Forecast construction (`CAMEF/model/CAMEF.py`, `predict_batch_contrastive`, lines 189 to 260)
1. Text: the factual summary goes through RoBERTa in windows of 500 tokens with stride 400, mean over tokens and windows (`text_embedding`, lines 135 to 150), then `bert_linear`.
2. Series: the scaled input, shape (batch, 4, 35), goes through MOMENT (`task_name` embedding), `embed_project`, plus `residual_project` of the flattened input.
3. Full model: `fuse_project` over the concatenated text and series vectors (lines 234 to 236), then the 12 GPT-2 blocks on a sequence of length one, `ln_f`, and `output_project` to a (4, 35) forecast in scaled units.
4. The ten counterfactuals and five negatives are embedded only for the contrastive term. They do not enter the forecast.

Scoring (`test`, lines 781 to 827)
- `model.eval()`, `torch.no_grad()`. Per batch, `nn.MSELoss()` and `nn.L1Loss()` between the float32 forecast and the float64 scaled target, a mean over examples, the four OHLC channels and the horizon steps.
- The reported number is the mean of the per-batch means (`/ len(test_loader)`), so a short last batch weighs as much as a full one.
- The score stays in scaled space: squared z-scores of the index level, with the scaler of step 6. Nothing is converted back to index points, and the paper prints no scale factor. The table unit is therefore taken to be this scaled MSE.

Training (`train`, lines 492 to 778), needed for the text-removed arm
- Adam with per-module learning rates equal to paper Table 5, `StepLR(step_size=2, gamma=0.8)` stepped every epoch, loss MSE + MAE + triplet loss, batch 10, no shuffle of the train loader, gradient clipping called after `optimizer.step()`.
- After every epoch: validation and test are both scored, `best_model.pth` is saved when validation MSE improves, `lastest_model.pth` always. No optimizer, scheduler or RNG state is saved, so a run cannot resume and restarts from zero.
- Frozen: RoBERTa (only its unused pooler has `requires_grad`), MOMENT, GPT-2 token and position embeddings.

## 5. The split, and the listing order that defines it

What the data gives (computed with `eventtslm_repro/split_replica.py`, a line-for-line copy of the selection logic, to be confirmed against upstream's own `event_set` before the first scored run)
- Event folders by type: 1 has 913 (Thursdays, unemployment insurance claims), 2 has 270 (Fridays, employment situation), 3 has 267 (GDP), 4 has 178 (mostly Wednesdays, FOMC minutes), 5 has 263 (CPI), 6 has 256 (PPI). Dates run from 2002 to mid 2024.
- Inside the S&P 500 series range (2008-01-02 09:30 to 2024-04-17 16:15): 1527 events (632, 196, 194, 125, 194, 186 by type). Usable examples: 1527 at 35 and 70 bars, 1526 at 140.
- Split sizes: train 916 (915 at 140), test 305, validation 306. 305 test examples make 31 batches, the last one of 5.
- Because the list is grouped by type, the split is by event type, not by time and not at random: train is every claims and employment event plus 88 GDP events, test is 106 GDP, all 125 FOMC and 74 CPI events, validation is 120 CPI and all 186 PPI events. Every split spans 2008 to 2024.

The order is not recorded by upstream
- `os.listdir` returns whatever the filesystem returns. The type folders (1 to 6) come out in the same order under both candidates below. The order of date folders inside a type decides which 88 GDP events train and which 74 CPI events test, and the order of examples inside batches.

Evidence on the authors' order
- `dataset.zip` lists the date folders of each type in an order that is not sorted by name. In that order the summary files' modification times (2024-08-28 to 2024-09-06) are nondecreasing in 910 of 912 steps for type 1 and in every step for types 2 to 6. The zip order is therefore the order in which the authors' pipeline created the folders, which is what a filesystem that lists in creation order returns and what an archiver walking that filesystem records.
- The loader walks the same tree with the same kind of call. Unless the tree was copied in a different order between zipping and training, the zip order is the listing order the authors' loader saw.

Choice (made here, before any score)
- Primary listing order: the zip order ("zip"). Enforced by a launcher that makes `os.listdir` return the children of every event directory in zip order (`_local/data/zip_order.json`, sha256 `df4892b92736282a04690d82809cda48871194c8861f18ad6ab809ae0ddaaf7d`). Upstream files are not edited for this.
- Declared alternative, reported beside the primary as a sensitivity row: name-sorted order ("sorted"), which is what NTFS returns and the only other order that is defined without the authors' machine.
- Under the two orders the test sets share 238 of 305 examples. 31 examples that are test under one order are train under the other.
- No other order is tried. In particular no search over orders for the one that best matches the paper.

What remains uncertain
- Whether the released checkpoints were trained under the zip order. If they were not, some of our test examples were in their training set, and the released-checkpoint score is not a clean test score. The retrained arms do not have this problem, since both are trained and tested under one fixed order.

## 6. One test example by hand (zip order, 35 bars, first test example)

- Event: type 3 (GDP), folder `20120829.txt`, the BEA second estimate of second-quarter 2012 GDP. Stamp 2012-08-29 08:30:00.
- Origin row 95007: 2012-08-28 16:10:00, Open High Low Close all 1409.3. This is the last numeric input.
- First input row 94973: 2012-08-28 13:20:00.
- First target row 95008: 2012-08-29 09:30:00 (Open 1409.32, High 1411.3, Low 1409.32, Close 1410.92).
- Last target row 95042: 2012-08-29 12:20:00 (Close 1410.26).
- Latest text available: the summary of the 08:30 release, one hour before the first target bar and 16 hours 20 minutes after the last input bar.
- At 70 bars the targets run to 15:15 the same day. At 140 bars they run through the event day and to 14:20 on the next session, and the input reaches back to 11:20 two sessions earlier.

Calendar and time zone
- Series stamps are exchange local time (bars from 09:30 to 16:10, 81 per full day, 47 on half days). The series is positional: the code never checks dates, so windows cross overnight gaps, weekends and half days by row count.
- The series has two duplicated days (2011-11-07 and 2012-02-02 each appear twice, 162 duplicated stamps). Upstream uses them as they are, and so do we.
- Text dates are daily. The code assigns 08:30:00 to every event. That is the true release time for claims, employment, GDP, CPI and PPI. FOMC minutes are released at 14:00.

## 7. Where documentation and code or data disagree

| item | documentation | code or data | choice and evidence |
|---|---|---|---|
| A | README: folder 1 is FOMC, 2 claims, 3 employment, 4 GDP, 5 CPI, 6 PPI | counts and weekdays show 1 claims, 2 employment, 3 GDP, 4 FOMC, 5 CPI, 6 PPI, the row order of paper Table 4 | use the data. No effect on any run, it only labels types |
| B | paper Table 1: 255 FOMC, 363 employment, 333 GDP, 357 CPI, 348 PPI events | zip: 178, 270, 267, 263, 256 (913 claims matches) | use the release as shipped. The paper's S&P 500 sample size is not stated, so it cannot be compared |
| C | Table 1: S&P 500 through 2024.06, 331,257 points | file: 331,256 rows through 2024-04-17 (the abstract says April 2024) | use the file |
| D | paper appendix C.2: two stages, MOMENT first pre-trained on the training segments | released `train.py` has one stage and loads MOMENT from Hugging Face, frozen | to be settled by comparing the checkpoint's MOMENT tensors with the pinned weights before any retraining (section 9) |
| E | paper C.2: RoBERTa's last hidden layer is trainable | code: RoBERTa fully frozen, variants with a trainable last layer are commented out | same check on the checkpoint's RoBERTa tensors |
| F | Table 3 marks the text-removed row as keeping Causal and Feature Fusion | the code's "No Textual Modality" alternative feeds the series embedding alone to GPT-2, which bypasses `fuse_project`, and its loss alternative drops the contrastive term | primary: both labeled alternatives switched on (patch a6b7887), because they are the authors' own definition in code. Declared variant: input swap only, contrastive term kept, which is the literal reading of the table flags |
| G | paper 6.1.1: 6:2:2 train, validation, test | positional blocks in listing order, grouped by event type, middle block is test | follow the code (section 5) |
| H | paper 6.1.3: the segment preceding the event time point | every event stamped 08:30, FOMC minutes are released at 14:00 | follow the code. For FOMC events at 35 bars the whole target window (09:30 to 12:20) precedes the release, so the text is future information there. Reported, not corrected, in the primary rows |
| I | README and paper: 10 epochs | `train.py` default is 5 | 10 epochs, passed explicitly |
| J | none | `event_id == 4` appends a malformed stamp (`1400005`) | never reached with the default `event_id` 0 |
| K | Table 2 MAE at 35 bars 0.0154050 | Table 4 "Full Selection" MAE 0.0152405 with the same MSE | compare against both and say so |

## 8. Properties of the published protocol that bear on interpretation

These are kept in the primary rows and described in the report. None is corrected there.
- Split by event type, not by time. Train and test both cover 2008 to 2024.
- Shared windows. Events on the same date get the same input and the same target, because every stamp is 08:30. Under the zip order 61 of the 305 test examples (34 GDP, 10 FOMC, 17 CPI) have a train example with the identical numeric window, and 72 under the sorted order. For those examples a model can score well by recalling the target.
- The validation block used for model selection has the same property (60 of 306).
- Scores are in z-scored index levels with one global scaler, so they mix calm and volatile years and low and high index levels.
- The reported score is a mean of batch means.
- FOMC text is future information for the early part of the target window.

## 9. Run plan, fixed in advance

Checks that involve no test score, done before the first scored run
1. Confirm `split_replica.py` against upstream's `event_set` (sizes and membership) under both orders.
2. Compare the checkpoint's RoBERTa, MOMENT and GPT-2 tensors with the pinned Hugging Face weights, to learn which modules were trained (items D and E).
3. Show on a small labeled subset that the export hook returns the same scalar as upstream's own loop.

Primary rows, per horizon (35 first, then 70 and 140 with their own checkpoints and the same protocol)
- Full, released checkpoint: the README command under the zip order, through `eventtslm_repro/launch.py` (order only) and again through `eventtslm_repro/export_eval.py`, which records the forecasts of upstream's own evaluation loop and saves them per example. Evidence level 1.
- Text removed: `train.py` at patch a6b7887, 10 epochs, batch 10, zip order, seeds 0, 1 and 2, then the same evaluation of each run's `best_model.pth`. Evidence level 2.
- Full, retrained: the unpatched `train.py` with the same settings and seeds, so that the pair can also be read like for like. Evidence level 2.

Seeds
- Upstream sets none. Our launcher seeds Python, NumPy and torch so a run can be repeated. Seeds 0, 1 and 2 are fixed here. Every seed that finishes is reported, with the mean. None is dropped or preferred. If time allows only seed 0, the row says one seed.

Comparisons reported
- Paper-style: released full checkpoint against retrained text-removed.
- Like for like: retrained full against retrained text-removed, seed by seed and in the mean.
- Each with paper value, observed value at full precision, absolute difference, relative change against the same baseline, and whether five-decimal rounding explains a difference. No pass threshold is set.

Declared sensitivity rows (labeled, never substituted for a primary row)
- Sorted listing order for the released checkpoint. For the retrained arms only if the checkpoint result shows the order matters.
- The table-flag reading of the ablation (item F).

Labeled diagnostics outside the reproduction
- Last-bar persistence forecast on the same test examples in the same units.
- The primary scores split into test examples with and without a shared train window.
- `--split-by-time` (chronological blocks) as a corrected experiment, only after the primary rows.

Not allowed
- Feeding empty or masked text to the released checkpoint as a stand-in for the ablation.
- Choosing an order, a seed, an epoch count or a checkpoint from a test score. Model selection inside a run is upstream's rule (lowest validation MSE).
- Changing batch size, precision or schedule to fit a GPU without recording it as a deviation.

Per-example evidence
- `pred.npz` per evaluation: example ids (summary file paths), event type, scaled forecast, scaled target, scaled input, raw input and target, scaler mean and scale. `meta.json` holds upstream's scalars and the run identity.
- `eventtslm_repro/recompute.py` recreates every reported aggregate from `pred.npz` in float64: the batch-mean form upstream reports and the plain per-example mean.

Verification before anything is called reproduced
- An Opus subagent that produced none of the above recomputes the reported numbers from the saved files, inspects one aligned example against the raw series and text, and returns a one-line verdict.

## Amendments

A1 (2026-11-23 20:08, before any score). Training-time library version.
- The `tokenizer_config.json` shipped with each checkpoint uses the `"__type": "AddedToken"` layout that transformers wrote before version 4.34. Upstream's `moment.yml` pins transformers 4.43.1 and also accelerate 1.9.0, which is from mid 2025, so the file was exported after the checkpoints were made (2024-11-29 and 2024-11-30). momentfm 0.1.4 itself requires transformers 4.33.3. The checkpoints were therefore most likely written under transformers 4.33.x.
- The tokenizer's vocabulary (50,265 entries) and merges file equal those of the pinned `roberta-base`, so tokenization is not in question.
- Choice: the primary environment stays the published `moment.yml`. One declared environment variant, transformers 4.33.3 with everything else unchanged, is run for the released-checkpoint evaluation as a labeled sensitivity row whatever the primary shows, if time allows. No other environment is tried.

A2 (2026-11-23 20:21, before any score). Manifest hash.
- The sha256 of `manifest.sha256` first recorded here (1457db15...) was of a copy written on Windows with CRLF line endings. The file is now written with LF on every platform, and its sha256 is d8add006ef39596f32bef46df18a612a4f26c57217c3a90da94d8a2b86d2b418 both on the laptop and on Unity. The 27,982 per-file hashes inside it did not change.

A3 (2026-11-23 20:59, before any score). The released MOMENT weights are a stage-1 product, and the retrained arms start from them.

Evidence (CPU only, no forecast computed)
- `eventtslm_repro/compare_ckpt.py` on `CAMEF_SP500_Len35/best_model.pth` against the pinned public weights. RoBERTa: embeddings and all 12 encoder layers are bit-identical (the pooler is absent from the public file and is randomly initialized). GPT-2: token and position embeddings are bit-identical, all 12 blocks and the final layer norm differ (largest absolute change 1.9e-3). MOMENT: one of three patch-embedding tensors, the encoder's final norm and every one of the 24 encoder blocks differ from public `MOMENT-1-large` (largest absolute change 1.2e-3 to 1.5e-3 per block, 1 to 2 percent in relative L2).
- `eventtslm_repro/compare_pair.py`: the MOMENT state (222 tensors) is bit-identical in the Len35, Len70 and Len140 checkpoints, while every module that stage 2 trains (GPT-2 blocks, all projection layers) differs between them. RoBERTa agrees except for the one randomly initialized pooler weight.
- Logs: `_local/checks/compare_ckpt_len35.log` and `_local/checks/compare_pairs.log` in the codebase.

Reading
- This settles item D for the paper: MOMENT was trained in a separate first stage and then frozen (paper appendix C.2). The released `train.py` has no such stage and loads the public weights, so the release alone cannot reproduce the checkpoints' training.
- It settles item E for the code: RoBERTa was fully frozen. The paper's trainable last RoBERTa layer is not reflected in the checkpoints.

Choice
- Primary initialization for every retrained arm (text removed and full): MOMENT starts from the released checkpoint's MOMENT state, which is the stage-1 result and the same in all three checkpoints, and stays frozen as the code has it. RoBERTa and GPT-2 start from the pinned public weights and the projection layers from random initialization, exactly as `train.py` does. The launcher injects the MOMENT state after upstream builds the model. No upstream file is edited for it.
- Declared variant, labeled "release as is": `train.py` exactly as released, with the public MOMENT weights.
- The text-removed arm is therefore a reconstruction: the published stage-2 code, the stage-1 weights recovered from the release, and the authors' commented ablation path. Its evidence level is 2 with that qualification.

What remains uncertain
- Whether the paper's Table 3 ablation used the stage-1 MOMENT. Assumed yes, since the paper describes the ablations as removals from the full model.
- Stage 1 used "the time-series segments from the training data" under the authors' split. If their split was not ours, the stage-1 MOMENT has seen some of our test windows as inputs. This cannot be checked from the release.

Order of work if capacity is short
- Primary initialization before the variant, seed 0 before seeds 1 and 2, 35 bars before 70 and 140.

A4 (2026-11-23 23:04, after the released-checkpoint scores, before any retrained arm has finished). A mid-training observation and three additions.

What was seen
- Upstream's training loop prints validation and test MSE after every epoch, so the logs of the running jobs expose partial test scores of the retrained arms. At 22:59, with 5 to 6 of 10 epochs done, the 35-bar arms stood at test MSE 0.02 to 0.04 (text removed, three seeds) and 0.14 to 0.19 (full, three seeds), against 0.00047 for the released checkpoint and 0.00049 in the paper. The full arm stayed at its starting error (0.81) for 3 to 4 epochs before it began to fall.
- No running job was changed as a result. The 10-epoch rows stay the primary retrained rows whatever they show.

Why it matters
- If the published recipe (10 epochs, the released learning rates, StepLR with factor 0.8 every 2 epochs) does not bring either arm near the paper's error scale, a comparison of the two arms at 10 epochs measures which arm fits faster, not what the text adds to a fitted model.

Addition 1. Longer-training extension "E30", conditional
- Trigger, on validation only: the mean over seeds 0 to 2 of the best validation MSE of either 35-bar primary arm is above 0.005 (about ten times the paper's test MSE).
- Design: the primary 35-bar setup exactly (zip order, stage-1 MOMENT, seeds 0, 1, 2, both arms, batch 10, the released learning rates and scheduler) with 30 epochs instead of 10. Checkpoint selection stays upstream's (lowest validation MSE).
- Why 30: under StepLR(step 2, gamma 0.8) the learning rate summed over all epochs is finite. 10 epochs cover 67 percent of that sum and 30 epochs cover 96.5 percent. The number comes from the schedule, not from a score.
- Label: "released recipe run to the end of its learning-rate schedule". It is reported beside the 10-epoch rows, every seed, and does not replace them.
- 70 and 140 bars get the extension only if the 35-bar extension changes the reading of the pair and capacity allows.

Addition 2. Text-permutation diagnostic on the released checkpoints
- The released full model is evaluated on the 305 test examples (zip order) with each example's announcement text replaced by the text of another test example. Series input, target, batch composition and metric are unchanged.
- Two schemes: across all test examples, and within the same event type. Permutations have no fixed point and are drawn with numpy `default_rng(seed)` for seeds 0, 1, 2. All three horizons. 18 evaluations.
- Reported: upstream's batch-mean MSE under each permutation beside the factual-text MSE on the same examples, the paired per-example difference, and the mean squared shift of the forecast.
- Label: a diagnostic of how much the released model's accuracy depends on which text it reads. It is not the published text-removed ablation and does not stand in for it (constraint 9).

Addition 3. Weight-drift check, no forecast involved
- For retrained checkpoints, `compare_ckpt.py` gives the change of the GPT-2 blocks from the public weights (largest absolute change and relative L2 per block), to set beside the released checkpoints' 1.1e-3 to 1.9e-3. The same run confirms that a retrained checkpoint carries the stage-1 MOMENT state.
- Purpose: to say whether the released checkpoints moved about as far from the public weights as a 10-epoch run of the released recipe does.

A4, continued (2026-11-23 23:12). First weight-drift numbers, and two more declared additions.

Weight-drift numbers (CPU job 2195272, no forecast)
- Released checkpoints, change of the GPT-2 blocks from the public weights: root mean square 2.25e-4 (35 bars), 2.70e-4 (70), 2.72e-4 (140), largest absolute change per block 1.1e-3 to 3.1e-3.
- Our runs after about 6 of 10 epochs: root mean square 3.88e-4 (text removed, seed 0), 3.95e-4 (full, seed 0), 4.71e-4 (full, public MOMENT), largest absolute change per block 1.8e-3 to 4.6e-3.
- Reading: the released checkpoints moved less far from the public GPT-2 than our runs have by epoch 6, yet their test error is 40 to 400 times lower than ours at that point. A longer run of the released recipe is therefore not what produced them. Their training differed from the README command in something that makes each step count for more. The candidates that the release allows are a shuffled dataset (`--shuffle`, which also draws a random split) and a training script other than the released one.
- All retrained snapshots carry the stage-1 MOMENT state where intended, and the public state in the "release as is" variant.

Addition 4. Split-membership diagnostic on the released 35-bar checkpoint
- The released checkpoint is evaluated on the train split (916 examples) and the validation split (306 examples) of the zip order, with the same export as the test rows. No test data is involved.
- Reported: model MSE over repeat-last-bar MSE by split and by event type.
- Reading fixed in advance: if the authors' train set was ours, the ratio on our train split should sit clearly below the ratio on our test split (the 61 test examples whose window is also in train already show 1.1 against 1.7). If the ratio is about the same on all three splits, the authors' split was not the README's and a shuffled split is the leading explanation.

Addition 5. Shuffled-split variant, conditional
- Trigger: addition 4 shows no clear train-against-test gap for the released checkpoint.
- Design: the primary 35-bar setup (stage-1 MOMENT, both arms, seeds 0, 1, 2, 10 epochs, zip listing order) with upstream's own `--shuffle` flag, which shuffles the event list with Python's `random` before the 60/20/20 split. The launcher seeds `random` before the dataset is built, so both arms of a seed share one split. Evaluation uses the same seed and flag.
- Label: "shuffled split, upstream flag". It is a different test set for every seed, it is not the paper's test set, and events on one date share windows across train and test, so its absolute numbers are not comparable with the paper's table. What it can show is whether the released code reaches the paper's error scale in 10 epochs once batches are mixed, and how the two arms compare once both are fitted.

A5 (2026-11-23 23:31). The original scripts shuffled the events before the split. Addition 5 is triggered.

Evidence from upstream's history (code only, no score)
- Commit 21ab5f4 of the upstream repository (2025-08-08, "Add model folder", the first code in the repository) has `shuffle = True` written into both `train.py` (line 40) and `test.py` (line 40), `num_epochs=10`, a placeholder path for a fine-tuned MOMENT model, and no seed anywhere in the four files. Its `dataloader.py` runs `random.shuffle(self.data)` before the positional 60/20/20 split.
- The README command pinned in section 2 came with the rewrite of 2026-05-19 (commit 3553238), which turned shuffling into an option that is off by default.
- The checkpoints' tokenizer files were written by transformers older than 4.34 (amendment A1), which fits checkpoints made in the original environment and not in the rewrite's `moment.yml` (transformers 4.43.1). The release does not date the checkpoints.

Evidence from the split-membership diagnostic (addition 4, jobs 2195468 and 2195469, released 35-bar checkpoint, zip order)

| split | n | model MSE (mean over examples) | repeat-last-bar MSE | ratio |
|---|---|---|---|---|
| train | 916 | 0.00042623 | 0.00032158 | 1.325 |
| test | 305 | 0.00047901 | 0.00032206 | 1.487 |
| validation | 306 | 0.00040101 | 0.00027995 | 1.432 |

- GDP events, the one type on both sides of our train and test boundary: ratio 1.510 in train (88 events) and 1.578 in test (106 events). CPI events, on both sides of our test and validation boundary: 1.304 in test and 1.477 in validation.
- By the reading fixed in advance there is no clear train-against-test gap. The released model is worse than the repeat-last-bar forecast on our train split too.

Reading
- The released checkpoints were most likely trained on a random 60 percent of all events, in batches of mixed event types and dates. The paper's test set was then a random 20 percent drawn without a seed, and it cannot be rebuilt from the release.
- Under that reading the released checkpoint was trained on about 60 percent of the README test examples and validated on about another 20 percent. A stand-alone run of the original `test.py` also drew a new random 20 percent, most of which the checkpoint had been fitted on.
- Spread of the released 35-bar model's score over random 20 percent draws of all 1527 examples (20,000 draws, errors taken from the three exports under the zip-order scaler): mean 0.000432, standard deviation 0.000062, central 95 percent 0.000325 to 0.000562. The paper's 0.00048860 is at the 82nd percentile. In no draw does the model beat the repeat-last-bar forecast on the same examples.
- So the 3.2 percent agreement of the README-split row with the paper is inside the sampling spread of the test draw. It shows that the released checkpoint produces errors of the paper's size on this population. It is not a reproduction of the paper's held-out number, because the paper's test examples are unknown and the README test examples are probably not held out for this checkpoint.

What changes
- The primary rows stay the README protocol as frozen in version 1, and are now labeled "README protocol".
- Addition 5 runs as declared, labeled "original-script protocol (shuffled split)": 35 bars, both arms, seeds 0, 1, 2, 10 epochs, stage-1 MOMENT, upstream's `--shuffle` flag with the launcher's seed.
- Declared with it: the released checkpoint evaluated on the same three shuffled test sets, for reference only (it has an unknown share of those examples in its own training set), and the released 70 and 140 bar checkpoints on our train and validation splits, so the spread over random test draws can be given at every horizon.
- The 70 and 140 bar shuffled pairs follow if the 35-bar shuffled pair reaches the paper's error scale.
- A check that goes with every shuffled run: the export's test MSE must equal the test MSE that the training log prints at the best epoch. If it does not, the export did not rebuild the run's split and the row is void.

A6 (2026-11-24 02:14). Declared before any final shuffled-split number is read

What the lead has seen at this point
- All README-protocol results (decision D22).
- Of the six 35-bar shuffled runs: only the per-epoch validation and test MSE lines of the training logs through epochs 7 to 8 of 10 (full arm 0.00086, 0.00052, 0.00050 and text-removed arm 0.00074, 0.00089, 0.00124 for seeds 0, 1, 2). No export, no per-example output, no final value.
- Nothing of the 70 and 140 bar shuffled runs, which started at 02:09.

What is recorded
- The condition of A5 for the 70 and 140 bar shuffled pairs was judged on those partial logs (D22). It is a condition on the error scale and does not depend on which arm is ahead.
- The pair table now also prints a paired comparison of the two arms on identical examples (z by example and z with examples grouped by announcement date, share of examples where the full model is better). It was added after the README-protocol numbers were seen and is descriptive.

How a shuffled pair will be read (fixed now)
- Per seed: test MSE of both arms at the best-validation checkpoint, their relative difference, the paired z grouped by date, the repeat-last-bar forecast and the released checkpoint on the same examples.
- "Agrees with the paper's direction" at a horizon needs the full arm below the text-removed arm in all three seeds and a date-grouped paired z beyond 2 in at least two of them. "Contradicts" needs the text-removed arm below the full arm in all three seeds. Anything else is "not determined by three seeds". The lead knows from the partial logs that seed 0 at 35 bars had the text-removed arm ahead at epoch 8, so "not determined" is a likely outcome at 35 bars, and says so here.
- No further seeds are added after the numbers are seen.

Addition 6. Date-overlap breakdown of every shuffled pair
- In a shuffled split, announcements of different types on one date carry identical input and target windows and can sit on both sides of the split. For every seed the test examples are divided into those whose announcement date also occurs in that run's train split and the rest. The split is rebuilt on CPU from the seed, and the rebuilt test ids must equal the ids in the run's export.
- Both arms, the repeat-last-bar forecast and the paired statistics are reported on each part.
- Reading fixed in advance: the overlap part measures recall of a trained window. Only the rest is a held-out comparison, and the statement about what the text adds under this protocol is taken from that part, by the same rule as above.

Addition 7. Wrong-text check on our own shuffled full checkpoints
- The check of addition 2 is repeated on the retrained full model of every finished shuffled run, where train membership is known exactly: the test texts are permuted across all test examples and within event type (permutation seed equal to the run's seed), everything else as in the run's own export.
- Label: diagnostic. It is not the published ablation and does not replace the retrained text-removed arm.
- Reading fixed in advance: if the full model uses the content of the announcement, the wrong text must raise its error by an amount comparable with the gap between the two arms. If only the across-types permutation raises it, the model uses the type of the announcement and not its content. If neither moves it, a gap between the arms comes from what the text path does to training and not from the announcement.

A7 (2026-11-24 06:14). After the second independent verification. Two corrections of readings and one declared diagnostic, written before the diagnostic is run

What the lead has seen at this point
- Every result recorded through decision D26, and the second verifier's report (`reports\verification_retrained.md`, VERDICT: CONFIRMED WITH NOTES).
- Nothing of the exports declared below. None exists yet.

Correction 1. The membership reading of A5 was stronger than its evidence
- A5 read the split-membership table as "no clear train-against-test gap" and went on to say that the released checkpoints "were most likely trained on a random 60 percent of all events". The verifier confirms the table and the pre-declared statistic (ratio of means 1.325 on train, 1.487 on test, 1.432 on validation at 35 bars), and shows that a random relabeling of train and test examples gives a difference at least that large in 18 percent of relabelings at 35 bars and 9 percent at 70 bars.
- It also shows what the lead had not looked at: the median per-example ratio is lower on the README train split than on the README test split at every horizon (2.34 against 3.40, 2.62 against 3.63, 2.15 against 2.68), and within GDP events, the one type on both sides (2.88 against 4.14, 3.52 against 4.21, 1.71 against 3.10, relabeling p 0.20, 0.22 and 0.002). The pooled medians are confounded by which event types each split holds.
- Corrected reading: on the pre-declared ratio of means there is no clear gap. The statement that the released checkpoints were trained on a random split is the leading hypothesis, resting on the upstream history and on the fact that the released code reaches the paper's error size only with the shuffle. It is not a finding. The statement that the released checkpoints were trained on most of the README test examples has the same status.

Correction 2. The shuffled 35 and 70 bar pairs of a seed share one split
- The same 1527 events and the same seed give the same shuffle, so for each seed the train, validation and test sets are identical at 35 and 70 bars. Only the 140-bar splits (1526 events) differ. Counts over "nine horizon and seed pairs" therefore do not count nine independent test sets. The per-horizon readings of A6 are unaffected.

Addition 8. Own-split exports of retrained checkpoints (labeled diagnostic, no new training)

Part (a). Does the README command fit its own training data? 35 bars, both arms, seeds 0, 1, 2
- Each README-protocol checkpoint is exported on the README train split (916 examples) with the export it already has on the test split.
- Reported: model MSE and repeat-last-bar MSE on train and on test, the ratio of means and the median per-example ratio, for all examples and for GDP events alone.
- Why: the `--shuffle` flag changes two things at once, which events sit in train and test and the order in which training sees them (the train loader does not shuffle, so under the README command batches hold one event type after another). The pair of protocols alone does not say which of the two makes the README command fail.
- Reading fixed in advance: a train ratio of means above 5 in an arm means the arm has not fitted its own training data in 10 epochs. The failure is then one of fitting, with the unmixed batch order as the candidate cause (a candidate, not shown). A train ratio below 2 with a test ratio above 5 means the model fits its training events and does not carry over to the test split's event types. The failure is then the composition of the split. Anything else is reported as mixed. The thresholds come from the scales already on record (released and shuffled models 1.3 to 2.7 on held-out examples, README runs above 10 on test), not from the numbers to be read.

Part (b). Calibration of the membership diagnostic with models whose membership is known. All three horizons, full arm, seeds 0, 1, 2
- Each shuffled-split full checkpoint is exported on its own train and validation splits, which with its existing test export covers every example. Its training membership is known exactly.
- Report 1: ratio of means and median per-example ratio on its own train examples against its own test examples. This is the size of the advantage on trained examples for a model fitted by this code.
- Report 2: the same examples regrouped by the README split (train, test, validation), for all examples and for GDP alone. Each of these models was trained on a random 60 percent, so a README-train against README-test difference here comes from which events those splits hold and not from membership.
- Reading fixed in advance, per horizon, on the median per-example ratio of README test over README train for GDP events and for all events. The released checkpoints show 1.44, 1.20 and 1.81 for GDP and 1.45, 1.39 and 1.25 for all events at 35, 70 and 140 bars. If in at least two of three seeds our model's value is at least half as far above 1 as the released model's, the released model's difference is explained by the composition of the README splits and does not weigh against the shuffled-split hypothesis. If in at least two of three seeds our model's value is below 1.10 where the released model's is above 1.20, it is not explained by composition, and that weighs toward the released checkpoint having been trained on something closer to the README train split. Anything else is "partly explained". Whatever comes out is reported, and the hypothesis is restated accordingly.
- Label: diagnostic. No model is trained, no test set is new, and nothing here changes a primary or shuffled-pair row.

A8 (2026-11-24 12:05). After the 30-epoch extension at 35 bars. What it showed, the A4 condition for 70 and 140 bars, and the follow-ons, all written before any of them is run

What the lead has seen at this point
- Every result recorded through decision D28.
- The final exports of the six 30-epoch runs at 35 bars (jobs 2199176 to 2199181, all COMPLETED 0:0). Test MSE of the full arm 0.00092737, 0.00078245, 0.00068753 and of the text-removed arm 0.00065604, 0.00081547, 0.00076522 for seeds 0, 1, 2. Selected epochs 30, 26, 30 and 28, 30, 30. Full against text removed +41.4, -4.0 and -10.2 percent (paired z by date +3.53, -0.31, -1.18). Repeat-last-bar on the same examples 0.00031692, released checkpoint 0.00047297.
- Nothing of the runs declared below. None exists yet.

The A4 condition for 70 and 140 bars
- A4 said: "70 and 140 bars get the extension only if the 35-bar extension changes the reading of the pair and capacity allows."
- Under the A6 label nothing changes. The 35-bar pair is "not determined by three seeds" at 10 epochs and at 30 epochs.
- What changes is what the pair measures. At 10 epochs both arms stood 20 to 40 times above repeat-last-bar and had not fitted their own training data (D28), so the pair said which arm fits faster. At 30 epochs both arms stand at 2.1 to 2.9 times repeat-last-bar, the text-removed arm is at 0.89 to 1.10 times the paper's text-removed value, and the sign of seed 1 has moved from +20.8 to -4.0 percent.
- The lead judges that this meets the condition, and records that the judgment was made with the 35-bar 30-epoch test scores in view. Capacity: the brief sets no GPU-hour ceiling for funded compute, and the GTX 1080 Ti nodes have started every job of this lead within 17 minutes.

Addition 9. The 30-epoch extension at 70 and 140 bars
- Design: the A4 design with only the horizon changed. README protocol, zip order, stage-1 MOMENT, both arms, seeds 0, 1, 2, batch 10, the released learning rates and scheduler, 30 epochs, checkpoint with the lowest validation MSE. Code trees 4bada28 (full) and 5f74f68 (text removed), the ones that trained the 35-bar extension. 12 runs.
- Label: "released recipe run to the end of its learning-rate schedule", as in A4. Reported beside the 10-epoch rows, every seed, and replacing none of them.
- Reading fixed in advance, fitted or not: an arm counts as fitted at a horizon when its test MSE is below 5 times repeat-last-bar on the same examples in all three seeds (the threshold of A7). If either arm is not fitted, the pair is read as the 10-epoch pair was, as a statement about which arm fits faster.
- Reading fixed in advance, direction: the A6 rule, unchanged. "Agrees with the paper's direction" needs the full model below the text-removed model in all three seeds with date-grouped paired z beyond 2 in at least two. "Contradicts" needs the text-removed model below in all three. Anything else is "not determined by three seeds". No seed is added.
- Reading fixed in advance, the 70-bar gap: the paper has the text-removed error at 5.2 times the full model's (0.00340 against 0.00065). The ratio of text removed to full is reported per seed, and the gap counts as present in a seed if that ratio is at least 2.
- Also reported, descriptively: the released 70 and 140 bar checkpoints on the same 305 examples (already on record) and the per-epoch test MSE of each run.

Addition 10. Wrong-text check on the 30-epoch full checkpoints
- Each 30-epoch full checkpoint is scored on the README test split (305 examples) with every example given the text of another test example, once across all test examples and once within the event type. Permutation without a fixed point, permutation seed equal to the training seed, as in A6. Six evaluations at 35 bars now, twelve at 70 and 140 bars when addition 9 has finished.
- Reading, as fixed in A6: if neither permutation moves the error by more than two standard errors (date-grouped), the fitted model does not depend on which announcement it reads, and a gap between the arms is not a gap in announcement content.
- Why here: the 30-epoch models are the only fitted retrained models on the README test split, which is the same 305 examples for every seed and for the released checkpoint.
- Label: diagnostic. It is not the published text-removed ablation and does not stand in for it (constraint 9).

Addition 11. Own-train export of the 30-epoch checkpoints at 35 bars
- Each of the six 30-epoch checkpoints is exported on the README train split (916 examples), as in A7 part (a).
- Reported: ratio of means to repeat-last-bar and median per-example ratio on train and on test, beside the 10-epoch checkpoints (24 to 44 on train) and the released checkpoint (1.33 on train, 1.49 on test).
- Reading fixed in advance: the A7 threshold. A train ratio of means above 5 means the arm has not fitted its training data. If every 30-epoch run is below 5 on train, the statement "the README command does not fit its own training data" holds for 10 epochs only, and the released checkpoint's train ratio no longer rules out a longer run of the README command. The hypothesis of A5 (unseeded random split) is then restated as one of two candidate explanations of the released weights. The other is the README split with more epochs than the paper and the README state.
- Label: diagnostic, no training.

Weight-drift check on final checkpoints (A4 addition 3, declared there, no forecast involved)
- `drift.py` on the final `best_model.pth` of the six 30-epoch runs, the six 10-epoch README runs and the six shuffled runs, all at 35 bars, beside the released 35-bar checkpoint's 2.25e-4 (root mean square change of the GPT-2 blocks from the public weights).
- Read descriptively. It is one statistic of one module. If the 30-epoch checkpoints sit farther from the public weights than the 10-epoch ones and the released checkpoint sits closer than both, the statistic does not favor a longer README run as the origin of the released weights. It would not exclude one either, since the learning rate or the schedule of the authors' run is not recorded.

What does not change
- The primary rows stay the README protocol at 10 epochs, which is what the paper and the README state. The 30-epoch rows are a labeled extension at every horizon.
- No seed is added anywhere. The epoch count comes from the schedule (A4), not from a score. Every run declared here is reported whatever it shows.
