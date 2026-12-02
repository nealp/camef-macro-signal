# CAMEF reproduction: decisions

Research Lead 2. Times are laptop local (EST, UTC-5). Each entry gives the decision, the evidence it rests on, and what it rules out. Nothing here was chosen from a test score of ours.

## D01 (2026-11-23 19:34) Kickoff record

Project and objective
- Reproduce arXiv 2502.04592v2 Table 3, S&P 500 columns: MSE of the full CAMEF model against the variant with the textual component removed, at 35 five-minute bars first, then 70 and 140.
- Useful deliverable: paper and observed values side by side for both arms, the evidence level reached, and a statement of what the result supports.

Existing evidence
- None on CAMEF. EventTSLM's own history (pi_report.md) is a series of nulls for event text on the project's earnings-release panel. It does not bear on this public benchmark.

Environment
- Windows 11 laptop, WSL Ubuntu-24.04, RTX 4060 8 GB shared by three leads.
- Unity HPC through WSL alias `unity`, see `..\UNITY.md`. Colab CLI 0.7.4 in WSL as the fallback.

Budget
- Compute: ample grant compute confirmed by the CEO, no internal GPU-hour ceiling. Unity first, Colab only under the fallback rule.
- Time: working target Friday 2026-11-27 Eastern.
- Workers: at most two Scientists at once, optional. None launched at kickoff.

Non-negotiables
- The 21 constraints in section 10 of `repro_lead2_camef.md`.

## D02 (2026-11-23 19:34) Pin upstream

- Repository https://github.com/lakebodhi/CAMEF, branch `publish-camef-code`, commit `bd31b0cc327081f309d3f1510efa8855e351bb75` (committer date 2026-05-26T21:46:47+08:00, "Update README.md"). Tree `9127397b93223066a2d3b488d0b04b7b13b73e8f`.
- Local branch `repro/camef`. Push URL set to `no-push`.
- `core.autocrlf` set to false in this clone only, so the working tree is byte-identical to the upstream blobs (LF). The machine default would have checked the Python files out with CRLF.
- Upstream has no LICENSE file, no CLAUDE.md and no AGENTS.md. With no license the code is all rights reserved by default. This reproduction keeps it local, private and unmodified apart from labeled patches, and redistributes nothing.

## D03 (2026-11-23 19:38) Unity setup taken by this lead

- Took `locks\unity_setup` at 19:34, ran the preflight, allocated the workspace, wrote `..\UNITY.md`, released the lock at 19:39.
- The CEO's only Slurm account is a PI group account with no recorded authorization for EventTSLM. Asked the CEO once in the kickoff update. No Slurm job until the answer is in `UNITY.md`.
- The second SSH alias in WSL belongs to another person. One read-only identification query ran against it during the preflight. It is not used again.

## D04 (2026-11-23 19:44) The text-removed arm is a training-time setting, not a released checkpoint

Evidence
- The public Drive folder holds 15 folders `CAMEF_<SERIES>_Len<35|70|140>`, each with one `best_model.pth` and a `tokenizer/` folder. No ablation checkpoint, no `lastest_model.pth`, no `log.txt`.
- `CAMEF/model/CAMEF.py` lines 234 to 238 carry the two alternatives side by side: `## Full Model` (active, `fuse_project` over the stacked text and series embeddings) and `## Ablation (No Textual Modality)` (commented out, the series embedding alone goes to the GPT-2 blocks).
- Lines 604 to 612 do the same for the loss: `## Full Model` adds the contrastive loss, `## Ablation Model (No Textual Modality)` (commented out) uses MSE plus MAE only.
- Paper section 6.3: "Based on the full CAMEF model, we remove the corresponding neural layers, such as the RoBERTa encoder for textual modality". It does not say whether variants were retrained. The code path can only be exercised by training, because `fuse_project` is bypassed and the downstream layers have to learn from the series embedding alone.

Decision
- The text-removed arm is retrained from the published code with a minimal patch that swaps exactly those two commented alternatives. That is evidence level 2 (retraining a published configuration), with the caveat that the configuration is the authors' commented code, not a documented command.
- Feeding empty strings or zeroed text embeddings to the released full checkpoint is not the published ablation and will not be reported as such. If run at all it is a separately labeled diagnostic.

## D05 (2026-11-23 19:44) No Scientist at kickoff

- One question, a small codebase (four Python files) and three leads sharing one machine and one set of accounts. Assistants and one independent Opus verifier cover the work. Revisit if the text-removed provenance question grows into an independent sub-question.

## D06 (2026-11-23 20:00) Listing order for the primary rows: the zip order

Evidence, all independent of any score
- Upstream lists event folders with `os.listdir` and never sorts, and the default split is positional in that order.
- `dataset.zip` stores the date folders of each type in an unsorted order in which the summary files' modification times are nondecreasing (910 of 912 steps for type 1, every step for types 2 to 6). That is the creation order of the authors' pipeline, which a creation-ordered filesystem returns to `os.listdir` and to an archiver alike.

Decision
- Primary: zip order, enforced by the launcher through `zip_order.json` without editing upstream. Declared sensitivity: name-sorted order. No other order is tried, and none is picked by its score.
- What it rules out: searching over orders for the best match to the paper.

## D07 (2026-11-23 20:01) SPEC version 1 frozen before any score

- `SPEC.md` version 1 written 20:00, sha256 `eae5b81136ae0f1bffd517dd59c795c7d1dc54dbbd11dc628803f8fd8517633e` at 20:01 (CRLF form). No model had been run and no score of ours existed at that time. The first scored run comes after the three score-free checks in its section 9.

## D08 (2026-11-23 20:03) Stage on Unity while the account question is open

- Staging to scratch from the login node does not charge the Slurm account, and the brief allows it while the question is pending. It runs in parallel with the laptop downloads and does not use the laptop's link. If the CEO's answer is no, the staged files are simply left for the orchestrator to release with the workspace.

## D09 (2026-11-23 20:58) Unity is authorized, on the open partitions only

