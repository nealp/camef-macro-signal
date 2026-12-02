# CAMEF reproduction: jobs

The central job record for lead 2. One row per job, added at submission. Backend is `local` (laptop), `unity` (Slurm job id) or `colab` (session name). Details and commands are in `RUN_LEDGER.md`.

| id | backend | job id or session | purpose | submitted (local) | state | outputs |
|---|---|---|---|---|---|---|
| L001 | local, Git Bash background | task bl9gd2tq0 | download `dataset.zip` and the three SP500 checkpoints from the public Drive links with rclone | 2026-11-23 19:43 | done 20:10, all hashes verified | `reproduce_camef\_local\assets\`, log `_local\logs\download_assets.log` |
| L002 | local, WSL background | task bircmxb4b | build the pinned Python 3.11.9 environment with uv | 2026-11-23 19:46 | failed 20:09 on a uv cache rename (Windows mount), rerun finished 20:23, exit 0, freeze sha256 f6a292d5... | `reproduce_camef\_local\venv\`, log `_local\logs\make_env_wsl.log` |
| L003 | local, Git Bash | foreground | extract series and processed events from `dataset.zip`, write `manifest.sha256` and `zip_order.json` | 2026-11-23 19:56 | done 19:56:48, 27,982 files | `reproduce_camef\_local\data\` |
| L004 | local, Git Bash background | shell job | fetch the three pinned backbones from Hugging Face by revision | 2026-11-23 20:01 | done 20:12, sha256 verified | `reproduce_camef\_local\hf_pinned\`, log `_local\logs\fetch_backbones.log` |
| U001 | unity login node (no Slurm) | process on login6, `nohup setsid bash stage/eventtslm_repro/unity_stage.sh` | stage backbones to `shared/hf_pinned`, dataset and SP500 checkpoints to `camef/assets`, extract to `camef/data`, build `camef/venv` | 2026-11-23 20:03 | first two starts aborted (quoting error, then stopped by the lead by mistake), third start 20:07, done 20:35:48 with STAGED and exit 0, same freeze sha256 as the laptop | workspace `camef/`, log `camef/logs/stage.log` |
| L005 | local, WSL | foreground and background | score-free checks: split against upstream `event_set` (ran on the Unity login node, 6 cases, about 37 s each), checkpoint tensors against pinned backbones, checkpoint pairs | 2026-11-23 20:50 | done 20:57, all pass | `reproduce_camef\_local\checks\` |
| U002 | unity login node (no Slurm) | foreground ssh | deploy code trees `code/full` (49d1f55) and `code/notext` (2367fe9), extract `assets/derived/moment_stage1.pt` | 2026-11-23 21:00 | done 21:00 | workspace `camef/code`, `camef/assets/derived` |
| U003 | unity Slurm, partition `gpu`, 1080 Ti | 2190581 | smoke: export hook against upstream's loop on the first 20 train examples of the released 35-bar checkpoint (labeled smoke, not a result) | 2026-11-23 21:01 | COMPLETED, exit 0:0, queue wait 5 s, elapsed 1 min 33 s. Hook and upstream scalar agree to 1e-19 | `camef/runs/smoke35/`, log `camef/logs/slurm-camef-smoke35-2190581.out` |

Wave 1, submitted 2026-11-23 21:03:46 local with `sbatch -p gpu --constraint=1080ti --cpus-per-task=6 --mem=32G --gpus=1`. Run folder is `camef/runs/<name>/`, log is `camef/logs/slurm-<name>-<jobid>.out`.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U004 | unity Slurm `gpu`, 1080 Ti | 2190644 | `e35_full_zip` | released 35-bar checkpoint, README command plus per-example export, zip order (primary) | 2026-11-23 21:03 | COMPLETED 0:0, 10 min 38 s |
| U005 | unity Slurm `gpu`, 1080 Ti | 2190645 | `e35_full_sorted` | same, sorted order (declared sensitivity) | 2026-11-23 21:03 | COMPLETED 0:0, 9 min 5 s |
| U006 | unity Slurm `gpu`, 1080 Ti | 2190646 | `t35_notext_zip_s0_stage1` | retrain text removed, 35 bars, seed 0, stage-1 MOMENT (primary) | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 4 s, elapsed 3 h 45 min, node gypsum-gpu121 |
| U007 | unity Slurm `gpu`, 1080 Ti | 2190647 | `t35_full_zip_s0_stage1` | retrain full, 35 bars, seed 0, stage-1 MOMENT (primary) | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 4 s, elapsed 3 h 40 min, node gypsum-gpu121 |
| U008 | unity Slurm `gpu`, 1080 Ti | 2190648 | `t35_notext_zip_s1_stage1` | retrain text removed, 35 bars, seed 1, stage-1 MOMENT | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 4 s, elapsed 3 h 43 min, node gypsum-gpu121 |
| U009 | unity Slurm `gpu`, 1080 Ti | 2190649 | `t35_full_zip_s1_stage1` | retrain full, 35 bars, seed 1, stage-1 MOMENT | 2026-11-23 21:03 | CANCELLED by the lead at 21:33 after 29 min 57 s: its GPU on gypsum-gpu124 ran at a 139 MHz clock (others about 1800 MHz), 44 s per step. Replaced by 2191755. Log and partial run folder kept |
| U010 | unity Slurm `gpu`, 1080 Ti | 2190650 | `t35_notext_zip_s2_stage1` | retrain text removed, 35 bars, seed 2, stage-1 MOMENT | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 3 s, elapsed 3 h 35 min, node gypsum-gpu126 |
| U011 | unity Slurm `gpu`, 1080 Ti | 2190651 | `t35_full_zip_s2_stage1` | retrain full, 35 bars, seed 2, stage-1 MOMENT | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 3 s, elapsed 3 h 10 min, node gypsum-gpu132 |
| U012 | unity Slurm `gpu`, 1080 Ti | 2190652 | `t35_notext_zip_s0_hf` | retrain text removed, 35 bars, seed 0, public MOMENT (variant: release as is) | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 3 s, elapsed 3 h 51 min, node gypsum-gpu126 |
| U013 | unity Slurm `gpu`, 1080 Ti | 2190653 | `t35_full_zip_s0_hf` | retrain full, 35 bars, seed 0, public MOMENT (variant: release as is) | 2026-11-23 21:03 | COMPLETED 0:0, queue wait 0 min 3 s, elapsed 3 h 27 min, node gypsum-gpu111 |
| U014 | unity Slurm `gpu`, 1080 Ti | 2190654 | `e70_full_zip` | released 70-bar checkpoint, zip order (primary) | 2026-11-23 21:03 | COMPLETED 0:0, 10 min 56 s |
| U015 | unity Slurm `gpu`, 1080 Ti | 2190655 | `e70_full_sorted` | released 70-bar checkpoint, sorted order (sensitivity) | 2026-11-23 21:03 | COMPLETED 0:0, 9 min 6 s |
| U016 | unity Slurm `gpu`, 1080 Ti | 2190656 | `e140_full_zip` | released 140-bar checkpoint, zip order (primary) | 2026-11-23 21:03 | COMPLETED 0:0, 9 min 14 s |
| U017 | unity Slurm `gpu`, 1080 Ti | 2190657 | `e140_full_sorted` | released 140-bar checkpoint, sorted order (sensitivity) | 2026-11-23 21:03 | COMPLETED 0:0, 9 min 51 s |

Wave 2, submitted 2026-11-23 21:06:14 local with `sbatch -p gpu --constraint=1080ti --cpus-per-task=2 --mem=16G --gpus=1` (measured use in wave 1 was about one core and 3 to 8 GB, and the 1080 Ti nodes have 3 cores per GPU).

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U018 | unity Slurm `gpu`, 1080 Ti | 2190739 | `t70_notext_zip_s0_stage1` | retrain text removed, 70 bars, seed 0, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 19 s, elapsed 3 h 47 min, node gypsum-gpu154 |
| U019 | unity Slurm `gpu`, 1080 Ti | 2190740 | `t70_full_zip_s0_stage1` | retrain full, 70 bars, seed 0, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 19 s, elapsed 3 h 26 min, node gypsum-gpu130 |
| U020 | unity Slurm `gpu`, 1080 Ti | 2190741 | `t140_notext_zip_s0_stage1` | retrain text removed, 140 bars, seed 0, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 19 s, elapsed 3 h 42 min, node gypsum-gpu130 |
| U021 | unity Slurm `gpu`, 1080 Ti | 2190742 | `t140_full_zip_s0_stage1` | retrain full, 140 bars, seed 0, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 18 s, elapsed 3 h 33 min, node gypsum-gpu111 |
| U022 | unity Slurm `gpu`, 1080 Ti | 2190743 | `t70_notext_zip_s1_stage1` | retrain text removed, 70 bars, seed 1, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 18 s, elapsed 3 h 39 min, node gypsum-gpu121 |
| U023 | unity Slurm `gpu`, 1080 Ti | 2190744 | `t70_full_zip_s1_stage1` | retrain full, 70 bars, seed 1, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 18 s, elapsed 3 h 15 min, node gypsum-gpu124 |
| U024 | unity Slurm `gpu`, 1080 Ti | 2190745 | `t70_notext_zip_s2_stage1` | retrain text removed, 70 bars, seed 2, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 18 s, elapsed 3 h 28 min, node gypsum-gpu126 |
| U025 | unity Slurm `gpu`, 1080 Ti | 2190746 | `t70_full_zip_s2_stage1` | retrain full, 70 bars, seed 2, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 18 s, elapsed 3 h 13 min, node gypsum-gpu127 |
| U026 | unity Slurm `gpu`, 1080 Ti | 2190747 | `t140_notext_zip_s1_stage1` | retrain text removed, 140 bars, seed 1, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 18 s, elapsed 3 h 23 min, node gypsum-gpu127 |
| U027 | unity Slurm `gpu`, 1080 Ti | 2190748 | `t140_full_zip_s1_stage1` | retrain full, 140 bars, seed 1, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 4 h 21 min, node gypsum-gpu153 |
| U028 | unity Slurm `gpu`, 1080 Ti | 2190749 | `t140_notext_zip_s2_stage1` | retrain text removed, 140 bars, seed 2, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 3 h 32 min, node gypsum-gpu144 |
| U029 | unity Slurm `gpu`, 1080 Ti | 2190750 | `t140_full_zip_s2_stage1` | retrain full, 140 bars, seed 2, stage-1 MOMENT | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 3 h 19 min, node gypsum-gpu144 |
| U030 | unity Slurm `gpu`, 1080 Ti | 2190751 | `t70_notext_zip_s0_hf` | retrain text removed, 70 bars, seed 0, public MOMENT (variant: release as is) | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 3 h 23 min, node gypsum-gpu149 |
| U031 | unity Slurm `gpu`, 1080 Ti | 2190752 | `t70_full_zip_s0_hf` | retrain full, 70 bars, seed 0, public MOMENT (variant: release as is) | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 3 h 18 min, node gypsum-gpu149 |
| U032 | unity Slurm `gpu`, 1080 Ti | 2190753 | `t140_notext_zip_s0_hf` | retrain text removed, 140 bars, seed 0, public MOMENT (variant: release as is) | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 3 h 53 min, node gypsum-gpu104 |
| U033 | unity Slurm `gpu`, 1080 Ti | 2190754 | `t140_full_zip_s0_hf` | retrain full, 140 bars, seed 0, public MOMENT (variant: release as is) | 2026-11-23 21:06 | COMPLETED 0:0, queue wait 0 min 50 s, elapsed 3 h 35 min, node gypsum-gpu104 |

Wave 3, submitted 2026-11-23 21:27:21 local with `sbatch -p gpu --constraint=1080ti --cpus-per-task=2 --mem=16G --gpus=1`. Code trees: `code/full2` (commit 9789b38, wrappers only differ from `code/full` in `run_arm.sh` accepting `VENV`, plus files the jobs do not run), `code/notextcl` (commit ffca271, the table-flag patch 08b0dda on the deployed wrappers).

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U034 | unity Slurm `gpu`, 1080 Ti | 2191497 | `e35_full_zip_tf433` | released 35-bar checkpoint, zip order, transformers 4.33.3 environment (declared variant A1) | 2026-11-23 21:27 | COMPLETED 0:0, 14 min 6 s. Same MSE and MAE as the primary environment to the last digit |
| U035 | unity Slurm `gpu`, 1080 Ti | 2191498 | `e70_full_zip_tf433` | released 70-bar checkpoint, zip order, transformers 4.33.3 environment | 2026-11-23 21:27 | COMPLETED 0:0, 15 min 52 s. Same MSE and MAE as the primary environment to the last digit |
| U036 | unity Slurm `gpu`, 1080 Ti | 2191499 | `e140_full_zip_tf433` | released 140-bar checkpoint, zip order, transformers 4.33.3 environment | 2026-11-23 21:27 | COMPLETED 0:0, 16 min 41 s. Same MSE and MAE as the primary environment to the last digit |
| U037 | unity Slurm `gpu`, 1080 Ti | 2191500 | `t35_notext_sorted_s0_stage1` | retrain text removed, 35 bars, sorted order (sensitivity), seed 0, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 0 min 20 s, elapsed 3 h 10 min, node gypsum-gpu113 |
| U038 | unity Slurm `gpu`, 1080 Ti | 2191501 | `t35_full_sorted_s0_stage1` | retrain full, 35 bars, sorted order, seed 0, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 0 min 20 s, elapsed 3 h 16 min, node gypsum-gpu152 |
| U039 | unity Slurm `gpu`, 1080 Ti | 2191502 | `t35_notext_sorted_s1_stage1` | retrain text removed, 35 bars, sorted order, seed 1, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 0 min 20 s, elapsed 3 h 17 min, node gypsum-gpu152 |
| U040 | unity Slurm `gpu`, 1080 Ti | 2191504 | `t35_full_sorted_s1_stage1` | retrain full, 35 bars, sorted order, seed 1, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 0 min 20 s, elapsed 3 h 18 min, node gypsum-gpu140 |
| U041 | unity Slurm `gpu`, 1080 Ti | 2191505 | `t35_notext_sorted_s2_stage1` | retrain text removed, 35 bars, sorted order, seed 2, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 0 min 20 s, elapsed 3 h 19 min, node gypsum-gpu140 |
| U042 | unity Slurm `gpu`, 1080 Ti | 2191506 | `t35_full_sorted_s2_stage1` | retrain full, 35 bars, sorted order, seed 2, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 0 min 20 s, elapsed 3 h 16 min, node gypsum-gpu140 |
| U043 | unity Slurm `gpu`, 1080 Ti | 2191507 | `t35_notextcl_zip_s0_stage1` | retrain text removed with the contrastive term kept (table-flag variant), 35 bars, zip order, seed 0, stage-1 MOMENT | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 14 min 58 s, elapsed 3 h 25 min, node gypsum-gpu132 |
| U044 | unity Slurm `gpu`, 1080 Ti | 2191508 | `t35_notextcl_zip_s1_stage1` | same variant, seed 1 | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 16 min 3 s, elapsed 4 h 22 min, node gypsum-gpu154 |
| U045 | unity Slurm `gpu`, 1080 Ti | 2191509 | `t35_notextcl_zip_s2_stage1` | same variant, seed 2 | 2026-11-23 21:27 | COMPLETED 0:0, queue wait 16 min 2 s, elapsed 4 h 20 min, node gypsum-gpu154 |

Replacement, submitted 2026-11-23 21:33:47 local with the wave 2 command plus `--exclude=gypsum-gpu124`.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U046 | unity Slurm `gpu`, 1080 Ti | 2191755 | `t35_full_zip_s1_stage1_r2` | retrain full, 35 bars, seed 1, stage-1 MOMENT, zip order: same configuration as the cancelled 2190649 | 2026-11-23 21:33 | COMPLETED 0:0, queue wait 10 min 9 s, elapsed 3 h 19 min, node gypsum-gpu104 |

Wave 4a, submitted 2026-11-23 23:05:52 local with `sbatch -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --cpus-per-task=2 --mem=16G --gpus=1 --time=00:45:00`. Code tree `code/full3` (commit 4bada28, adds the text-permutation option of SPEC amendment A4 to the export and an epochs variable to the run script, no upstream file differs from `code/full`). Labeled diagnostic, released 35-bar checkpoint, zip order. The 70 and 140 bar permutation evaluations wait until wave 1 frees GPUs, since the account already has about 52 GPUs in use against a cap of 64.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U047 | unity Slurm `gpu`, 1080 Ti | 2195188 | `p35_all_zip_s0` | released full model, 35 bars, test texts permuted across all test examples, permutation seed 0 | 2026-11-23 23:05 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 27 s, node gypsum-gpu108 |
| U048 | unity Slurm `gpu`, 1080 Ti | 2195189 | `p35_all_zip_s1` | same, permutation seed 1 | 2026-11-23 23:05 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 27 s, node gypsum-gpu108 |
| U049 | unity Slurm `gpu`, 1080 Ti | 2195190 | `p35_all_zip_s2` | same, permutation seed 2 | 2026-11-23 23:05 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 41 s, node gypsum-gpu113 |
| U050 | unity Slurm `gpu`, 1080 Ti | 2195191 | `p35_type_zip_s0` | released full model, 35 bars, test texts permuted within event type, permutation seed 0 | 2026-11-23 23:05 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 6 min 11 s, node gypsum-gpu113 |
| U051 | unity Slurm `gpu`, 1080 Ti | 2195192 | `p35_type_zip_s1` | same, permutation seed 1 | 2026-11-23 23:05 | COMPLETED 0:0, queue wait 4 min 16 s, elapsed 6 min 31 s, node gypsum-gpu104 |
| U052 | unity Slurm `gpu`, 1080 Ti | 2195193 | `p35_type_zip_s2` | same, permutation seed 2 | 2026-11-23 23:05 | COMPLETED 0:0, queue wait 4 min 16 s, elapsed 4 min 53 s, node gypsum-gpu116 |

CPU job, submitted 2026-11-23 23:07:29 local with `sbatch -p cpu --cpus-per-task=2 --mem=16G --time=00:40:00`. No GPU and no forecast: `stage/drift.py` (tracked as `eventtslm_repro/drift.py`) compares GPT-2 block weights with the public weights and checks the MOMENT state (SPEC amendment A4, addition 3).

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U053 | unity Slurm `cpu` | 2195272 | `drift_mid` | weight-drift check: the three released checkpoints and three mid-run snapshots (`lastest_model.pth` of `t35_notext_zip_s0_stage1`, `t35_full_zip_s0_stage1`, `t35_full_zip_s0_hf`) | 2026-11-23 23:07 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 2 min 24 s, node gypsum-gpu088 |

Split-membership diagnostic (SPEC amendment A4, addition 4), submitted 2026-11-23 23:12:25 local with `sbatch -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --gpus=1 --cpus-per-task=2 --mem=16G --time=01:30:00 --wrap` around `export_eval.py --split <split>` from `code/full3`. Released 35-bar checkpoint, zip order, no test data. The export lands in `runs/<name>/eval_test` whatever the split, and `meta.json` records the split.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U054 | unity Slurm `gpu`, 1080 Ti | 2195468 | `m35_train_zip` | released full model, 35 bars, evaluated on the train split (916 examples) | 2026-11-23 23:12 | COMPLETED 0:0, queue wait 0 min 25 s, elapsed 12 min 50 s, node gypsum-gpu108 |
| U055 | unity Slurm `gpu`, 1080 Ti | 2195469 | `m35_vali_zip` | released full model, 35 bars, evaluated on the validation split (306 examples) | 2026-11-23 23:12 | COMPLETED 0:0, queue wait 0 min 25 s, elapsed 5 min 21 s, node gypsum-gpu108 |

Wave 4b (70 bars), submitted 2026-11-23 23:17:55 local with the wave 4a command. Released 70-bar checkpoint, zip order, same permutation design.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U056 | unity Slurm `gpu`, 1080 Ti | 2195759 | `p70_all_zip_s0` | released full model, 70 bars, test texts permuted across all test examples, permutation seed 0 | 2026-11-23 23:17 | COMPLETED 0:0, queue wait 0 min 19 s, elapsed 6 min 32 s, node gypsum-gpu104 |
| U057 | unity Slurm `gpu`, 1080 Ti | 2195760 | `p70_all_zip_s1` | same, permutation seed 1 | 2026-11-23 23:17 | COMPLETED 0:0, queue wait 0 min 51 s, elapsed 5 min 21 s, node gypsum-gpu108 |
| U058 | unity Slurm `gpu`, 1080 Ti | 2195761 | `p70_all_zip_s2` | same, permutation seed 2 | 2026-11-23 23:17 | COMPLETED 0:0, queue wait 3 min 1 s, elapsed 5 min 58 s, node gypsum-gpu129 |
| U059 | unity Slurm `gpu`, 1080 Ti | 2195762 | `p70_type_zip_s0` | released full model, 70 bars, test texts permuted within event type, permutation seed 0 | 2026-11-23 23:17 | COMPLETED 0:0, queue wait 6 min 48 s, elapsed 5 min 10 s, node gypsum-gpu108 |
| U060 | unity Slurm `gpu`, 1080 Ti | 2195763 | `p70_type_zip_s1` | same, permutation seed 1 | 2026-11-23 23:17 | COMPLETED 0:0, queue wait 7 min 20 s, elapsed 6 min 30 s, node gypsum-gpu104 |
| U061 | unity Slurm `gpu`, 1080 Ti | 2195764 | `p70_type_zip_s2` | same, permutation seed 2 | 2026-11-23 23:17 | COMPLETED 0:0, queue wait 7 min 53 s, elapsed 5 min 9 s, node gypsum-gpu108 |

Wave 4b (140 bars), submitted 2026-11-23 23:18:17 local with the wave 4a command. Released 140-bar checkpoint, zip order, same permutation design.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U062 | unity Slurm `gpu`, 1080 Ti | 2195798 | `p140_all_zip_s0` | released full model, 140 bars, test texts permuted across all test examples, permutation seed 0 | 2026-11-23 23:18 | COMPLETED 0:0, queue wait 9 min 6 s, elapsed 6 min 24 s, node gypsum-gpu129 |
| U063 | unity Slurm `gpu`, 1080 Ti | 2195799 | `p140_all_zip_s1` | released full model, 140 bars, test texts permuted across all test examples, permutation seed 1 | 2026-11-23 23:18 | COMPLETED 0:0, queue wait 11 min 47 s, elapsed 5 min 15 s, node gypsum-gpu108 |
| U064 | unity Slurm `gpu`, 1080 Ti | 2195800 | `p140_all_zip_s2` | released full model, 140 bars, test texts permuted across all test examples, permutation seed 2 | 2026-11-23 23:18 | COMPLETED 0:0, queue wait 12 min 52 s, elapsed 5 min 11 s, node gypsum-gpu108 |
| U065 | unity Slurm `gpu`, 1080 Ti | 2195801 | `p140_type_zip_s0` | released full model, 140 bars, test texts permuted within event type, permutation seed 0 | 2026-11-23 23:18 | COMPLETED 0:0, queue wait 13 min 57 s, elapsed 6 min 32 s, node gypsum-gpu104 |
| U066 | unity Slurm `gpu`, 1080 Ti | 2195802 | `p140_type_zip_s1` | released full model, 140 bars, test texts permuted within event type, permutation seed 1 | 2026-11-23 23:18 | COMPLETED 0:0, queue wait 15 min 35 s, elapsed 5 min 53 s, node gypsum-gpu129 |
| U067 | unity Slurm `gpu`, 1080 Ti | 2195803 | `p140_type_zip_s2` | released full model, 140 bars, test texts permuted within event type, permutation seed 2 | 2026-11-23 23:18 | COMPLETED 0:0, queue wait 17 min 12 s, elapsed 5 min 13 s, node gypsum-gpu108 |

Wave 6 (SPEC amendment A5), submitted 2026-11-23 23:32:17 local with `sbatch -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --cpus-per-task=2 --mem=16G --gpus=1`. Code trees `code/full4` (commit bd54bbf) and `code/notext4` (commit ceea3dc, the same wrappers on the no-text patch). Training runs use `SHUFFLE=1`, which passes upstream `--shuffle` to `train.py` and `--seed <seed> --shuffle` to the export, time limit 12:00:00. Short evaluations use `--wrap` around `export_eval.py`, time limit 01:30:00.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U068 | unity Slurm `gpu`, 1080 Ti | 2196505 | `t35_notext_zip_s0_stage1_shuf` | retrain text removed, 35 bars, shuffled split (upstream flag), seed 0, stage-1 MOMENT, 10 epochs | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 4 min 18 s, elapsed 3 h 7 min, node gypsum-gpu108 |
| U069 | unity Slurm `gpu`, 1080 Ti | 2196506 | `t35_full_zip_s0_stage1_shuf` | retrain full, 35 bars, shuffled split, seed 0, stage-1 MOMENT, 10 epochs | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 4 min 18 s, elapsed 3 h 11 min, node gypsum-gpu112 |
| U070 | unity Slurm `gpu`, 1080 Ti | 2196507 | `t35_notext_zip_s1_stage1_shuf` | retrain text removed, shuffled split, seed 1 | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 4 min 18 s, elapsed 3 h 15 min, node gypsum-gpu112 |
| U071 | unity Slurm `gpu`, 1080 Ti | 2196508 | `t35_full_zip_s1_stage1_shuf` | retrain full, shuffled split, seed 1 | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 4 min 51 s, elapsed 3 h 20 min, node gypsum-gpu152 |
| U072 | unity Slurm `gpu`, 1080 Ti | 2196509 | `t35_notext_zip_s2_stage1_shuf` | retrain text removed, shuffled split, seed 2 | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 5 min 23 s, elapsed 3 h 15 min, node gypsum-gpu113 |
| U073 | unity Slurm `gpu`, 1080 Ti | 2196510 | `t35_full_zip_s2_stage1_shuf` | retrain full, shuffled split, seed 2 | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 5 min 56 s, elapsed 3 h 27 min, node gypsum-gpu149 |
| U074 | unity Slurm `gpu`, 1080 Ti | 2196511 | `e35_full_zip_shuf_s0` | released 35-bar checkpoint on the shuffled test set of seed 0 (reference only, unknown train membership) | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 7 min 0 s, elapsed 6 min 31 s, node gypsum-gpu104 |
| U075 | unity Slurm `gpu`, 1080 Ti | 2196512 | `e35_full_zip_shuf_s1` | same, seed 1 | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 7 min 32 s, elapsed 5 min 49 s, node gypsum-gpu129 |
| U076 | unity Slurm `gpu`, 1080 Ti | 2196513 | `e35_full_zip_shuf_s2` | same, seed 2 | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 8 min 37 s, elapsed 5 min 22 s, node gypsum-gpu108 |
| U077 | unity Slurm `gpu`, 1080 Ti | 2196514 | `m70_train_zip` | released 70-bar checkpoint on the train split of the zip order | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 13 min 30 s, elapsed 13 min 40 s, node gypsum-gpu129 |
| U078 | unity Slurm `gpu`, 1080 Ti | 2196515 | `m70_vali_zip` | released 70-bar checkpoint on the validation split of the zip order | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 14 min 3 s, elapsed 6 min 50 s, node gypsum-gpu104 |
| U079 | unity Slurm `gpu`, 1080 Ti | 2196516 | `m140_train_zip` | released 140-bar checkpoint on the train split of the zip order | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 14 min 3 s, elapsed 13 min 40 s, node gypsum-gpu108 |
| U080 | unity Slurm `gpu`, 1080 Ti | 2196517 | `m140_vali_zip` | released 140-bar checkpoint on the validation split of the zip order | 2026-11-23 23:32 | COMPLETED 0:0, queue wait 15 min 40 s, elapsed 5 min 20 s, node gypsum-gpu129 |

Wave 5 "E30" (SPEC amendment A4, addition 1), submitted 2026-11-24 00:52:50 local with the wave 6 command and `--time=16:00:00`. Trigger evaluated from the training logs: mean best validation MSE over seeds is above 0.005 for both README-protocol 35-bar arms (text removed 0.00764 over seeds 0 to 2, full at least 0.0060 whatever the last epoch of the resubmitted seed 1 gives). Code trees `code/full3` (4bada28) and `code/notext3` (5f74f68) with `EPOCHS=30`. Everything else equals the README-protocol 35-bar runs.

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U081 | unity Slurm `gpu`, 1080 Ti | 2199176 | `t35_notext_zip_s0_stage1_e30` | retrain text removed, 35 bars, zip order, seed 0, stage-1 MOMENT, 30 epochs | 2026-11-24 00:52 | COMPLETED 0:0, queue wait 0 min 5 s, elapsed 11 h 5 min, node gypsum-gpu149 |
| U082 | unity Slurm `gpu`, 1080 Ti | 2199177 | `t35_full_zip_s0_stage1_e30` | retrain full, 35 bars, zip order, seed 0, stage-1 MOMENT, 30 epochs | 2026-11-24 00:52 | COMPLETED 0:0, queue wait 0 min 5 s, elapsed 10 h 20 min, node gypsum-gpu149 |
| U083 | unity Slurm `gpu`, 1080 Ti | 2199178 | `t35_notext_zip_s1_stage1_e30` | retrain text removed, 30 epochs, seed 1 | 2026-11-24 00:52 | COMPLETED 0:0, queue wait 0 min 5 s, elapsed 10 h 49 min, node gypsum-gpu149 |
| U084 | unity Slurm `gpu`, 1080 Ti | 2199179 | `t35_full_zip_s1_stage1_e30` | retrain full, 30 epochs, seed 1 | 2026-11-24 00:52 | COMPLETED 0:0, queue wait 0 min 5 s, elapsed 10 h 15 min, node gypsum-gpu149 |
| U085 | unity Slurm `gpu`, 1080 Ti | 2199180 | `t35_notext_zip_s2_stage1_e30` | retrain text removed, 30 epochs, seed 2 | 2026-11-24 00:52 | COMPLETED 0:0, queue wait 0 min 5 s, elapsed 10 h 50 min, node gypsum-gpu149 |
| U086 | unity Slurm `gpu`, 1080 Ti | 2199181 | `t35_full_zip_s2_stage1_e30` | retrain full, 30 epochs, seed 2 | 2026-11-24 00:52 | COMPLETED 0:0, queue wait 0 min 5 s, elapsed 9 h 31 min, node gypsum-gpu152 |

## Wave 7: original-script protocol (shuffled split) at 70 and 140 bars, submitted 2026-11-24 02:09 (SPEC amendment A5, condition met on the 35-bar partial logs, decision D22)

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U087 | unity Slurm `gpu`, 1080 Ti | 2202278 | `t70_notext_zip_s0_stage1_shuf` | text removed, 70 bars, shuffled split, seed 0, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 3 h 24 min, node gypsum-gpu152 |
| U088 | unity Slurm `gpu`, 1080 Ti | 2202279 | `t70_full_zip_s0_stage1_shuf` | full, 70 bars, shuffled split, seed 0, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 3 h 26 min, node gypsum-gpu152 |
| U089 | unity Slurm `gpu`, 1080 Ti | 2202280 | `t70_notext_zip_s1_stage1_shuf` | text removed, 70 bars, shuffled split, seed 1, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 3 h 1 min, node gypsum-gpu116 |
| U090 | unity Slurm `gpu`, 1080 Ti | 2202281 | `t70_full_zip_s1_stage1_shuf` | full, 70 bars, shuffled split, seed 1, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 14 min, node gypsum-gpu117 |
| U091 | unity Slurm `gpu`, 1080 Ti | 2202282 | `t70_notext_zip_s2_stage1_shuf` | text removed, 70 bars, shuffled split, seed 2, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 23 min, node gypsum-gpu127 |
| U092 | unity Slurm `gpu`, 1080 Ti | 2202283 | `t70_full_zip_s2_stage1_shuf` | full, 70 bars, shuffled split, seed 2, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 25 min, node gypsum-gpu127 |
| U093 | unity Slurm `gpu`, 1080 Ti | 2202284 | `t140_notext_zip_s0_stage1_shuf` | text removed, 140 bars, shuffled split, seed 0, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 38 min, node gypsum-gpu127 |
| U094 | unity Slurm `gpu`, 1080 Ti | 2202285 | `t140_full_zip_s0_stage1_shuf` | full, 140 bars, shuffled split, seed 0, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 8 min, node gypsum-gpu129 |
| U095 | unity Slurm `gpu`, 1080 Ti | 2202286 | `t140_notext_zip_s1_stage1_shuf` | text removed, 140 bars, shuffled split, seed 1, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 23 min, node gypsum-gpu130 |
| U096 | unity Slurm `gpu`, 1080 Ti | 2202287 | `t140_full_zip_s1_stage1_shuf` | full, 140 bars, shuffled split, seed 1, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 3 h 16 min, node gypsum-gpu130 |
| U097 | unity Slurm `gpu`, 1080 Ti | 2202288 | `t140_notext_zip_s2_stage1_shuf` | text removed, 140 bars, shuffled split, seed 2, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 59 s, elapsed 3 h 10 min, node gypsum-gpu132 |
| U098 | unity Slurm `gpu`, 1080 Ti | 2202289 | `t140_full_zip_s2_stage1_shuf` | full, 140 bars, shuffled split, seed 2, 10 epochs | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 59 s, elapsed 3 h 14 min, node gypsum-gpu138 |
| U099 | unity Slurm `gpu`, 1080 Ti | 2202290 | `e70_full_zip_shuf_s0` | released 70-bar checkpoint on the seed 0 shuffled test set, reference only | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 58 s, elapsed 5 min 27 s, node gypsum-gpu140 |
| U100 | unity Slurm `gpu`, 1080 Ti | 2202291 | `e70_full_zip_shuf_s1` | released 70-bar checkpoint on the seed 1 shuffled test set, reference only | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 58 s, elapsed 5 min 53 s, node gypsum-gpu104 |
| U101 | unity Slurm `gpu`, 1080 Ti | 2202292 | `e70_full_zip_shuf_s2` | released 70-bar checkpoint on the seed 2 shuffled test set, reference only | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 58 s, elapsed 5 min 51 s, node gypsum-gpu104 |
| U102 | unity Slurm `gpu`, 1080 Ti | 2202293 | `e140_full_zip_shuf_s0` | released 140-bar checkpoint on the seed 0 shuffled test set, reference only | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 58 s, elapsed 5 min 54 s, node gypsum-gpu104 |
| U103 | unity Slurm `gpu`, 1080 Ti | 2202294 | `e140_full_zip_shuf_s1` | released 140-bar checkpoint on the seed 1 shuffled test set, reference only | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 58 s, elapsed 5 min 58 s, node gypsum-gpu108 |
| U104 | unity Slurm `gpu`, 1080 Ti | 2202295 | `e140_full_zip_shuf_s2` | released 140-bar checkpoint on the seed 2 shuffled test set, reference only | 2026-11-24 02:09 | COMPLETED 0:0, queue wait 0 min 58 s, elapsed 6 min 6 s, node gypsum-gpu108 |

## CPU job: rebuild of the shuffled splits (SPEC amendment A6, addition 6), submitted 2026-11-24 02:26

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U105 | unity Slurm `cpu` | 2202739 | `shuffled_splits` | `split_ids.py`: train, test and validation ids of the shuffled split for seeds 0 to 2 at 35, 70 and 140 bars, written to `runs/shuffled_splits.json`. No model, no score. A first attempt on the laptop at 02:14 hung on the Windows mount and was killed with no output | 2026-11-24 02:26 | COMPLETED 0:0, queue wait 0 min 41 s, elapsed 2 min 33 s, node cpu087 |

## Wave 8: wrong-text check on our own 35-bar shuffled full checkpoints (SPEC amendment A6, addition 7), submitted 2026-11-24 03:07

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U106 | unity Slurm `gpu`, 1080 Ti | 2204206 | `x35_all_zip_shuf_s0` | retrained shuffled full model of seed 0, test texts permuted across all test examples, permutation seed 0 | 2026-11-24 03:07 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 47 s, node gypsum-gpu129 |
| U107 | unity Slurm `gpu`, 1080 Ti | 2204207 | `x35_type_zip_shuf_s0` | retrained shuffled full model of seed 0, test texts permuted within event type, permutation seed 0 | 2026-11-24 03:07 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 50 s, node gypsum-gpu129 |
| U108 | unity Slurm `gpu`, 1080 Ti | 2204208 | `x35_all_zip_shuf_s1` | same, seed 1, permuted across all test examples | 2026-11-24 03:07 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 45 s, node gypsum-gpu138 |
| U109 | unity Slurm `gpu`, 1080 Ti | 2204209 | `x35_type_zip_shuf_s1` | same, seed 1, permuted within event type | 2026-11-24 03:07 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 52 s, node gypsum-gpu138 |
| U110 | unity Slurm `gpu`, 1080 Ti | 2204210 | `x35_all_zip_shuf_s2` | same, seed 2, permuted across all test examples | 2026-11-24 03:07 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 54 s, node gypsum-gpu140 |
| U111 | unity Slurm `gpu`, 1080 Ti | 2204211 | `x35_type_zip_shuf_s2` | same, seed 2, permuted within event type | 2026-11-24 03:07 | COMPLETED 0:0, queue wait 0 min 28 s, elapsed 5 min 57 s, node gypsum-gpu140 |

## Wave 9: wrong-text checks on our shuffled 70 and 140 bar full checkpoints (2026-11-24 05:49)

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U112 | unity Slurm `gpu`, 1080 Ti | 2207521 | `x70_all_zip_shuf_s0` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t70_full_zip_s0_stage1_shuf with another example's text, scheme all, permutation seed 0 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 6 min 2 s, node gypsum-gpu152 |
| U113 | unity Slurm `gpu`, 1080 Ti | 2207522 | `x70_type_zip_shuf_s0` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t70_full_zip_s0_stage1_shuf with another example's text, scheme type, permutation seed 0 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 6 min 31 s, node gypsum-gpu152 |
| U114 | unity Slurm `gpu`, 1080 Ti | 2207523 | `x70_all_zip_shuf_s1` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t70_full_zip_s1_stage1_shuf with another example's text, scheme all, permutation seed 1 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 6 min 32 s, node gypsum-gpu152 |
| U115 | unity Slurm `gpu`, 1080 Ti | 2207524 | `x70_type_zip_shuf_s1` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t70_full_zip_s1_stage1_shuf with another example's text, scheme type, permutation seed 1 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 5 min 13 s, node gypsum-gpu127 |
| U116 | unity Slurm `gpu`, 1080 Ti | 2207525 | `x70_all_zip_shuf_s2` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t70_full_zip_s2_stage1_shuf with another example's text, scheme all, permutation seed 2 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 5 min 23 s, node gypsum-gpu129 |
| U117 | unity Slurm `gpu`, 1080 Ti | 2207526 | `x70_type_zip_shuf_s2` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t70_full_zip_s2_stage1_shuf with another example's text, scheme type, permutation seed 2 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 5 min 23 s, node gypsum-gpu129 |
| U118 | unity Slurm `gpu`, 1080 Ti | 2207527 | `x140_all_zip_shuf_s0` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t140_full_zip_s0_stage1_shuf with another example's text, scheme all, permutation seed 0 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 6 min 14 s, node gypsum-gpu130 |
| U119 | unity Slurm `gpu`, 1080 Ti | 2207528 | `x140_type_zip_shuf_s0` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t140_full_zip_s0_stage1_shuf with another example's text, scheme type, permutation seed 0 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 6 min 15 s, node gypsum-gpu130 |
| U120 | unity Slurm `gpu`, 1080 Ti | 2207529 | `x140_all_zip_shuf_s1` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t140_full_zip_s1_stage1_shuf with another example's text, scheme all, permutation seed 1 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 6 min 7 s, node gypsum-gpu130 |
| U121 | unity Slurm `gpu`, 1080 Ti | 2207530 | `x140_type_zip_shuf_s1` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t140_full_zip_s1_stage1_shuf with another example's text, scheme type, permutation seed 1 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 0 min 29 s, elapsed 5 min 11 s, node gypsum-gpu132 |
| U122 | unity Slurm `gpu`, 1080 Ti | 2207531 | `x140_all_zip_shuf_s2` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t140_full_zip_s2_stage1_shuf with another example's text, scheme all, permutation seed 2 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 1 min 0 s, elapsed 5 min 31 s, node gypsum-gpu138 |
| U123 | unity Slurm `gpu`, 1080 Ti | 2207532 | `x140_type_zip_shuf_s2` | wrong-text check (SPEC A6 addition 7): our shuffled full checkpoint t140_full_zip_s2_stage1_shuf with another example's text, scheme type, permutation seed 2 | 2026-11-24 05:49 | COMPLETED 0:0, queue wait 1 min 0 s, elapsed 5 min 29 s, node gypsum-gpu138 |

## Wave 10: own-split exports of retrained checkpoints, SPEC A7 addition 8 (2026-11-24 06:15)

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U124 | unity Slurm `gpu`, 1080 Ti | 2207949 | `r35_full_train_zip_s0` | own-split export (SPEC A7 addition 8a): README-protocol full checkpoint of seed 0 on the README train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 9 s, elapsed 12 min 41 s, node gypsum-gpu127 |
| U125 | unity Slurm `gpu`, 1080 Ti | 2207950 | `r35_full_train_zip_s1` | own-split export (SPEC A7 addition 8a): README-protocol full checkpoint of seed 1 on the README train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 9 s, elapsed 13 min 8 s, node gypsum-gpu129 |
| U126 | unity Slurm `gpu`, 1080 Ti | 2207951 | `r35_full_train_zip_s2` | own-split export (SPEC A7 addition 8a): README-protocol full checkpoint of seed 2 on the README train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 9 s, elapsed 13 min 9 s, node gypsum-gpu129 |
| U127 | unity Slurm `gpu`, 1080 Ti | 2207952 | `r35_notext_train_zip_s0` | own-split export (SPEC A7 addition 8a): README-protocol text-removed checkpoint of seed 0 on the README train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 9 s, elapsed 15 min 17 s, node gypsum-gpu130 |
| U128 | unity Slurm `gpu`, 1080 Ti | 2207953 | `r35_notext_train_zip_s1` | own-split export (SPEC A7 addition 8a): README-protocol text-removed checkpoint of seed 1 on the README train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 9 s, elapsed 15 min 24 s, node gypsum-gpu130 |
| U129 | unity Slurm `gpu`, 1080 Ti | 2207954 | `r35_notext_train_zip_s2` | own-split export (SPEC A7 addition 8a): README-protocol text-removed checkpoint of seed 2 on the README train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 8 s, elapsed 15 min 23 s, node gypsum-gpu130 |
| U130 | unity Slurm `gpu`, 1080 Ti | 2207955 | `s35_full_train_zip_shuf_s0` | own-split export (SPEC A7 addition 8b): shuffled 35-bar full checkpoint of seed 0 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 8 s, elapsed 12 min 37 s, node gypsum-gpu132 |
| U131 | unity Slurm `gpu`, 1080 Ti | 2207956 | `s35_full_vali_zip_shuf_s0` | own-split export (SPEC A7 addition 8b): shuffled 35-bar full checkpoint of seed 0 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 8 s, elapsed 6 min 3 s, node gypsum-gpu138 |
| U132 | unity Slurm `gpu`, 1080 Ti | 2207957 | `s35_full_train_zip_shuf_s1` | own-split export (SPEC A7 addition 8b): shuffled 35-bar full checkpoint of seed 1 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 8 s, elapsed 13 min 52 s, node gypsum-gpu138 |
| U133 | unity Slurm `gpu`, 1080 Ti | 2207958 | `s35_full_vali_zip_shuf_s1` | own-split export (SPEC A7 addition 8b): shuffled 35-bar full checkpoint of seed 1 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 8 s, elapsed 5 min 53 s, node gypsum-gpu138 |
| U134 | unity Slurm `gpu`, 1080 Ti | 2207959 | `s35_full_train_zip_shuf_s2` | own-split export (SPEC A7 addition 8b): shuffled 35-bar full checkpoint of seed 2 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 18 min 48 s, node gypsum-gpu140 |
| U135 | unity Slurm `gpu`, 1080 Ti | 2207960 | `s35_full_vali_zip_shuf_s2` | own-split export (SPEC A7 addition 8b): shuffled 35-bar full checkpoint of seed 2 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 9 min 9 s, node gypsum-gpu140 |
| U136 | unity Slurm `gpu`, 1080 Ti | 2207961 | `s70_full_train_zip_shuf_s0` | own-split export (SPEC A7 addition 8b): shuffled 70-bar full checkpoint of seed 0 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 19 min 7 s, node gypsum-gpu140 |
| U137 | unity Slurm `gpu`, 1080 Ti | 2207962 | `s70_full_vali_zip_shuf_s0` | own-split export (SPEC A7 addition 8b): shuffled 70-bar full checkpoint of seed 0 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 9 min 23 s, node gypsum-gpu140 |
| U138 | unity Slurm `gpu`, 1080 Ti | 2207963 | `s70_full_train_zip_shuf_s1` | own-split export (SPEC A7 addition 8b): shuffled 70-bar full checkpoint of seed 1 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 19 min 4 s, node gypsum-gpu140 |
| U139 | unity Slurm `gpu`, 1080 Ti | 2207964 | `s70_full_vali_zip_shuf_s1` | own-split export (SPEC A7 addition 8b): shuffled 70-bar full checkpoint of seed 1 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 9 min 12 s, node gypsum-gpu140 |
| U140 | unity Slurm `gpu`, 1080 Ti | 2207965 | `s70_full_train_zip_shuf_s2` | own-split export (SPEC A7 addition 8b): shuffled 70-bar full checkpoint of seed 2 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 18 min 59 s, node gypsum-gpu140 |
| U141 | unity Slurm `gpu`, 1080 Ti | 2207966 | `s70_full_vali_zip_shuf_s2` | own-split export (SPEC A7 addition 8b): shuffled 70-bar full checkpoint of seed 2 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 9 min 9 s, node gypsum-gpu140 |
| U142 | unity Slurm `gpu`, 1080 Ti | 2207967 | `s140_full_train_zip_shuf_s0` | own-split export (SPEC A7 addition 8b): shuffled 140-bar full checkpoint of seed 0 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 13 min 52 s, node gypsum-gpu104 |
| U143 | unity Slurm `gpu`, 1080 Ti | 2207968 | `s140_full_vali_zip_shuf_s0` | own-split export (SPEC A7 addition 8b): shuffled 140-bar full checkpoint of seed 0 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 0 min 39 s, elapsed 5 min 54 s, node gypsum-gpu104 |
| U144 | unity Slurm `gpu`, 1080 Ti | 2207969 | `s140_full_train_zip_shuf_s1` | own-split export (SPEC A7 addition 8b): shuffled 140-bar full checkpoint of seed 1 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 1 min 11 s, elapsed 13 min 36 s, node gypsum-gpu104 |
| U145 | unity Slurm `gpu`, 1080 Ti | 2207970 | `s140_full_vali_zip_shuf_s1` | own-split export (SPEC A7 addition 8b): shuffled 140-bar full checkpoint of seed 1 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 1 min 11 s, elapsed 5 min 55 s, node gypsum-gpu108 |
| U146 | unity Slurm `gpu`, 1080 Ti | 2207971 | `s140_full_train_zip_shuf_s2` | own-split export (SPEC A7 addition 8b): shuffled 140-bar full checkpoint of seed 2 on its own train split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 1 min 11 s, elapsed 13 min 29 s, node gypsum-gpu108 |
| U147 | unity Slurm `gpu`, 1080 Ti | 2207972 | `s140_full_vali_zip_shuf_s2` | own-split export (SPEC A7 addition 8b): shuffled 140-bar full checkpoint of seed 2 on its own validation split | 2026-11-24 06:15 | COMPLETED 0:0, queue wait 1 min 11 s, elapsed 6 min 13 s, node gypsum-gpu108 |

## Wave 11: 30-epoch extension at 70 and 140 bars and checks on the 35-bar 30-epoch checkpoints (SPEC A8), submitted 2026-11-24 12:06 local

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U148 | unity Slurm `gpu`, 1080 Ti | 2218913 | `t70_notext_zip_s0_stage1_e30` | retrain text removed, 70 bars, zip order, seed 0, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 17 s, elapsed 10 h 37 min, node gypsum-gpu149 |
| U149 | unity Slurm `gpu`, 1080 Ti | 2218914 | `t70_full_zip_s0_stage1_e30` | retrain full, 70 bars, zip order, seed 0, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 17 s, elapsed 9 h 51 min, node gypsum-gpu127 |
| U150 | unity Slurm `gpu`, 1080 Ti | 2218915 | `t70_notext_zip_s1_stage1_e30` | retrain text removed, 70 bars, zip order, seed 1, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 10 h 40 min, node gypsum-gpu129 |
| U151 | unity Slurm `gpu`, 1080 Ti | 2218916 | `t70_full_zip_s1_stage1_e30` | retrain full, 70 bars, zip order, seed 1, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 10 h 41 min, node gypsum-gpu129 |
| U152 | unity Slurm `gpu`, 1080 Ti | 2218917 | `t70_notext_zip_s2_stage1_e30` | retrain text removed, 70 bars, zip order, seed 2, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 10 h 39 min, node gypsum-gpu129 |
| U153 | unity Slurm `gpu`, 1080 Ti | 2218918 | `t70_full_zip_s2_stage1_e30` | retrain full, 70 bars, zip order, seed 2, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 9 h 46 min, node gypsum-gpu130 |
| U154 | unity Slurm `gpu`, 1080 Ti | 2218919 | `t140_notext_zip_s0_stage1_e30` | retrain text removed, 140 bars, zip order, seed 0, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 10 h 40 min, node gypsum-gpu130 |
| U155 | unity Slurm `gpu`, 1080 Ti | 2218920 | `t140_full_zip_s0_stage1_e30` | retrain full, 140 bars, zip order, seed 0, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 9 h 3 min, node gypsum-gpu132 |
| U156 | unity Slurm `gpu`, 1080 Ti | 2218921 | `t140_notext_zip_s1_stage1_e30` | retrain text removed, 140 bars, zip order, seed 1, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 9 h 43 min, node gypsum-gpu104 |
| U157 | unity Slurm `gpu`, 1080 Ti | 2218922 | `t140_full_zip_s1_stage1_e30` | retrain full, 140 bars, zip order, seed 1, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 16 s, elapsed 9 h 31 min, node gypsum-gpu109 |
| U158 | unity Slurm `gpu`, 1080 Ti | 2218923 | `t140_notext_zip_s2_stage1_e30` | retrain text removed, 140 bars, zip order, seed 2, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 9 h 51 min, node gypsum-gpu109 |
| U159 | unity Slurm `gpu`, 1080 Ti | 2218924 | `t140_full_zip_s2_stage1_e30` | retrain full, 140 bars, zip order, seed 2, stage-1 MOMENT, 30 epochs (SPEC A8, addition 9) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 9 h 7 min, node gypsum-gpu110 |
| U160 | unity Slurm `gpu`, 1080 Ti | 2218925 | `r35_full_train_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README train split, 35 bars (SPEC A8, addition 11) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 18 min 28 s, node gypsum-gpu112 |
| U161 | unity Slurm `gpu`, 1080 Ti | 2218926 | `r35_full_train_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README train split, 35 bars (SPEC A8, addition 11) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 18 min 17 s, node gypsum-gpu112 |
| U162 | unity Slurm `gpu`, 1080 Ti | 2218927 | `r35_full_train_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README train split, 35 bars (SPEC A8, addition 11) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 18 min 22 s, node gypsum-gpu112 |
| U163 | unity Slurm `gpu`, 1080 Ti | 2218928 | `r35_notext_train_zip_s0_e30` | 30-epoch text-removed checkpoint of seed 0 on the README train split, 35 bars (SPEC A8, addition 11) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 18 min 23 s, node gypsum-gpu112 |
| U164 | unity Slurm `gpu`, 1080 Ti | 2218929 | `r35_notext_train_zip_s1_e30` | 30-epoch text-removed checkpoint of seed 1 on the README train split, 35 bars (SPEC A8, addition 11) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 18 min 28 s, node gypsum-gpu112 |
| U165 | unity Slurm `gpu`, 1080 Ti | 2218930 | `r35_notext_train_zip_s2_e30` | 30-epoch text-removed checkpoint of seed 2 on the README train split, 35 bars (SPEC A8, addition 11) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 18 min 24 s, node gypsum-gpu112 |
| U166 | unity Slurm `gpu`, 1080 Ti | 2218931 | `y35_all_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README test split with texts permuted across all examples, 35 bars (SPEC A8, addition 10) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 7 min 13 s, node gypsum-gpu112 |
| U167 | unity Slurm `gpu`, 1080 Ti | 2218932 | `y35_type_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README test split with texts permuted within the event type, 35 bars (SPEC A8, addition 10) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 48 s, elapsed 4 min 42 s, node gypsum-gpu117 |
| U168 | unity Slurm `gpu`, 1080 Ti | 2218933 | `y35_all_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README test split with texts permuted across all examples, 35 bars (SPEC A8, addition 10) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 1 min 19 s, elapsed 5 min 3 s, node gypsum-gpu127 |
| U169 | unity Slurm `gpu`, 1080 Ti | 2218934 | `y35_type_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README test split with texts permuted within the event type, 35 bars (SPEC A8, addition 10) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 4 min 29 s, elapsed 4 min 53 s, node gypsum-gpu152 |
| U170 | unity Slurm `gpu`, 1080 Ti | 2218936 | `y35_all_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README test split with texts permuted across all examples, 35 bars (SPEC A8, addition 10) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 6 min 3 s, elapsed 4 min 42 s, node gypsum-gpu117 |
| U171 | unity Slurm `gpu`, 1080 Ti | 2218937 | `y35_type_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README test split with texts permuted within the event type, 35 bars (SPEC A8, addition 10) | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 6 min 35 s, elapsed 5 min 34 s, node gypsum-gpu127 |

CPU job of wave 11, submitted 2026-11-24 12:06 local with `sbatch -p cpu --cpus-per-task=2 --mem=16G --time=01:00:00`. No GPU and no forecast: `stage/drift.py` on final checkpoints (SPEC A4 addition 3, restated in A8).

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U172 | unity Slurm `cpu` | 2218938 | `drift_final` | weight-drift check: the released 35-bar checkpoint and the final `best_model.pth` of the six 30-epoch runs, the six 10-epoch README runs and the six shuffled runs at 35 bars | 2026-11-24 12:06 | COMPLETED 0:0, queue wait 0 min 17 s, elapsed 2 min 46 s, node cpu034 |

## Wave 12: wrong-text check on the 70 and 140 bar 30-epoch full checkpoints (SPEC A8, addition 10), queued behind their training jobs, submitted 2026-11-24 19:35 local

| id | backend | job id | name | purpose | submitted (local) | state |
|---|---|---|---|---|---|---|
| U173 | unity Slurm `gpu`, 1080 Ti | 2237610 | `y70_all_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README test split with texts permuted across all examples, 70 bars (SPEC A8, addition 10). Held by Slurm until training job 2218914 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 2 h 22 min, elapsed 5 min 4 s, node gypsum-gpu104 |
| U174 | unity Slurm `gpu`, 1080 Ti | 2237611 | `y70_type_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README test split with texts permuted within the event type, 70 bars (SPEC A8, addition 10). Held by Slurm until training job 2218914 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 2 h 22 min, elapsed 5 min 13 s, node gypsum-gpu109 |
| U175 | unity Slurm `gpu`, 1080 Ti | 2237612 | `y70_all_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README test split with texts permuted across all examples, 70 bars (SPEC A8, addition 10). Held by Slurm until training job 2218916 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 3 h 12 min, elapsed 4 min 47 s, node gypsum-gpu155 |
| U176 | unity Slurm `gpu`, 1080 Ti | 2237623 | `y70_type_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README test split with texts permuted within the event type, 70 bars (SPEC A8, addition 10). Held by Slurm until training job 2218916 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 3 h 12 min, elapsed 4 min 58 s, node gypsum-gpu109 |
| U177 | unity Slurm `gpu`, 1080 Ti | 2237624 | `y70_all_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README test split with texts permuted across all examples, 70 bars (SPEC A8, addition 10). Held by Slurm until training job 2218918 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 2 h 17 min, elapsed 24 min 8 s, node gypsum-gpu117 |
| U178 | unity Slurm `gpu`, 1080 Ti | 2237625 | `y70_type_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README test split with texts permuted within the event type, 70 bars (SPEC A8, addition 10). Held by Slurm until training job 2218918 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 2 h 17 min, elapsed 5 min 8 s, node gypsum-gpu117 |
| U179 | unity Slurm `gpu`, 1080 Ti | 2237626 | `y140_all_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README test split with texts permuted across all examples, 140 bars (SPEC A8, addition 10). Held by Slurm until training job 2218920 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 1 h 34 min, elapsed 4 min 56 s, node gypsum-gpu146 |
| U180 | unity Slurm `gpu`, 1080 Ti | 2237627 | `y140_type_zip_s0_e30` | 30-epoch full checkpoint of seed 0 on the README test split with texts permuted within the event type, 140 bars (SPEC A8, addition 10). Held by Slurm until training job 2218920 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 1 h 34 min, elapsed 24 min 15 s, node gypsum-gpu117 |
| U181 | unity Slurm `gpu`, 1080 Ti | 2237628 | `y140_all_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README test split with texts permuted across all examples, 140 bars (SPEC A8, addition 10). Held by Slurm until training job 2218922 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 2 h 2 min, elapsed 5 min 33 s, node gypsum-gpu109 |
| U182 | unity Slurm `gpu`, 1080 Ti | 2237629 | `y140_type_zip_s1_e30` | 30-epoch full checkpoint of seed 1 on the README test split with texts permuted within the event type, 140 bars (SPEC A8, addition 10). Held by Slurm until training job 2218922 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 2 h 2 min, elapsed 4 min 46 s, node gypsum-gpu144 |
| U183 | unity Slurm `gpu`, 1080 Ti | 2237630 | `y140_all_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README test split with texts permuted across all examples, 140 bars (SPEC A8, addition 10). Held by Slurm until training job 2218924 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 1 h 39 min, elapsed 5 min 21 s, node gypsum-gpu155 |
| U184 | unity Slurm `gpu`, 1080 Ti | 2237631 | `y140_type_zip_s2_e30` | 30-epoch full checkpoint of seed 2 on the README test split with texts permuted within the event type, 140 bars (SPEC A8, addition 10). Held by Slurm until training job 2218924 ends with exit code 0 | 2026-11-24 19:35 | COMPLETED 0:0, held by the dependency and then queued for 1 h 39 min, elapsed 5 min 21 s, node gypsum-gpu155 |