- `UNITY.md` records the CEO's answer of 20:55, given in lead 1's session: jobs against `pi_andrewlan_umass_edu` are fine, and the CEO thinks only on the general partitions, not on the group's own `lan`.
- Lead 2 reads "general" strictly: partitions with `AllowAccounts=ALL`, which are `gpu`, `gpu-preempt`, `gpu-highvram` and `gpu-preempt-highvram`. `gpupod-l40s` and `superpod-a100` carry account allow-lists (the first includes the group's account), so they are a bought-in share and are left alone unless the CEO says otherwise.
- Colab is not needed. No runtime was started and no units were spent.

## D10 (2026-11-23 20:59) Retrained arms start from the released stage-1 MOMENT weights

Evidence
- The 35-bar checkpoint's MOMENT differs from public `MOMENT-1-large` in every encoder block, and the MOMENT state is bit-identical across the 35, 70 and 140 bar checkpoints (digest fec71287da5ce1a15a0c7c3643fd81a0dfa002d08ed9622918bdec94d9984c42). RoBERTa is bit-identical to the public weights apart from the randomly initialized pooler.
- Paper appendix C.2 describes exactly this: MOMENT pre-trained in a first stage, then frozen. The released `train.py` has no first stage.

Decision
- Primary: every retrained arm loads that MOMENT state after upstream builds the model (`launch.py --moment-init`, no upstream edit). Variant "release as is": public MOMENT weights. Recorded as SPEC amendment A3 before any score.
- What it rules out: presenting a retrain from the public MOMENT weights as the paper's pipeline.

## D11 (2026-11-23 21:01) All CAMEF jobs run on 1080 Ti nodes of partition `gpu`

- The workload is a 2.4 GB model with batch-of-one RoBERTa passes, so an 11 GB card is enough (to be confirmed by the smoke job). A40, A100 and L40S nodes on the open non-preemptible partitions were fully allocated at 21:00, while dozens of 1080 Ti were free in `gpu`, which is non-preemptible.
- One GPU type for every arm, seed and horizon keeps the comparisons on matched hardware. Upstream training cannot resume, so a non-preemptible partition also avoids restarts.
- 6 CPUs and 32 GB per job. Upstream hardcodes 15 loader workers, which only read small text files.

## D12 (2026-11-23 21:24) First scored results, released checkpoints

- Read after SPEC v1 and amendments A1 to A3. Under the primary (zip) order the released full model gives batch-mean MSE 0.00047297, 0.00063260 and 0.00086787 at 35, 70 and 140 bars, against 0.00048860, 0.00064780 and 0.0010756 in paper Table 2. Under the sorted order it gives 0.00037219, 0.00048958 and 0.00084098.
- The primary order stays the zip order, as fixed in D06 before any score. The sorted rows are reported beside it. No other order is tried, although a deterministic checkpoint that misses the paper by 2 to 19 percent shows that the test set or the checkpoint behind the paper is not exactly what the release gives.
- Because the order moves the 35 and 70 bar scores by about 24 percent, the retrained arms are also run under the sorted order, as SPEC section 9 provides.
- Looked for an environment cause of the 2 to 3 percent gap after seeing it: momentfm 0.1.4 (pinned by `moment.yml`) was published 2025-03-19, after the checkpoints were made, so training used 0.1 or 0.1.1. A source diff of 0.1.1 against 0.1.4 shows only renamed dropout arguments, keyword-only signatures and an extra reduction option. Nothing in the evaluation path changed, so no momentfm variant is run. The declared transformers 4.33.3 variant (A1) is run as planned.

## D13 (2026-11-23 21:24) The repeat-last-bar forecast is reported beside every row

- On the same test examples and in the same scaled units, repeating the last input bar gives batch-mean MSE 0.00031692, 0.00035484 and 0.00059425 at 35, 70 and 140 bars (zip order), lower than the released full model and lower than the printed full-model values of the paper.
- It is a labeled diagnostic and not part of the reproduction rows. It is reported because it changes what a gap between the two arms can mean: both arms can be worse than a forecast that uses neither text nor a model.

## D14 (2026-11-23 21:28) Released-checkpoint rows verified independently

- Verifier-1 (Opus subagent, no part in producing the numbers) returned VERDICT: CONFIRMED WITH NOTES in `reports/verification_released_ckpt.md`. With its own code it recomputed every aggregate from `pred.npz` (agreement to 3.5e-18), rebuilt the split from the raw files (305 of 305 test ids in the same order in all six runs), refit the scaler (agreement to 7e-11), checked one CPI example of 2023-02-14 against the raw series, and confirmed the repeat-last-bar numbers and the shared-window counts.
- Its one correction: the lead mistyped the 140-bar sorted-order MAE in the table handed to it (0.02021019 for 0.0202101672). Corrected in the table. No reported MSE was affected.
- Its note that the paper prints Table 3 as Table 2 truncated to five decimals, not rounded, is adopted: the text-removed cells 0.00074, 0.00340 and 0.00120 are read as intervals of the form [x, x + 0.00001).
- The released-checkpoint rows now stand at evidence level 1 with independent verification of the arithmetic and the sample. The comparison against the text-removed control is still open.

## D15 (2026-11-23 21:46) Declared environment variant: no effect

- The released checkpoints evaluated under transformers 4.33.3 (jobs 2191497 to 2191499) give the same MSE and MAE as under 4.43.1 to the last digit at 35, 70 and 140 bars. Amendment A1 is closed: the 2 to 19 percent gap to the paper is not a library effect.
- What is left as an explanation, none of it checkable from the release: a test set that differs from the zip order's at the two type boundaries, or a checkpoint other than the one behind the table.

## D16 (2026-11-23 23:04) Mid-training read: the released recipe fits slowly, three labeled additions declared

- Observation at 22:59 from the training logs (5 to 6 of 10 epochs): 35-bar test MSE 0.02 to 0.04 for the text-removed arm and 0.14 to 0.19 for the full arm, 40 to 400 times the paper's scale. The full arm sits at its starting error for 3 to 4 epochs first. All 33 training jobs are healthy at about 23 minutes per epoch.
- What the code says: `residual_project` (an MLP on the z-scored input) is the only path that carries the index level, MOMENT normalizes each window, every trained module but `fuse_project` and `bert_linear` runs at 1e-5 with Adam and a StepLR that decays 0.8 every 2 epochs, and the train loader is not shuffled. `train.py` defaults to 5 epochs. The paper says 10.
- Decision: keep every running job and keep the 10-epoch rows as primary. Declare three additions in SPEC amendment A4 before any retrained arm finishes: a conditional 30-epoch extension (trigger on validation), a text-permutation diagnostic on the released checkpoints, and a weight-drift check.
- Why the permutation diagnostic: it asks the CEO's question of the one artifact the authors did release, without retraining. It is labeled and does not stand in for the ablation.
- Alternatives rejected: stopping the 10-epoch jobs (they are the published protocol), raising the learning rate or shuffling the train loader (corrections chosen after seeing partial scores), caching text embeddings to speed training (RoBERTa runs with dropout during training, so cached embeddings would change the protocol).

## D17 (2026-11-23 23:12) The released checkpoints were not produced by a longer run of the README command

- Evidence: weight-drift check (job 2195272). Released GPT-2 blocks sit 2.3e-4 to 2.7e-4 (root mean square) from the public weights. Ours are at 3.9e-4 to 4.7e-4 after 6 of 10 epochs, with test error 40 to 400 times higher.
- Consequence for E30: a longer run can still show whether the two arms meet, so the conditional extension stays as declared, but it is no longer the leading explanation of the gap.
- Decision: declare two more additions in SPEC A4 before running them. A split-membership diagnostic of the released 35-bar checkpoint on our train and validation splits, and, only if that shows no train-against-test gap, a shuffled-split variant with upstream's own `--shuffle` flag.
- Uncertainty: the drift comparison rests on one statistic of one module. It says the released weights are near the public ones. It does not say what the authors ran.

## D18 (2026-11-23 23:31) Upstream's first code commit shuffles before the split: the paper's test set is a random draw

- Evidence: `train.py` and `test.py` at upstream commit 21ab5f4 (2025-08-08) hardcode `shuffle = True` with no seed. The membership diagnostic shows no train-against-test gap for the released 35-bar checkpoint on the README split (ratio to repeat-last-bar 1.33 train, 1.49 test, 1.43 validation). The weight-drift check (D17) and the slow fit of the README command point the same way.
- Decision 1: run addition 5 of SPEC A4 now (shuffled split, both arms, three seeds, 35 bars). It is the closest thing to the original protocol that the release supports. Evidence level 2, labeled, with the caveat that each seed is its own random test set and that events on one date can sit on both sides of the split (about 15 percent of test examples in a random draw).
- Decision 2: the level 1 claim is narrowed. The released checkpoints give errors of the paper's size on the README split, and the paper's 35-bar value sits at the 82nd percentile of the released model's score over random test draws. That is consistency with the paper, not a reproduction of its held-out score.
- Decision 3: the README-protocol retrained rows stay primary as frozen, and the E30 extension stays conditional as declared.
- Alternatives rejected: replacing the primary rows with the shuffled variant (the specification was frozen before any score and the README is the authors' current instruction), or asking the authors for their split (no contact is allowed).
- Uncertainty: nothing in the release records what the authors actually ran for the tables. The reading rests on their first code commit, on the checkpoints' behavior and on the tokenizer file layout.

## D19 (2026-11-23 23:44) Text-permutation diagnostic: wrong text costs nothing at 35 and 70 bars and 5 to 8 percent at 140

- Result (18 evaluations of the released checkpoints, README split, zip order): MSE change with another example's text is -6.7 to +4.0 percent at 35 bars, -1.1 to +6.1 percent at 70 bars and +4.7 to +8.4 percent at 140 bars. Paired z is below 1.2 in absolute value at 35 and 70 bars and 1.1 to 2.9 at 140 bars. About half of the examples get worse in every case. The forecast does move (squared shift 6 to 26 percent of the squared error).
- For comparison, the paper's text-removed MSE is 54 percent (35), 425 percent (70) and 12 percent (140) above its full model.
- Reading: the released model's accuracy at 35 and 70 bars does not depend on being given the right announcement. At 140 bars the right text is worth a few percent to this checkpoint.
- Two limits on that reading. It is not the published ablation (constraint 9), which removes the text path in training. And after A5 the checkpoint has probably been trained on most of these examples with their own texts, so the 140-bar effect may be recall of trained examples and not use of the announcement's content. The diagnostic cannot separate the two.

## D20 (2026-11-24 00:02) The level 1 claim, restated for all three horizons

- Evidence: the released checkpoints evaluated on every example of the README split (train, test, validation exports) and resampled into random 20 percent draws. Paper values sit at the 82nd (35 bars), 87th (70) and 86th (140) percentile of the draws. The released 35-bar checkpoint on three seeded shuffled test sets scores 0.000446, 0.000485 and 0.000478.
- Claim that the evidence supports: the released checkpoints give test errors of the size the paper reports, on test sets drawn the way the original scripts drew them. The exact Table 2 numbers cannot be reproduced because the draw was not seeded or saved.
- Claim that it does not support: that those errors are held-out errors. Under the original scripts a stand-alone evaluation scores a fresh random draw, most of which the checkpoint was trained or validated on.
- The repeat-last-bar forecast beats the released model in every one of 20,000 draws at every horizon, by a ratio of about 1.4 to 1.5.
- The README-split rows keep their place in the record as the frozen primary evaluation, with this reading attached.

## D21 (2026-11-24 00:53) First retrained pair under the README protocol: neither arm reaches the paper's scale in 10 epochs

- Result at 35 bars, zip order, stage-1 MOMENT, 10 epochs, test MSE of the best-validation checkpoint (jobs 2190646 to 2190651): seed 0 full 0.01207578 and text removed 0.00630991, seed 2 full 0.00996180 and text removed 0.01099868, seed 1 text removed 0.01066502 with the full arm still on its last epoch (job 2191755). Every export equals its training log at the best epoch.
- Against the paper (full 0.00048860, text removed 0.00074): 13 to 25 times higher in both arms. The sign of the difference between the arms changes with the seed (+91 percent, -9 percent). The repeat-last-bar forecast on the same examples is 0.00031692.
- Reading: the README command at the paper's 10 epochs does not reproduce either row of Table 3, and its two arms cannot be ranked. This is a failure of the released training command, localized to the split it uses (D18), not a statement about the text.
- The E30 trigger of SPEC A4 has fired on validation (text removed 0.00764 over three seeds, full above 0.0060 whatever seed 1 ends at). Six 30-epoch runs submitted at 00:52 (jobs 2199176 to 2199181).
- First look at the shuffled-split runs after 3 to 4 of 10 epochs (partial, from the logs): test MSE 0.0016 to 0.0033 for the full arm and 0.0021 to 0.015 for the text-removed arm, already several times below the README protocol's final values. Mixed batches are what the released code needs to fit.

## D22 (2026-11-24 02:12) README protocol complete at all three horizons. Shuffled-split condition met, 70 and 140 bar shuffled pairs submitted

README protocol, zip order, stage-1 MOMENT, 10 epochs, test MSE of the best-validation checkpoint (28 jobs, all COMPLETED with exit 0, every export equal to its training log at the best epoch)

| horizon | seed | full retrained | text removed | full against text removed | paper full / text removed |
|---|---|---|---|---|---|
| 35 | 0 | 0.01207578 | 0.00630991 | +91.4% | 0.00048860 / 0.00074 |
| 35 | 1 | 0.01288838 | 0.01066502 | +20.8% | |
| 35 | 2 | 0.00996180 | 0.01099868 | -9.4% | |
| 35 | mean | 0.01164199 | 0.00932454 | +24.9% | |
| 70 | 0 | 0.02213389 | 0.01390622 | +59.2% | 0.00064780 / 0.00340 |
| 70 | 1 | 0.02236996 | 0.01436064 | +55.8% | |
| 70 | 2 | 0.00521057 | 0.01270970 | -59.0% | |
| 70 | mean | 0.01657148 | 0.01365886 | +21.3% | |
| 140 | 0 | 0.00708478 | 0.00649351 | +9.1% | 0.0010756 / 0.00120 |
| 140 | 1 | 0.01101505 | 0.00635486 | +73.3% | |
| 140 | 2 | 0.00698057 | 0.01540142 | -54.7% | |
| 140 | mean | 0.00836013 | 0.00941659 | -11.2% | |

- Labeled variants at 10 epochs. Table-flag ablation at 35 bars (text removed, contrastive term kept): 0.00978367, 0.00531960, 0.01409741, mean 0.00973356. Public MOMENT weights, seed 0: 35 bars 0.02583358 full and 0.00866104 text removed, 70 bars 0.03487527 and 0.00608295, 140 bars 0.00886450 and 0.00576416. Sorted listing order at 35 bars: full 0.04324772, 0.01749337, 0.00637557 and text removed 0.01549863, 0.01287358, 0.00381899.
- Reading: under the README command at 10 epochs the full model is 6.5 to 35 times above the paper's full-model value and the text-removed model is 3.7 to 15 times above the paper's text-removed value (the smallest factor is the 70-bar text-removed row, where the paper's own number is large). The full arm is the worse one in 6 of 9 seed and horizon cells and the better one in 3, and the sign follows the seed: seeds 0 and 1 favor the text-removed arm at every horizon, seed 2 favors the full arm at every horizon. Both arms are 11 to 63 times worse than a repeat-last-bar forecast. The README protocol does not reproduce Table 3 at any horizon and does not rank the arms.
- The 30-epoch runs repeat the 10-epoch runs exactly over their first three epochs (validation and test MSE equal to five digits in all six runs), so the pipeline is deterministic for a seed and the extension will contain the 10-epoch result as its tenth epoch.

Shuffled-split condition of SPEC A5
- Read at 02:08 from the training logs of the six 35-bar shuffled runs, at epochs 7 to 8 of 10 (partial): full arm test MSE 0.00086 (seed 0), 0.00052 (seed 1), 0.00050 (seed 2). Text-removed arm 0.00074, 0.00089, 0.00124. The paper reports 0.00048860 and 0.00074.
- Decision: the condition "the 35-bar shuffled pair reaches the paper's error scale" is met. It is a condition on scale, not on which arm is ahead, and with the learning rate at 51 percent of its start in epochs 7 to 8 and 41 percent in the last two, the remaining epochs cannot move either arm by an order of magnitude. Waiting for the final epoch would cost about an hour of queue time and change nothing in the decision.
- Submitted at 02:09: 70 and 140 bars, both arms, seeds 0, 1, 2, 10 epochs, stage-1 MOMENT, upstream `--shuffle` with the launcher's seed (jobs 2202278 to 2202289), and the released 70 and 140 bar checkpoints on the same six shuffled test sets for reference (jobs 2202290 to 2202295).
- The 35-bar shuffled rows will be taken from the finished runs and the exports, not from this partial read.

## D23 (2026-11-24 03:09) Shuffled split at 35 bars: the released code reaches the paper's error scale in 10 epochs, and three seeds do not determine which arm is ahead

Original-script protocol (shuffled split), 35 bars, zip order, stage-1 MOMENT, 10 epochs, test MSE of the best-validation checkpoint (jobs 2196505 to 2196510, all COMPLETED 0:0, evidence level 2, not yet verified independently). Each seed has its own test set of 305 examples, shared by its two arms.

| seed | full retrained | text removed | full against text removed | paired z by date | examples where full is better | repeat-last-bar | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|
| 0 | 0.00086137 | 0.00055255 | +55.9% | +3.75 | 36.1% | 0.00031737 | 0.00044628 |
| 1 | 0.00045417 | 0.00098505 | -53.9% | -3.19 | 57.0% | 0.00034503 | 0.00048486 |
| 2 | 0.00049905 | 0.00089102 | -44.0% | -4.35 | 56.1% | 0.00034114 | 0.00047808 |
| mean | 0.00060486 | 0.00080954 | -25.3% | | | | |

Paper Table 3: full 0.00048 (Table 2: 0.00048860), text removed 0.00074, full 34 percent below.

- Checks: every export equals its training log at the best epoch (difference 0.00e+00), both arms of a seed hold identical ids and targets, and the test ids equal the CPU rebuild of the split (`shuffled_splits.json`).
- Finding 1: with the events shuffled before the split, the released code brings both arms to the paper's error scale in the paper's 10 epochs (0.00045 to 0.00099), against 0.006 to 0.013 under the README command on the same data and code. The README command differs from the original scripts in exactly the property that decides whether the model fits. This is the localization of the failed README reproduction.
- Finding 2, by the rule fixed in A6: the direction is not determined by three seeds. The full arm is 44 and 54 percent below the text-removed arm in seeds 1 and 2 and 56 percent above it in seed 0, each time by more than three standard errors on that seed's examples. The three-seed mean (0.00060 against 0.00081, full 25 percent below) and two single seeds lie close to the paper's pair, and the third contradicts it.
- Finding 3: one run's own test MSE moves by as much between epochs as the arms differ. Over epochs 7 to 10 the range is 0.00045 to 0.00068 (full, seed 1), 0.00048 to 0.00099 (full, seed 2), 0.00055 to 0.00084 (text removed, seed 0), 0.00089 to 0.00211 (text removed, seed 1). A single table cell from one run and one selected epoch cannot carry a 34 percent claim.
- Finding 4, date overlap (A6 addition 6): 43, 40 and 52 of the 305 test examples share their date with a train example. The picture is the same on both parts. On examples whose date is not in train the difference is +67.5, -53.7 and -42.7 percent, on the overlapping ones +40.8, -50.3 and -46.0 percent. Same-date windows do not explain either sign.
- Finding 5: no arm in any seed beats the repeat-last-bar forecast (0.00032 to 0.00035). The best run is 1.3 times above it.
- The wrong-text check on these three full checkpoints (A6 addition 7) was submitted at 03:07 (jobs 2204206 to 2204211).
- Not done, by the rule in A6: no further seeds are added now that the numbers are seen. More seeds are the obvious next experiment and are listed for the CEO as a follow-up, not run.

## D24 (2026-11-24 03:15) Wrong-text check on our own shuffled full models at 35 bars: the full model's error does not depend on which announcement it reads

- Evidence (jobs 2204206 to 2204211, labeled diagnostic, A6 addition 7): each retrained shuffled full checkpoint scored on its own test set with every example given another test example's announcement.

| seed | full, own text | full, text of another example (any type) | full, text of another example (same type) | text-removed arm | gap between arms |
|---|---|---|---|---|---|
| 0 | 0.00086137 | 0.00077873 (-9.6%, z -1.78) | 0.00089646 (+4.1%, z +0.68) | 0.00055255 | full 55.9% above |
| 1 | 0.00045417 | 0.00044831 (-1.3%, z -0.28) | 0.00048035 (+5.8%, z +1.83) | 0.00098505 | full 53.9% below |
| 2 | 0.00049905 | 0.00052494 (+5.2%, z +0.99) | 0.00047425 (-5.0%, z -1.07) | 0.00089102 | full 44.0% below |

- The forecast does move with the text (squared shift 14 to 26 percent of the squared error), so the text path is active. The accuracy does not move: 47 to 53 percent of the examples get worse, the rest get better.
- Reading, by the rule fixed in A6: neither permutation moves the error, so a gap between the arms comes from what the text path does to training (more parameters in the forward path, a contrastive term in the loss, a different optimization path from the same seed) and not from the announcement. In the two seeds where the full model matches the paper's advantage, it keeps that advantage when it reads the wrong announcement, including one of a different event type.
- This agrees with the same check on the authors' released checkpoint at 35 bars (D19: -6.7 to +4.0 percent), with the difference that here the train membership is known and every test example is held out from training.
- Limits: it is not the published ablation. It tests whether the fitted full model uses the content of the announcement at test time. It cannot rule out that training with texts shapes the series path in some useful way, which is exactly the "what the text path does to training" reading, and with three seeds that effect has no determined sign either (D23).
- What stands for the CEO's question at 35 bars: the released README command does not reproduce Table 3. The original shuffled protocol reaches the paper's error scale, gives the paper's direction in two of three seeds and the opposite in the third, and in no seed does the full model's accuracy depend on reading the right announcement. No model beats a repeat-last-bar forecast.

## D25 (2026-11-24 05:52) Shuffled split at 70 and 140 bars: the paper's fivefold gap at 70 bars does not appear in any seed, and 140 bars is not determined

Original-script protocol (shuffled split), zip order, stage-1 MOMENT, 10 epochs, test MSE of the best-validation checkpoint (jobs 2202278 to 2202289, all COMPLETED 0:0, evidence level 2, not yet verified independently). Each seed has its own test set of 305 examples, shared by its two arms.

| horizon | seed | full retrained | text removed | full against text removed | paired z by date | examples where full is better | best epoch full / removed | repeat-last-bar | released checkpoint, same examples |
|---|---|---|---|---|---|---|---|---|---|
| 70 | 0 | 0.00186075 | 0.00056843 | +227.3% | +8.24 | 24.3% | 7 / 7 | 0.00037478 | 0.00062536 |
| 70 | 1 | 0.00076645 | 0.00076104 | +0.7% | -0.15 | 56.7% | 10 / 10 | 0.00045403 | 0.00072169 |
| 70 | 2 | 0.00125576 | 0.00086347 | +45.4% | +5.13 | 31.8% | 4 / 9 | 0.00040015 | 0.00057282 |
| 70 | mean | 0.00129432 | 0.00073098 | +77.1% | | | | | |
| 140 | 0 | 0.00101202 | 0.00125441 | -19.3% | -1.28 | 42.6% | 10 / 10 | 0.00059908 | 0.00090060 |
| 140 | 1 | 0.00122476 | 0.00128362 | -4.6% | -0.89 | 50.2% | 9 / 9 | 0.00082642 | 0.00124323 |
| 140 | 2 | 0.00277802 | 0.00223325 | +24.4% | +4.04 | 41.0% | 6 / 4 | 0.00075658 | 0.00123405 |
| 140 | mean | 0.00167160 | 0.00159043 | +5.1% | | | | | |

Paper Table 3: 70 bars full 0.00064 (Table 2: 0.00064780) and text removed 0.00340, full 81 percent below. 140 bars full 0.00107 (Table 2: 0.0010756) and text removed 0.00120, full 10 percent below.

- Checks: every export equals its training log at the best epoch (difference 0.00e+00), both arms of a seed hold identical ids and targets, and the test ids equal the CPU rebuild of the split.
- Reading at 70 bars by the rule fixed in A6, on upstream's test MSE: the text-removed arm is below the full arm in all three seeds, which the rule calls "contradicts the paper's direction". The lead qualifies this: in seed 1 the two arms are level (0.7 percent, z -0.15, and the plain mean over examples has the opposite sign at -1.1 percent). On the held-out part of addition 6 (test dates not in train) the difference is +215.4, -4.3 and +53.9 percent, which the rule calls "not determined by three seeds". The plain statement that both readings support: the text-removed arm is far ahead in two seeds (z +8.24 and +5.13) and level with the full arm in the third, and the full model is ahead by a clear margin in none.
- The published 70-bar gap is the largest in Table 3 and rests on a text-removed error of 0.00340. Our text-removed arm gives 0.00057 to 0.00086 under the shuffled split, 3.9 to 6.0 times lower than the paper's value, and 0.01271 to 0.01436 under the README command, 3.7 to 4.2 times higher. Neither protocol returns the published text-removed value at 70 bars.
- Reading at 140 bars: not determined by three seeds, on all test examples (-19.3, -4.6, +24.4 percent) and on the held-out part (-6.8, -10.5, +18.4 percent). Seeds 0 and 1 land on the paper's pair in scale (full 0.00101 and 0.00122 against 0.00108, text removed 0.00125 and 0.00128 against 0.00120) with the paper's sign, but below two standard errors (z -1.28 and -0.89). In seed 2 both arms end at about twice that error, validation selects epochs 6 and 4, and the text-removed arm is ahead (z +4.04).
- Over the three horizons under this protocol the full arm is ahead in 4 of 9 seed and horizon pairs on upstream's aggregate. Beyond two standard errors it is ahead in 2 (35 bars, seeds 1 and 2) and behind in 4 (35 bars seed 0, 70 bars seeds 0 and 2, 140 bars seed 2).
- Instability within a run remains as large as the arm difference. Over epochs 7 to 10 the full model's test MSE at 70 bars, seed 2, ranges from 0.00121 to 0.00318. At 140 bars, seed 2, both arms get worse after the selected epoch (0.00381 to 0.00584 and 0.00325 to 0.00426).
- No arm in any seed beats the repeat-last-bar forecast at 70 or 140 bars. The best run is 1.48 times above it.
- The wrong-text check on these six full checkpoints (A6 addition 7) was submitted at 05:49 (jobs 2207521 to 2207532), before the scores above were read.
- Not done, by the rule in A6: no further seeds.

## D26 (2026-11-24 05:57) Wrong-text check at 70 and 140 bars: as at 35 bars, the full model's error does not depend on which announcement it reads

- Evidence (jobs 2207521 to 2207532, labeled diagnostic, A6 addition 7): each retrained shuffled full checkpoint scored on its own test set with every example given another test example's announcement. Submitted before the 70 and 140 bar pair scores were read.

| horizon | seed | full, own text | full, text of another example (any type) | full, text of another example (same type) | text-removed arm | gap between arms |
|---|---|---|---|---|---|---|
| 70 | 0 | 0.00186075 | 0.00196196 (+5.4%, z +1.04) | 0.00181455 (-2.5%, z -0.65) | 0.00056843 | full 227.3% above |
| 70 | 1 | 0.00076645 | 0.00075086 (-2.0%, z -0.46) | 0.00073589 (-4.0%, z -0.96) | 0.00076104 | level (full 0.7% above) |
| 70 | 2 | 0.00125576 | 0.00131564 (+4.8%, z +1.11) | 0.00125346 (-0.2%, z -0.00) | 0.00086347 | full 45.4% above |
| 140 | 0 | 0.00101202 | 0.00099479 (-1.7%, z -0.67) | 0.00097912 (-3.3%, z -1.63) | 0.00125441 | full 19.3% below |
| 140 | 1 | 0.00122476 | 0.00127054 (+3.7%, z +1.46) | 0.00123481 (+0.8%, z +0.25) | 0.00128362 | full 4.6% below |
| 140 | 2 | 0.00277802 | 0.00279970 (+0.8%, z +0.64) | 0.00278569 (+0.3%, z +0.08) | 0.00223325 | full 24.4% above |

- Over all 18 wrong-text evaluations on our own checkpoints (three horizons, three seeds, two schemes) the error changes by -9.6 to +5.8 percent. The paired z stays between -1.78 and +1.83, and 45 to 54 percent of the examples get worse. The sign is negative in 9 and positive in 9.
- The forecast moves less with the text as the horizon grows: the squared shift is 14 to 26 percent of the squared error at 35 bars, 8 to 16 percent at 70 bars and 2 to 8 percent at 140 bars.
- Reading, by the rule fixed in A6: neither permutation moves the error at any horizon, so where the arms differ the difference comes from what the text path does to training, not from the announcement. The one seed with the paper's sign at 140 bars beyond a few percent (seed 0, full 19.3 percent below) keeps that margin with the wrong text.
- Difference from the authors' released 140-bar checkpoint, where the same check raised the error by 4.7 to 8.4 percent with z up to 2.9 (D19): our retrained 140-bar models show no such rise (-3.3 to +3.7 percent). The lead does not interpret this difference. The released checkpoint's training set is unknown.
- Limits as in D24: a diagnostic, not the published ablation. It tests use of the announcement's content at test time by a fitted model.

## D27 (2026-11-24 06:14) Second independent verification: CONFIRMED WITH NOTES. Three readings corrected, one calibration diagnostic declared

- Verifier-2 (Opus subagent, high effort, no part in producing the numbers) returned VERDICT: CONFIRMED WITH NOTES in `reports\verification_retrained.md`. The lead read the report in full.
- What it confirmed with its own code: all 1770 compared numbers of `lead_numbers_retrained.md` and its addendum at printed precision, with no mismatch. All 111 exports recompute from `pred.npz` (largest difference 2.1e-17). All 51 training exports equal their training log at the best-validation epoch, difference exactly 0. Every compared pair has identical ids, targets and inputs. The three pairs of code trees differ only in the five labeled lines of `CAMEF/model/CAMEF.py`, with byte-identical diffs, and the README, shuffled and 30-epoch runs of an arm ran the same model code. All nine shuffled splits rebuild from the seed with its own code and equal `shuffled_splits.json`. The scalers refit from `SP500.csv` to 8.7e-11. Every export's raw windows equal the CSV rows. The permutation runs swap every text the forecast reads. The upstream history is as stated. The six 30-epoch runs equal the 10-epoch runs in epochs 1 to 10.
- Claims K2, K3, K5, K6, K8, K9, K11, K12, K13 and K14: supported. K4 and K7: supported with notes. K1: supported except one bound. K10, first part: supported only as a weaker statement. K15: arithmetic confirmed, caveat supported and strengthened in one half, kept as a hypothesis in the other.

Corrections adopted
1. Bound in K1 and in D22: the 18 primary README-protocol runs are 10.7 to 63 times above the repeat-last-bar forecast, not 11 to 63. The lead had rounded 10.69 up. Also noted: three of the nine README-protocol sign cells are within two standard errors (35 bars seeds 1 and 2, 140 bars seed 0), so "the sign follows the seed" holds on point estimates.
2. Membership (K10, D18, D20, SPEC A5): the reading is weakened as written in SPEC amendment A7, correction 1. The shuffled-training statement about the released checkpoints is the leading hypothesis and not a finding. What stays a finding: the first code commit shuffles with no seed, and the released code reaches the paper's error size only with the shuffle.
3. Independence (K4, D25): the 35 and 70 bar shuffled runs of a seed share one split, so tallies over nine horizon and seed pairs do not count nine independent test sets. Per-horizon readings stand.
4. K15, the declared paper-style comparison: on the same examples the released checkpoint is also 87.6 to 97.2 percent below our own retrained full model under the README protocol, and below it in 7 of 9 shuffled pairs. Its margin over the text-removed model therefore separates the released checkpoint from any 10-epoch retrain of this code and cannot be read as a text effect.
5. Two facts about the published recipe that the lead had not recorded. Upstream's `train` never returns the model to training mode after the first per-epoch evaluation, so every retrained run, in both arms, trains without dropout from epoch 2. And neither form of the ablation keeps feature fusion: `fuse_project` is bypassed in both, as SPEC item F says of the code, while the table's flags mark fusion as kept.
6. On the paired z: it measures the test examples of one run and not the randomness of training. Two arms with the same seed are separate training runs on the same split. A z beyond 2 in one seed is not evidence of a difference between the arms in general. The lead's report already says this and now says it where the z values are first shown.

Decision: one more labeled diagnostic, declared in SPEC amendment A7 before it is run
- Why: correction 2 leaves the question of how the released checkpoints were trained more open than the lead had written. Two cheap exports on our own checkpoints can narrow it without any training. Part (a) asks whether the README command fits its own training data, which separates a failure to fit from a failure to carry over across event types. Part (b) measures on models of known random membership how large a README-train against README-test difference arises from the composition of those splits alone.
- Cost: 24 evaluation jobs, about 4 GPU-hours.
- Alternatives rejected: leaving the weakened reading as it is (cheap evidence exists), and more training seeds (ruled out by A6).
- The verifier will be asked to check these exports and the 30-epoch runs in one short follow-up.

## D28 (2026-11-24 06:39) Own-split exports: the README command does not fit its own training data, and the membership diagnostic cannot tell how the released checkpoints were trained

Evidence: 24 exports declared in SPEC amendment A7 before they were run (jobs 2207949 to 2207972, labeled diagnostic, no training). Full tables in `RUN_LEDGER.md`, wave 10.

Part (a), README-protocol checkpoints at 35 bars on their own train split (916 examples) and test split (305 examples). Ratio of the model's mean squared error to the repeat-last-bar forecast's

| arm | seed | train | test |
|---|---|---|---|
| full | 0 | 36.0 | 38.0 |
| full | 1 | 43.7 | 40.1 |
| full | 2 | 41.5 | 31.1 |
| text removed | 0 | 24.0 | 19.7 |
| text removed | 1 | 39.1 | 33.3 |
| text removed | 2 | 36.1 | 34.6 |

- Reading by the rule fixed in A7: every train ratio is far above 5, so in 10 epochs the README command has not fitted its own training data in either arm. Its failure is a failure to fit, not a failure to carry over from the train split's event types to the test split's. The error on the events it was trained on is as large as on the events it never saw.
- The candidate cause is the order of training: without the shuffle the train loader presents one event type after another. That is a candidate. No run isolates it from the other thing the flag changes (which events are in train).
- Consequence for the released checkpoints: on the README train split the released 35-bar model stands at a ratio of 1.33. The README command at 10 epochs stands at 24 to 44 on the same examples. The released checkpoints were not produced by the README command as published, whatever split they used.

Part (b), shuffled-split full checkpoints, whose training membership is known exactly

- Report 1, own train against own test, ratio of means: 2.22 against 2.73, 1.28 against 1.33, 1.71 against 1.45 (35 bars, seeds 0 to 2). 4.17 against 4.93, 1.52 against 1.70, 3.05 against 3.13 (70 bars). 1.60 against 1.69, 1.43 against 1.52, 3.15 against 3.60 (140 bars). The test ratio is 0.85 to 1.23 times the train ratio, higher in 8 of 9 models. The median per-example ratio differs by -5 to +24 percent. A model fitted by this code in 10 epochs is only a little better on the examples it was trained on.
- Report 2, the same examples regrouped by the README split. Median per-example ratio on README test over README train:

| horizon | events | released checkpoint | our shuffled models, seeds 0, 1, 2 | at least half the released difference in |
|---|---|---|---|---|
| 35 | all | 1.45 | 1.64, 1.38, 1.15 | 2 of 3 |
| 35 | GDP | 1.44 | 2.10, 1.56, 1.53 | 3 of 3 |
| 70 | all | 1.38 | 1.65, 1.35, 2.13 | 3 of 3 |
| 70 | GDP | 1.20 | 1.63, 1.57, 3.25 | 3 of 3 |
| 140 | all | 1.25 | 1.53, 1.23, 0.98 | 2 of 3 |
| 140 | GDP | 1.82 | 2.82, 1.44, 1.15 | 2 of 3 |

- Reading by the rule fixed in A7: at every horizon, for all events and for GDP alone, the released checkpoint's README-train against README-test difference is explained by the composition of the README splits. Models that were trained on a random 60 percent show the same difference, often a larger one. The median check that the second verifier raised therefore does not weigh against the shuffled-split hypothesis.
- What this does and does not establish. The membership diagnostic of SPEC A4 has little power in either direction: the advantage on trained examples is small (report 1) and the README splits differ in difficulty by themselves (report 2). It neither confirms nor contradicts that the released checkpoints were trained on a random split. That statement stays the leading hypothesis, and it now rests on three things that are findings: the first code commit shuffles with no seed, the README command cannot fit even its training data in 10 epochs, and the same code with the shuffle reaches the paper's error size in 10 epochs.
- A second consequence: since trained examples are scored only a little better than held-out ones by a model of this kind, the worry that the released-checkpoint rows are inflated by membership is small in size if the released model was trained the way ours were. It remains unknown how it was trained.
- Decision: the report states the hypothesis with this evidence and this limit. The verifier is asked to check these exports together with the 30-epoch runs in one follow-up.

## D29 (2026-11-24 12:08) Run for 30 epochs, the README command does fit at 35 bars. The text still gives no determined gain. The localization of D23 to D28 is restated

Evidence: the six runs declared in SPEC A4 (jobs 2199176 to 2199181, all COMPLETED 0:0, 62.89 GPU-hours). README protocol at 35 bars with 30 epochs instead of 10, both arms, seeds 0, 1, 2. Tables in `RUN_LEDGER.md`, "Wave 5 training". Not yet independently verified.

| seed | full, 30 epochs | text removed, 30 epochs | full against text removed | paired z by date | examples where full is better | selected epoch full / removed | released checkpoint against text removed |
|---|---|---|---|---|---|---|---|
| 0 | 0.00092737 | 0.00065604 | +41.4% | +3.53 | 23.3% | 30 / 28 | -27.9% (z -2.31) |
| 1 | 0.00078245 | 0.00081547 | -4.0% | -0.31 | 38.7% | 26 / 30 | -42.0% (z -3.10) |
| 2 | 0.00068753 | 0.00076522 | -10.2% | -1.18 | 37.0% | 30 / 30 | -38.2% (z -4.47) |
| mean | 0.00079912 | 0.00074558 | +7.2% | | | | -36.6% |

Same 305 README test examples in every row. Repeat-last-bar 0.00031692, released checkpoint 0.00047297. Paper: full 0.00048860, text removed 0.00074.

What it shows
- Error size. Both arms fall from 20 to 40 times repeat-last-bar at 10 epochs to 2.1 to 2.9 times at 30 epochs. The text-removed arm is at 0.89 to 1.10 times the paper's text-removed cell (mean 1.01). The full arm is at 1.41 to 1.90 times the paper's full cell (mean 1.64) and 1.45 to 1.96 times the released checkpoint on the same examples.
- Direction, by the A6 rule: not determined by three seeds. The text-removed model is ahead in seed 0 beyond three standard errors, and the full model is ahead in seeds 1 and 2 within 1.2 standard errors. In all three seeds the full model has the lower error on a minority of the examples (23 to 39 percent).
- The paper's two 35-bar cells can each be produced from the release, but not as a pair from one procedure. The released checkpoint gives the full cell (0.00047297 against 0.00048860). The text-removed path retrained for 30 epochs gives the text-removed cell (0.00066 to 0.00082 against 0.00074). The distance between those two is 28 to 42 percent, the size of the paper's 34 percent. The full model retrained by the same procedure lands on the text-removed side (0.00069 to 0.00093), 45 to 96 percent above the released checkpoint. So what separates the released checkpoint from a retrained model is not the text. The second verifier made the same point for the 10-epoch runs.
- Trajectory. Epochs 1 to 10 reproduce the 10-epoch runs to the last printed digit. The test MSE is still above 5 times repeat-last-bar at epoch 20 or 22 in every run and first falls below 0.001 at epochs 23 to 27, when the learning rate has decayed to under 9 percent of its start. In 4 of 6 runs the selected epoch is the last one, so validation was still falling when the schedule ended.

What it changes in earlier decisions
- D23 to D28 said the released code reaches the paper's error size only with the shuffle. That holds at 10 epochs, which is what the paper and the README state. It does not hold in general: 30 epochs without the shuffle reach it too. The failure of the README command is one of speed, not of ability.
- The statement "the paper's models were trained on an unseeded random split" loses one of its three supports (D28). Two explanations of the released weights now stand side by side: the first commit's unseeded shuffle at 10 epochs, or the README split with more epochs than the 10 the paper and README state. A8 declares what could separate them (own-train export and weight drift of the 30-epoch checkpoints). Neither can be confirmed from the release.
- The finding that survives unchanged: the published command at the published 10 epochs does not produce the published numbers or the released checkpoints.

For the CEO's question
- There are now two settings at 35 bars in which both arms are fitted to the paper's error size. Shuffled split, 10 epochs, three test sets: -53.9, -44.0 and +55.9 percent. README split, 30 epochs, one test set: +41.4, -4.0 and -10.2 percent. Neither is determined by the A6 rule. The answer to the question is unchanged, and it no longer rests on a split the paper may not have used.

Decision
- SPEC A8 written at 12:05 before any follow-on run: the 30-epoch extension at 70 and 140 bars (the A4 condition, judged met with these scores in view), a wrong-text check and an own-train export on the 30-epoch checkpoints, and the weight-drift check on final checkpoints. Wave 11 submitted at 12:06 (jobs 2218913 to 2218938 without 2218935, U148 to U172).
- The report and the pitch are revised now, because their localization section said the code learns only with the shuffle. They are finalized when the 70 and 140 bar runs are in.
- The verifier gets one follow-up for the own-split exports, the 35-bar 30-epoch runs and the wave 11 evaluations, and a second short one for the 70 and 140 bar runs.

Uncertainty
- Three seeds, one test set. Validation was still falling at epoch 30 in most runs, so the two arms may not have finished fitting. The z values treat each fitted model as fixed.
- The 30-epoch row is a labeled extension. The primary rows stay the 10-epoch rows.

## D30 (2026-11-24 12:30) Checks on the 35-bar 30-epoch checkpoints: they fit their training data, they do not depend on the announcement, and the released weights sit with the shuffled runs

Evidence: the twelve evaluations and the CPU job declared in SPEC A8 (jobs 2218925 to 2218938 without 2218935). Tables in `RUN_LEDGER.md`, "Wave 11 evaluations". Not yet independently verified.

Own-train export (A8 addition 11). Ratio of the model's mean squared error to the repeat-last-bar forecast's

| arm | seed | train, 30 epochs | test, 30 epochs | train, 10 epochs |
|---|---|---|---|---|
| full | 0 | 3.18 | 2.92 | 36.0 |
| full | 1 | 2.94 | 2.47 | 43.7 |
| full | 2 | 2.71 | 2.17 | 41.5 |
| text removed | 0 | 2.20 | 2.07 | 24.0 |
| text removed | 1 | 2.51 | 2.57 | 39.1 |
| text removed | 2 | 1.78 | 2.41 | 36.1 |

- Reading by the rule fixed in A8: every 30-epoch run is below 5 on train. "The README command does not fit its own training data" holds for 10 epochs only. The released checkpoint's train ratio (1.33) no longer rules out a longer run of the README command as its origin.
- What remains: at 30 epochs the README models are still 1.3 to 2.4 times the released model's ratio on the same training examples, and the full arm is no better on train than on test.

Wrong-text check (A8 addition 10), 30-epoch full checkpoints on the README test split
- Change in MSE with another example's text: +1.9, +1.1, +3.5 percent across types and -0.9, -1.0, -1.6 percent within the type, seeds 0, 1, 2. Paired z by date between -0.45 and +0.86.
- Reading by A8: the fitted model does not depend on which announcement it reads. In seed 0, where the text-removed model is 41 percent ahead, the wrong text moves the full model's error by under 2 percent. This repeats, on the README split and at 30 epochs, what D24 and D26 found for the shuffled models.

Weight drift of final checkpoints (A4 addition 3), GPT-2 blocks against the public weights, root mean square, 35 bars
- Released 2.25e-4. Shuffled 10-epoch full 3.41e-4, 2.35e-4, 2.47e-4 and text removed 3.18e-4 to 3.38e-4. README 10 epochs 3.82e-4 to 4.63e-4. README 30 epochs 3.99e-4 to 4.80e-4, each farther than its 10-epoch run.
- Read as A8 said it would be: the statistic does not favor a longer README run as the origin of the released weights, and does not exclude one. It places the released weights with the shuffled runs. The two shuffled full runs nearest to the released value (seeds 1 and 2) are also the two whose test error is level with the released checkpoint on the same examples (+6.8 and -4.2 percent, `pair_table.py`), while every 30-epoch README full run is 45 to 96 percent above it.

Where the localization stands
- Findings: the published recipe (README command, 10 epochs) produces neither the published numbers nor the released checkpoints. The same code reaches the paper's error size with the shuffle in 10 epochs, and without it in 30 epochs at 35 bars.
- Two candidates for what the authors ran. A: an unseeded random split at 10 epochs, as in the first commit. B: the README split with more epochs than stated, or another change that speeds up the fit.
- The evidence leans to A: the code history, the weight drift, the error level of the released checkpoint, and the fact that a deterministic evaluation on the README test split does not return Table 2 to its printed digits in either listing order. It is a hypothesis. No record says what was run.
- For the CEO's question the choice does not matter. The text gives no determined gain under either.

Decision
- Tables extended on `repro/camef`: `own_split_table.py` and `perm_table.py` cover the 30-epoch names, `perm_table.py` prints z by date beside z by example, and `pair_table.py` prints the released checkpoint against the retrained full arm.
- `research_lead_report.md` and `project_pitch.md` are re-rendered now as interim versions with the restated localization. The 70 and 140 bar 30-epoch runs are still training (due about 23:00).
- The verifier gets its follow-up now: own-split exports (D28), the 35-bar 30-epoch runs (D29) and these evaluations.

## D31 (2026-11-24 12:40) Follow-up verification: CONFIRMED WITH NOTES. Every number holds. Six statements of D28 to D30 are narrowed

Evidence: `reports\verification_followup.md` (same independent verifier, Opus at high effort, its own code in `reports\verifier_work_2\fu.py`). The lead read the checklist part in full.

What the verifier confirms
- 1264 compared numbers, no mismatch. All 42 new exports recompute to float noise.
- The six 30-epoch runs at 35 bars: identical examples and targets across arms and with the released checkpoint, export equal to the training log at the selected epoch in all six, launch lines as named (30 epochs, no shuffle, stage-1 MOMENT, the code commits of the 10-epoch runs), epochs 1 to 10 exactly equal to the 10-epoch runs.
- The own-split exports hold the right ids, scalers and checkpoints. The A7 and A8 rules, applied independently, give the readings F1 to F3 and F8.
- The wrong-text exports are clean, and the reading "no change beyond two standard errors" follows.
- `SPEC.md` was last modified 68 seconds before the first wave 11 job started, so A8 preceded every run it declares. The verifier finds the lead's judgment that the A4 condition was met sound and its disclosure adequate, while noting that it was made with test scores in view.

Notes adopted. Each corrects a statement of the lead
1. "The evidence leans to candidate A" (D30) is overstated. Of its four grounds, the code history is real support and the weight drift weak support. The released checkpoint's error level does not discriminate, because candidate B allows any training length and 4 of 6 runs were still improving at epoch 30. The deterministic-evaluation inference does not discriminate either (note 2). Corrected statement: candidate A has the most direct support, since it is the default of the first commit. Candidate B is not excluded. The weight drift leans weakly toward A. Nothing else separates them.
2. The inference that a deterministic evaluation on the README test split should return Table 2 to its printed digits (claim F7) is withdrawn. The release holds fewer events than the paper's Table 1 for five of six types, so no evaluation on the release could return those digits under either candidate.
3. The weight-drift reading is narrowed. The released GPT-2 blocks are closer to the public weights than all 18 retrained checkpoints. Only two shuffled full runs are near them (2.35e-4 and 2.47e-4). The other four shuffled runs (3.18e-4 to 3.41e-4) are nearer to the README runs. The 30-epoch runs lie 2.2 to 7.3 percent beyond their 10-epoch runs. One scalar of one module, and it does not constrain a run with another learning rate or schedule.
4. "As bad on train as on test" holds on the ratio of means only. At 10 epochs the median per-example ratio is 35 to 60 on train and 49 to 127 on test (D28). At 30 epochs the median on test is 1.16 to 2.04 times the median on train (D30 said the full arm is no better on train than on test). The readings by the pre-declared thresholds, which use the ratio of means, are unchanged.
5. "A failure of speed, not of ability" (D29) is shown at 35 bars only and carries that scope until the 70 and 140 bar runs are in.
6. That the two shuffled full runs nearest in weight drift are also level with the released checkpoint in test error (D30) is a coincidence over three runs, on test sets the released checkpoint may partly have been trained on. It carries no weight and is dropped as an argument.

Further points taken into the report
- The calibration reading of D28 follows by the A7 rule in all six rows, three of them with exactly 2 of 3 seeds.
- The README-order training path is unstable well into the run: the full arm of seed 1 rises from 0.0040 at epoch 13 to 0.030 at epoch 15 before it falls again.
- In seeds 1 and 2 of the 30-epoch pair the full arm has the lower mean while losing on most examples, so its lead comes from a minority of examples.

Decision
- `research_lead_report.md` and `project_pitch.md` are corrected and re-rendered now. The localization reads: the published recipe is incomplete, two candidates remain, the first commit's unseeded shuffle has the most direct support, and the other is not excluded.
- Nothing in the answer to the CEO's question changes. The verifier confirms that in both fitted settings at 35 bars the A6 reading is "not determined".
- Still open: the twelve 30-epoch runs at 70 and 140 bars, their wrong-text check, and a second short follow-up.

## D32 (2026-11-24 22:58) Run for 30 epochs, the README command fits at 70 and 140 bars too. No determined gain from the text at either horizon. The paper's 70-bar gap does not appear. At 140 bars the full model is ahead in all three seeds, short of the rule

Evidence: the twelve runs declared in SPEC A8, addition 9 (jobs 2218913 to 2218924, all COMPLETED 0:0, 120.24 GPU-hours) and the twelve wrong-text evaluations of addition 10 (jobs 2237610 to 2237631, all COMPLETED 0:0, 1.66 GPU-hours). README protocol with 30 epochs instead of 10, both arms, seeds 0, 1, 2. Tables in `RUN_LEDGER.md`, "Wave 11 training" and "Wave 12". Not yet independently verified.

| horizon | seed | full, 30 epochs | text removed, 30 epochs | full against text removed | paired z by date | examples where full is better | text removed over full | selected epoch full / removed | released against full | released against text removed |
|---|---|---|---|---|---|---|---|---|---|---|
| 70 | 0 | 0.00091741 | 0.00068415 | +34.1% | +5.30 | 28.5% | 0.75 | 30 / 30 | -31.0% (z -3.43) | -7.5% (z -0.87) |
| 70 | 1 | 0.00078196 | 0.00118234 | -33.9% | -3.26 | 53.4% | 1.51 | 30 / 30 | -19.1% (z -2.20) | -46.5% (z -3.80) |
| 70 | 2 | 0.00097782 | 0.00080633 | +21.3% | +2.19 | 37.0% | 0.82 | 25 / 30 | -35.3% (z -3.74) | -21.5% (z -1.92) |
| 70 | mean | 0.00089240 | 0.00089094 | +0.2% | | | | | | |
| 140 | 0 | 0.00130126 | 0.00131187 | -0.8% | -0.12 | 50.2% | 1.01 | 30 / 30 | -33.3% (z -4.35) | -33.8% (z -3.82) |
| 140 | 1 | 0.00125481 | 0.00128718 | -2.5% | -0.60 | 42.0% | 1.03 | 30 / 30 | -30.8% (z -3.29) | -32.6% (z -3.97) |
| 140 | 2 | 0.00112643 | 0.00127783 | -11.8% | -2.10 | 53.4% | 1.13 | 30 / 30 | -23.0% (z -2.65) | -32.1% (z -2.71) |
| 140 | mean | 0.00122750 | 0.00129229 | -5.0% | | | | | | |

Same 305 README test examples in every row of a horizon. Repeat-last-bar 0.00035484 (70 bars) and 0.00059425 (140 bars), released checkpoint 0.00063260 and 0.00086787. Paper, full / text removed: 0.00064780 / 0.00340 at 70 bars (text removed 5.25 times the full model) and 0.0010756 / 0.00120 at 140 bars (1.12 times).

The readings fixed in A8 before the runs
- Fitted or not: every run is below 5 times repeat-last-bar (1.93 to 3.33 times at 70 bars, 1.90 to 2.21 times at 140 bars). Both arms count as fitted at both horizons.
- Direction at 70 bars: not determined by three seeds. The text-removed model is ahead in seeds 0 and 2 (z +5.30 and +2.19), the full model in seed 1 (z -3.26). The means of the two arms differ by 0.2 percent.
- Direction at 140 bars: not determined by three seeds. The full model is ahead in all three seeds, by 0.8, 2.5 and 11.8 percent. The rule asks for z beyond 2 in at least two seeds and finds it in one (-2.10). Seeds 0 and 1 are within 0.6 standard errors.
- The 70-bar gap: present in 0 of 3 seeds. Text removed over full is 0.75, 1.51 and 0.82, against 5.25 in the paper.
- Wrong text: in none of the six models does either permutation move the error by more than two standard errors (-1.74 to +1.87 percent, paired z by date between -0.81 and +0.58).

What it shows
- Error size. With 30 epochs the README command fits at all three horizons. At 140 bars both retrained cells land near the paper's: the full arm at 1.05 to 1.21 times the paper's full cell, the text-removed arm at 1.06 to 1.09 times the paper's text-removed cell. At 70 bars the full arm is at 1.21 to 1.51 times the paper's full cell.
- The paper's 70-bar text-removed cell (0.00340) is produced by no fitted run in either setting. Our text-removed model reaches 0.00068 to 0.00118 here and 0.00057 to 0.00086 under the shuffle, a fifth to a third of the paper's value. In the logs a text-removed README run passes 0.0034 on its way down at epochs 16 to 19 of 30 (seed 0: 0.0043 at epoch 16 and 0.0023 at 17. Seed 1: 0.0045 at 16 and 0.0028 at 17. Seed 2: 0.0038 at 18 and 0.0024 at 19). An ablation arm stopped before it had fitted would show such a value. That is an observation about our runs, not an explanation of the paper: nothing records how the paper's ablation was trained.
- 140 bars is the one horizon and setting where the sign matches the paper in all three seeds, and seed 2 matches the paper's 10.4 percent in size. Two things keep it from being support for the announcement text. By the rule fixed in advance it is not determined. And the wrong-text check shows the lead is not a matter of content: in seed 2 the full model's error moves by -0.9 and +1.0 percent when every example reads another announcement, so with the wrong text it is still 11 to 13 percent ahead.
- Under the shuffled split the 140-bar sign followed the seed (-19.3, -4.6, +24.4 percent), so the two fitted settings do not agree on a 140-bar effect.
- The released checkpoint is below both retrained arms in all 12 comparisons, by 19 to 35 percent against the full arm and by 7.5 to 46.5 percent against the text-removed arm. As at 35 bars, its margin does not depend on whether the retrained model reads the text.
- Trajectory. Epochs 1 to 10 reproduce the 10-epoch runs to the last printed digit in all twelve runs. In 11 of 12 the selected epoch is the last one, so validation was still falling when the schedule ended. Over epochs 26 to 30 the test MSE of one run spans up to 30 percent.

What it changes in earlier decisions
- D31, note 5: "a failure of speed, not of ability" is now shown at all three horizons.
- The two candidates of D29 for what the authors ran are not separated by these runs. Both the shuffle at 10 epochs and the README split at 30 epochs produce 140-bar errors of the paper's size in some seeds.
- Count over the fitted settings: 18 pairs (two settings, three horizons, three seeds). The full model has the lower error in 10 of them and the text-removed model in 8. By the A6 rule no cell reads "agrees with the paper's direction", five read "not determined" and one (shuffled, 70 bars) reads "contradicts" on upstream's aggregate.
- Wrong text is a null in 36 of 36 evaluations on fitted retrained models (18 shuffled, 18 at 30 epochs).

For the CEO's question
- Unchanged at 35 bars, the horizon the question names: no determined gain from the text in either fitted setting.
- At 70 bars the paper's largest claim (81 percent) fails in every seed of both settings.
- At 140 bars a small lead of the full model in all three seeds of one setting, short of the rule, absent under the other setting, and not dependent on which announcement is read. If it is real it comes from having the text path in training, not from the information in the announcement. Three seeds cannot settle that.

Decision
- No seed is added (A6 and A8). A seed study at 140 bars would be a new experiment with its own declared reading, and it would not change the advice on the announcement text, since the wrong-text check already answers that. It goes to the CEO as an option, not into this campaign.
- The report and the pitch are completed with these rows. The verifier gets the second short follow-up (brief `prompts\verifier_brief_2_followup2.md`, numbers `reports\lead_numbers_followup2.md`).

Uncertainty
- Three seeds, one test set per horizon. Validation was still falling at epoch 30 in 11 of 12 runs. The z values treat each fitted model as fixed.
- The 30-epoch rows are a labeled extension. The primary rows stay the 10-epoch rows.
- The wrong-text jobs were queued behind their training jobs before training ended. Each scored the final checkpoint (equal checkpoint sha256, start 6 to 32 seconds after the training log's END line).

## D33 (2026-11-24 23:11) Second follow-up verification: CONFIRMED WITH NOTES. Every number holds. Five statements of D32 and of the report about the last runs are corrected. Campaign closed

Evidence: `reports\verification_followup2.md` (same independent verifier, Opus at high effort, its own code in `reports\verifier_work_2\fu2.py`). The lead read the checklist part in full.

What the verifier confirms
- 836 compared numbers, no mismatch. All 24 new exports recompute to float noise.
- The twelve 30-epoch runs at 70 and 140 bars: launch lines as named (30 epochs, no shuffle, stage-1 MOMENT, code commits of the 35-bar extension), identical examples and targets with the released checkpoints' exports, export equal to the training log at the selected epoch with difference 0 in all twelve, epochs 1 to 10 exactly equal to the 10-epoch runs.
- The A8 readings, applied independently: both arms fitted at both horizons, direction "not determined" at both, the 70-bar gap present in 0 of 3 seeds. Claims G1 to G8 hold.
- The wrong-text exports are clean, and the null holds in 36 of 36 evaluations on fitted retrained models (largest absolute z 1.83).
- Each wrong-text job scored the final checkpoint of its training run. The records are consistent with the lead reading no validation or test value before the last training run had ended.
- The summary statements over all three horizons hold: five cells "not determined" and one "contradicts", full lower in 10 of 18 pairs, no model beating repeat-last-bar, "incremental information from event text: not supported".

Notes adopted. Each corrects a statement of the lead
1. "Absent under the shuffled split" (report) and "the two fitted settings do not agree on a 140-bar effect" (D32) are wrong and overstated. Under the shuffled split the full model is ahead at 140 bars in seeds 0 and 1 (19.3 and 4.6 percent) and behind in seed 2 (24.4 percent, 4 standard errors). Corrected statement: over both fitted settings the full model is ahead in 5 of 6 runs at 140 bars. With no true difference that happens about 11 percent of the time (7 in 64, taking the runs as independent). Beyond two standard errors one run is ahead (z -2.10, barely) and one is behind (z +4.04). Neither setting meets the A6 rule.
2. The released 140-bar checkpoint's rise under the wrong text (+4.7 to +8.4 percent in all six permutations, z by date 1.06 to 2.95) was listed as a sign in the paper's direction without the caveat of D19. Under candidate A that checkpoint was trained on about 60 percent of these examples with their own texts, so the rise may be recall of trained window and text pairs and not use of content. The six permutations reshuffle one checkpoint on the same 305 examples and are not six independent tests. Our own 30-epoch 140-bar models, for which these examples are held out, show no rise. The report now says so wherever the rise is mentioned.
3. "Cells of the paper matched in size, all under the 30-epoch extension" was too narrow. The shuffled split at 10 epochs also lands on the 35-bar full cell (0.93 and 1.02 times in seeds 1 and 2) and on both 140-bar cells (0.94 to 1.14 times in seeds 0 and 1). The report replaces the list by a table of our error over the paper's value for each cell under both settings.
4. "The nearest this study comes to the paper's pair" for the 30-epoch 140-bar row holds only in the sense that all three seeds have the paper's sign on one test set. In level two shuffled 140-bar seeds are as near. Reworded.
5. The observation that a text-removed run at 70 bars passes 0.0034 between epochs 16 and 19 is withdrawn, in D32 and in the report. Every one of the 18 runs passes that value on its way down. At those epochs the full run of the same seed stands at 0.0022 to 0.018 and no 70-bar full run ever reaches the paper's 0.00065. The largest text removed over full ratio at any epoch of any 70-bar seed is 2.9, against 5.25 in the paper. No epoch of these runs looks like the paper's pair, so the observation says nothing about the paper.

Smaller points taken into the report
- "Validation was still falling when the schedule ended" is replaced by what the logs show: the lowest validation error came at the last epoch (15 of 18 runs).
- One shuffled model called fitted is just inside the threshold of 5 (70 bars, seed 0, 4.97 times repeat-last-bar).
- In the 30-epoch models the text moves the forecast little (squared shift 2 to 14 percent of the squared error), so part of the wrong-text null is a text path that does little.
- "Three seeds agree in sign one time in four" was right for either direction. For the paper's direction it is one time in eight. The report now gives the count over six runs and the one-in-eight figure.

For the CEO's question
- Unchanged at 35 bars, the horizon the question names, and at 70 bars: no determined gain, and the paper's largest gap appears in no seed.
- At 140 bars the wording moves from "one setting, absent in the other" to "5 of 6 runs lean the paper's way, short of the rule in both settings, not dependent on which announcement is read". This is the lead's weakest "no": a small architecture effect at 140 bars is neither shown nor excluded.

Decision
- `research_lead_report.md` and `project_pitch.md` are corrected and rendered as final (2026-11-24 23:11). The codebase is at `ad2469d` on `repro/camef` (the cluster submission wrappers were added to it today, no change to any script that produced a number).
- No further run. No seed is added. The seed study stays an option for the CEO (report section 15).
- The campaign is closed: every job has ended (182 Slurm jobs, 376.41 GPU-hours on GTX 1080 Ti), every record is current, and the Unity workspace is left for the orchestrator.

Uncertainty that remains
- Three seeds per pair and one test set per horizon in the 30-epoch setting.
- What the authors ran for the tables is not known.
- The verifier could not check the Slurm submission times, the paper itself, or the checkpoints beyond their recorded hashes.
