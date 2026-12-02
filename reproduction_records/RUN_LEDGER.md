# CAMEF reproduction: run ledger

One block per job, keyed by the id in `JOBS.md`. Paths are relative to `D:\Quant\Fall 2026\EventTSLM_otherbranches\reproduce_camef` unless they start with a drive or a slash. Times are laptop local (EST, UTC-5). Timing is split into queue wait, preprocessing, active evaluation and active training.

Code identities
- Upstream: `bd31b0cc327081f309d3f1510efa8855e351bb75` (branch `publish-camef-code`)
- Text-removed patch: commit `a6b7887` on branch `ablation/no-text`, one file, 5 insertions and 5 deletions. sha256 of `git diff bd31b0c a6b7887`: `eaadff8149a048ec9ca364b847317dc20ec36d4902f0750189398088f0fc735e`
- Our wrappers: `eventtslm_repro/` on branch `repro/camef`. Deployed trees on Unity: `code/full` is commit `49d1f55a4c9dceb2c8e81db943545b289bfe9957` (upstream plus wrappers), `code/notext` is commit `2367fe9244c64c479441fc6e7ab0a4235e3a09ff` (the same plus the patch). `git diff repro/camef repro/camef-notext` has the patch's sha256 above, and `diff -r` of the two deployed trees shows only `CAMEF/model/CAMEF.py`.
- Archives deployed (code only: `CAMEF`, `eventtslm_repro`, `README.md`): `full_49d1f55...tar` sha256 `db72b3b10d8b225a6f8e537a5851e49d16a7438cdb2fd39ec8ed24ab2234c054`, `notext_2367fe9...tar` sha256 `61378f9c2215a8c8e55bfedc6994cf4850553e4a43ec62d70a2b036b631d6024`

## L001 asset download (local)

- Command: `rclone backend copyid gdrive: 1ejmUgVOOiHST3RjHPqsn2P3i_woGPYX_ assets/dataset_zip/` then, for L in 35 70 140, `rclone copy gdrive:CAMEF_SP500_Len$L assets/checkpoints/CAMEF_SP500_Len$L --drive-root-folder-id 1nTRvr99YC_SezKXqvZ9px6sEWFW5uEvw`, run from `_local/` in Git Bash
- Environment: rclone v1.75.1 on Windows, remote `gdrive:` (the CEO's Drive, used only to read the authors' public links)
- Resources: laptop, no GPU
- stdout and stderr: `_local/logs/download_assets.log`
- Expected output: `_local/assets/dataset_zip/dataset.zip` and three folders `_local/assets/checkpoints/CAMEF_SP500_Len{35,70,140}` each with `best_model.pth` and `tokenizer/`
- Resume behavior: rerun the same command. rclone skips files already complete and restarts a partial file from zero.
- Submitted 2026-11-23 19:43:24. Final state: exit 0 at 20:10. Dataset done 19:54:37, checkpoints 20:01:03, 20:06:05 and about 20:10. Local sha256 of the dataset zip and of the 35-bar checkpoint equal the Drive values.

## L002 environment build (local, WSL)

- Command: `UV_CACHE_DIR=$PWD/_local/uvcache bash eventtslm_repro/make_env.sh $PWD/_local/venv` from the codebase root in WSL Ubuntu-24.04
- Environment: uv 0.13.1, CPython 3.11.9 managed by uv, 49 pins in `eventtslm_repro/requirements.txt` installed with `--no-deps`
- Source of the pins: the `pip:` section of upstream `CAMEF/moment.yml` in full except `chronos==0.3` (not imported by the code), plus the conda pins of the Python packages the code imports or needs at import time (pandas 2.2.2, scikit-learn 1.5.0, scipy 1.13.1, joblib 1.4.2, threadpoolctl 3.5.0, python-dateutil 2.9.0, pytz 2024.1, tzdata 2024.1, six 1.16.0, packaging 24.0). matplotlib, PyQt and the other conda packages are not imported by the code and are left out.
- Resources: laptop, no GPU
- stdout and stderr: `_local/logs/make_env_wsl.log`
- Expected output: `_local/venv/` with `freeze.txt`
- Resume behavior: rerun. uv reuses its cache.
- Submitted 2026-11-23 19:46. First attempt failed at 20:09 (`failed to rename ... Permission denied` in the uv cache on the Windows mount). Rerun of the same command at 20:10 finished 20:23 with exit 0: python 3.11.9, torch 2.3.0+cu121, transformers 4.43.1, cuda True. `freeze.txt` sha256 `f6a292d53791c0a8e70436d048f92faf16046d135f440eea74c6587535eb3ef2`, equal to the Unity environment's.

## Unity jobs: common description

Workspace `/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro`, referred to as WS.

- Command: `sbatch --parsable -p gpu --constraint=1080ti --cpus-per-task=6 --mem=32G --time=<limit> --job-name=<name> --export=ALL,ARM=<full|notext>,MODE=<smoke|eval|train>,LEN=<35|70|140>,ORDER=<zip|sorted>,SEED=<seed>,INIT=<stage1|hf>,RUN=<name> code/<ARM>/eventtslm_repro/slurm_arm.sbatch`, issued from `WS/camef` by `stage/unity_submit.sh`.
- The batch script calls `eventtslm_repro/run_arm.sh`, which runs, from inside the code tree:
  - eval: `launch.py --listdir <order> test.py --checkpoint WS/camef/assets/checkpoints/CAMEF_SP500_Len<LEN>/best_model.pth --bert-model ... --gpt-model ... --moment-model ... --event-dir data/event --series-dir data/series --series-id SP500 --seq-len <LEN> --pred-len <LEN> --batch-size 10 --split test` (upstream's README command with pinned local model folders), then `export_eval.py` on the same checkpoint and `recompute.py`.
  - train: `launch.py --seed <seed> --listdir <order> [--moment-init WS/camef/assets/derived/moment_stage1.pt] train.py ... --seq-len <LEN> --pred-len <LEN> --batch-size 10 --epochs 10 --output-path <run>/model`, then `export_eval.py` and `recompute.py` on `<run>/model/best_model.pth`.
  - smoke: `export_eval.py --split train --limit 20` on the released checkpoint, then `recompute.py`.
- Software environment: `WS/camef/venv` (Python 3.11.9, the 49 pins of `eventtslm_repro/requirements.txt`, freeze sha256 f6a292d5...). `HF_HOME=WS/camef/cache/hf`. No network access is needed at run time.
- Upstream SHA: bd31b0c under both trees.
- Input manifest: data `WS/camef/data` (manifest sha256 d8add006..., zip order sha256 df4892b9...), checkpoints and backbones as in `ASSETS.md`, stage-1 MOMENT state `assets/derived/moment_stage1.pt` (sha256 `fca396036b3cb2d9c95fa69f66ad0f17755999c0c8b36a8c3bc3badc3e9c7274`, tensor digest `fec71287da5ce1a15a0c7c3643fd81a0dfa002d08ed9622918bdec94d9984c42`, the same digest in the 35, 70 and 140 bar checkpoints).
- Requested: partition `gpu` (non-preemptible), 1 GPU with feature `1080ti` (GTX 1080 Ti, 11 GB), 6 CPUs, 32 GB, wall limit 45 min for eval and 12 h for train. Account `pi_andrewlan_umass_edu`, QOS `normal`.
- stdout and stderr: `WS/camef/logs/slurm-<name>-<jobid>.out`.
- Expected output: `WS/camef/runs/<name>/eval_test/{pred.npz,meta.json,recomputed.json}`, and for train also `model/{best_model.pth,lastest_model.pth,log.txt,tokenizer/}`.
- Resume behavior: none inside upstream training (no optimizer, scheduler or RNG state is saved). A failed or cancelled training job is resubmitted from zero under a new run name. The submit script refuses a run name whose folder exists. Evaluation is rerunnable as is.

## U003 smoke (job 2190581)

- `MODE=smoke ARM=full LEN=35 ORDER=zip RUN=smoke35`, limit 30 min.
- Submitted 21:01:34 local, started 21:01:40 (queue wait about 5 s), node gypsum-gpu130, GTX 1080 Ti. Final state COMPLETED, exit 0:0, elapsed 1 min 33 s.
- Timing: preprocessing (dataset build and model load) about 55 s, active evaluation 19 s for 2 batches (9.2 s per batch after the first), no training.
- Result of the check: upstream's scalar and the float64 recompute from the exported arrays differ by 1.1e-19 in MSE and 0 in MAE on the first 20 train examples. Those 20 examples are a labeled smoke subset of the training split and are not a result.

## Wave 1 (jobs 2190644 to 2190657), submitted 2026-11-23 21:03:46 local

| job | name | MODE | ARM | LEN | ORDER | SEED | INIT | limit |
|---|---|---|---|---|---|---|---|---|
| 2190644 | e35_full_zip | eval | full | 35 | zip | | | 00:45 |
| 2190645 | e35_full_sorted | eval | full | 35 | sorted | | | 00:45 |
| 2190646 | t35_notext_zip_s0_stage1 | train | notext | 35 | zip | 0 | stage1 | 12:00 |
| 2190647 | t35_full_zip_s0_stage1 | train | full | 35 | zip | 0 | stage1 | 12:00 |
| 2190648 | t35_notext_zip_s1_stage1 | train | notext | 35 | zip | 1 | stage1 | 12:00 |
| 2190649 | t35_full_zip_s1_stage1 | train | full | 35 | zip | 1 | stage1 | 12:00 |
| 2190650 | t35_notext_zip_s2_stage1 | train | notext | 35 | zip | 2 | stage1 | 12:00 |
| 2190651 | t35_full_zip_s2_stage1 | train | full | 35 | zip | 2 | stage1 | 12:00 |
| 2190652 | t35_notext_zip_s0_hf | train | notext | 35 | zip | 0 | hf | 12:00 |
| 2190653 | t35_full_zip_s0_hf | train | full | 35 | zip | 0 | hf | 12:00 |
| 2190654 | e70_full_zip | eval | full | 70 | zip | | | 00:45 |
| 2190655 | e70_full_sorted | eval | full | 70 | sorted | | | 00:45 |
| 2190656 | e140_full_zip | eval | full | 140 | zip | | | 00:45 |
| 2190657 | e140_full_sorted | eval | full | 140 | sorted | | | 00:45 |

Queue wait: the first ten started 4 s after submission (21:03:50), the next three at 21:04:23. Final states, exit codes and timings are filled in as jobs end.

## Wave 2 (jobs 2190739 to 2190754), submitted 2026-11-23 21:06:14 local

Same command as wave 1 except `--cpus-per-task=2 --mem=16G`. All are `MODE=train`, `ORDER=zip`, limit 12:00.

| job | name | ARM | LEN | SEED | INIT |
|---|---|---|---|---|---|
| 2190739 | t70_notext_zip_s0_stage1 | notext | 70 | 0 | stage1 |
| 2190740 | t70_full_zip_s0_stage1 | full | 70 | 0 | stage1 |
| 2190741 | t140_notext_zip_s0_stage1 | notext | 140 | 0 | stage1 |
| 2190742 | t140_full_zip_s0_stage1 | full | 140 | 0 | stage1 |
| 2190743 | t70_notext_zip_s1_stage1 | notext | 70 | 1 | stage1 |
| 2190744 | t70_full_zip_s1_stage1 | full | 70 | 1 | stage1 |
| 2190745 | t70_notext_zip_s2_stage1 | notext | 70 | 2 | stage1 |
| 2190746 | t70_full_zip_s2_stage1 | full | 70 | 2 | stage1 |
| 2190747 | t140_notext_zip_s1_stage1 | notext | 140 | 1 | stage1 |
| 2190748 | t140_full_zip_s1_stage1 | full | 140 | 1 | stage1 |
| 2190749 | t140_notext_zip_s2_stage1 | notext | 140 | 2 | stage1 |
| 2190750 | t140_full_zip_s2_stage1 | full | 140 | 2 | stage1 |
| 2190751 | t70_notext_zip_s0_hf | notext | 70 | 0 | hf |
| 2190752 | t70_full_zip_s0_hf | full | 70 | 0 | hf |
| 2190753 | t140_notext_zip_s0_hf | notext | 140 | 0 | hf |
| 2190754 | t140_full_zip_s0_hf | full | 140 | 0 | hf |

## Wave 1 evaluations: final states (read from `sacct` at 21:22 local)

| job | name | state | exit | elapsed | README command MSE | README command MAE | export MSE | peak GPU memory | active evaluation (export pass) |
|---|---|---|---|---|---|---|---|---|---|
| 2190644 | e35_full_zip | COMPLETED | 0:0 | 00:10:38 | 0.0004729724390061357 | 0.014953367893976853 | 0.0004729724390061357 | 4476.4 MiB | 262.2 s |
| 2190645 | e35_full_sorted | COMPLETED | 0:0 | 00:09:05 | 0.0003721935251006402 | 0.01421019182314984 | 0.0003721935251006402 | 4476.4 MiB | 213.3 s |
| 2190654 | e70_full_zip | COMPLETED | 0:0 | 00:10:56 | 0.000632598224595974 | 0.016962354784855298 | 0.000632598224595974 | 4478.9 MiB | 269.7 s |
| 2190655 | e70_full_sorted | COMPLETED | 0:0 | 00:09:06 | 0.0004895803062577352 | 0.01608596577691279 | 0.0004895803062577352 | 4478.9 MiB | 213.0 s |
| 2190656 | e140_full_zip | COMPLETED | 0:0 | 00:09:14 | 0.0008678698269153418 | 0.019949857544668093 | 0.0008678698269153418 | 4490.4 MiB | 214.2 s |
| 2190657 | e140_full_sorted | COMPLETED | 0:0 | 00:09:51 | 0.0008409772584284418 | 0.02021016723191978 | 0.0008409772584284418 | 4490.4 MiB | 239.9 s |

- Each job ran the README command once (first pass) and the export wrapper once (second pass). The two passes give the same MSE to the last printed digit in all six jobs, so the export hook does not change the scalar upstream prints.
- Timing per job: queue wait 4 s (2190644, 2190645), 37 s (2190654 to 2190656) and about 2 min (2190657, waiting for CPU cores). Preprocessing (dataset build and model load) about 55 s per pass. Active evaluation 3.5 to 5 min per pass. No training.
- Evidence pulled to the laptop at 21:22: `_local\evidence\runs\<name>\eval_test\` and `_local\evidence\logs\`. The local sha256 of each `pred.npz` equals `pred_npz_sha256` in its `meta.json`.
- The float64 recompute (`recomputed.json`) differs from the upstream scalar by at most 1.1e-19.

## Wave 3 (jobs 2191497 to 2191509 without 2191503), submitted 2026-11-23 21:27:21 local

Same command as wave 2, with `VENV=<environment>` added to `--export`.

Extra code identities
- `code/full2`: commit `9789b38de9ec8747dbee63a7bb9e4f809ff43a9a`, archive sha256 not recorded at deploy time (the file is `_local\deploy\full2_9789b38...tar` in the codebase). Against `code/full` it differs in `run_arm.sh` (one line, `VENV`), `make_env.sh` and three added files.
- `code/notextcl`: commit `ffca271a6ac4c667531b605315b6d85f7752a914`, archive sha256 `4bb514ff218299ba84ed106b20e4a3b028a6a7d9d00552e92e0e664587dd688b`. Patch 08b0dda on upstream: one file, 3 insertions and 3 deletions, sha256 of `git diff bd31b0c 08b0dda` is `ac2fcc48ac03c995758fe314cb5044a3f984373a3ec728f4f7fc3c3b735abb37`.
- Environment `venv_tf433`: `requirements-tf433.txt`, which is `requirements.txt` with transformers 4.33.3 and tokenizers 0.13.3. Freeze sha256 `d3d5b9ea1dfea2f1926771952e2a2bbd6dedd84941233de12732c1ec13206415`.

| job | name | MODE | ARM (tree) | LEN | ORDER | SEED | INIT | VENV | limit |
|---|---|---|---|---|---|---|---|---|---|
| 2191497 | e35_full_zip_tf433 | eval | full2 | 35 | zip | | | venv_tf433 | 00:45 |
| 2191498 | e70_full_zip_tf433 | eval | full2 | 70 | zip | | | venv_tf433 | 00:45 |
| 2191499 | e140_full_zip_tf433 | eval | full2 | 140 | zip | | | venv_tf433 | 00:45 |
| 2191500 | t35_notext_sorted_s0_stage1 | train | notext | 35 | sorted | 0 | stage1 | venv | 12:00 |
| 2191501 | t35_full_sorted_s0_stage1 | train | full | 35 | sorted | 0 | stage1 | venv | 12:00 |
| 2191502 | t35_notext_sorted_s1_stage1 | train | notext | 35 | sorted | 1 | stage1 | venv | 12:00 |
| 2191504 | t35_full_sorted_s1_stage1 | train | full | 35 | sorted | 1 | stage1 | venv | 12:00 |
| 2191505 | t35_notext_sorted_s2_stage1 | train | notext | 35 | sorted | 2 | stage1 | venv | 12:00 |
| 2191506 | t35_full_sorted_s2_stage1 | train | full | 35 | sorted | 2 | stage1 | venv | 12:00 |
| 2191507 | t35_notextcl_zip_s0_stage1 | train | notextcl | 35 | zip | 0 | stage1 | venv | 12:00 |
| 2191508 | t35_notextcl_zip_s1_stage1 | train | notextcl | 35 | zip | 1 | stage1 | venv | 12:00 |
| 2191509 | t35_notextcl_zip_s2_stage1 | train | notextcl | 35 | zip | 2 | stage1 | venv | 12:00 |

Note on the sorted-order retraining: the stage-1 MOMENT weights were trained by the authors under their own split, so under the sorted order they may have seen some of that order's test windows. The sorted rows are a sensitivity check of the pair, not a clean second estimate.

## Cancelled and replaced: 2190649 to 2191755 (2026-11-23 21:33 local)

- 2190649 (`t35_full_zip_s1_stage1`) had done 39 training steps in 29 minutes while its siblings had done about 140. `srun --jobid=2190649 --overlap nvidia-smi` showed its GTX 1080 Ti at 100 percent utilization with a graphics clock of 139 MHz, 48 C and 72 W, against about 1800 MHz, 75 C and 190 W on every other job. At that rate ten epochs would have taken about 17 hours, past the 12 hour limit, and upstream training cannot resume.
- Action: `scancel 2190649` at 21:33:47 (state CANCELLED, elapsed 00:29:57), then the same configuration resubmitted as job 2191755 under the run name `t35_full_zip_s1_stage1_r2` with `--exclude=gypsum-gpu124`. The three jobs still pending at that moment (2191507 to 2191509) were given `ExcNodeList=gypsum-gpu124` so they cannot land on that GPU.
- No score existed for the cancelled run (it had not finished its first epoch). Its log and partial run folder are kept. The replacement uses the same code tree, seed, order and initialization, so it is the same pre-declared run and not a new draw chosen after a result.
- A check of all 30 running training jobs at 21:33 found no other throttled GPU.

## Wave 3 evaluations under transformers 4.33.3: final states (read 21:45 local)

| job | name | state | exit | elapsed | README command MSE | README command MAE |
|---|---|---|---|---|---|---|
| 2191497 | e35_full_zip_tf433 | COMPLETED | 0:0 | 00:14:06 | 0.0004729724390061357 | 0.014953367893976853 |
| 2191498 | e70_full_zip_tf433 | COMPLETED | 0:0 | 00:15:52 | 0.000632598224595974 | 0.016962354784855298 |
| 2191499 | e140_full_zip_tf433 | COMPLETED | 0:0 | 00:16:41 | 0.0008678698269153418 | 0.019949857544668093 |

- Every value equals the transformers 4.43.1 run of the same checkpoint and order to the last printed digit, and the export pass agrees again. The library version does not explain the gap to the paper.
- These three jobs ran with 2 CPUs and were slower per batch than the 6 CPU evaluations (about 20 s against 9 s), on nodes that were busier by then.

## Wave 4: text-permutation diagnostic on the released checkpoints (jobs 2195188 to 2195193, 2195759 to 2195764, 2195798 to 2195803)

- Command per job: `run_arm.sh perm` from `code/full3` (commit 4bada28), which calls `export_eval.py --listdir zip --text-perm <all|type> --perm-seed <0|1|2>` on the released checkpoint of that horizon and then `recompute.py`. Environment `venv` (freeze sha256 f6a292d5...). No training. One GTX 1080 Ti, 2 CPUs, 16 GB each.
- All 18 jobs COMPLETED with exit 0:0, elapsed 4 min 53 s to 6 min 32 s each, about 1.7 GPU-hours in total. Submitted 23:05 (35 bars), 23:17 (70 bars) and 23:18 (140 bars), all ended by 23:43.
- Output: `runs/p<L>_<scheme>_zip_s<seed>/eval_test/` with `pred.npz` (now with `text_ids`, the summary file whose text each example was given), `meta.json`, `recomputed.json`. Pulled to `_local\evidence\runs\` at 23:44.
- Checks made on the exports: ids and scaled targets equal those of the factual-text run of the same horizon, every `text_ids` entry differs from its `ids` entry, the checkpoint hash in `meta.json` is the released checkpoint's.

| horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z | examples worse | forecast shift over factual MSE |
|---|---|---|---|---|---|---|---|---|
| 35 | all | 0 | 0.00047297 | 0.00049186 | +3.99% | +0.71 | 51.5% | 0.234 |
| 35 | all | 1 | 0.00047297 | 0.00047463 | +0.35% | +0.10 | 50.2% | 0.216 |
| 35 | all | 2 | 0.00047297 | 0.00047964 | +1.41% | +0.25 | 46.2% | 0.256 |
| 35 | type | 0 | 0.00047297 | 0.00044136 | -6.68% | -1.16 | 45.6% | 0.204 |
| 35 | type | 1 | 0.00047297 | 0.00049153 | +3.92% | +0.79 | 49.2% | 0.184 |
| 35 | type | 2 | 0.00047297 | 0.00046574 | -1.53% | -0.30 | 47.9% | 0.152 |
| 70 | all | 0 | 0.00063260 | 0.00066258 | +4.74% | +0.70 | 49.8% | 0.194 |
| 70 | all | 1 | 0.00063260 | 0.00062559 | -1.11% | -0.23 | 53.4% | 0.198 |
| 70 | all | 2 | 0.00063260 | 0.00067143 | +6.14% | +0.88 | 55.7% | 0.200 |
| 70 | type | 0 | 0.00063260 | 0.00067128 | +6.12% | +1.07 | 52.1% | 0.157 |
| 70 | type | 1 | 0.00063260 | 0.00063871 | +0.97% | +0.23 | 50.5% | 0.137 |
| 70 | type | 2 | 0.00063260 | 0.00065722 | +3.89% | +0.55 | 51.8% | 0.145 |
| 140 | all | 0 | 0.00086787 | 0.00090860 | +4.69% | +1.06 | 54.4% | 0.131 |
| 140 | all | 1 | 0.00086787 | 0.00091404 | +5.32% | +1.64 | 53.1% | 0.107 |
| 140 | all | 2 | 0.00086787 | 0.00091451 | +5.37% | +1.78 | 51.1% | 0.119 |
| 140 | type | 0 | 0.00086787 | 0.00091864 | +5.85% | +1.88 | 50.5% | 0.065 |
| 140 | type | 1 | 0.00086787 | 0.00094114 | +8.44% | +2.93 | 55.7% | 0.068 |
| 140 | type | 2 | 0.00086787 | 0.00093771 | +8.05% | +2.30 | 50.5% | 0.059 |

- Columns: MSE is upstream's batch-mean MSE on the 305 test examples of the zip order. "paired z" is the mean per-example difference in squared error over its standard error, treating examples as independent (events on one date are not, so it overstates). "examples worse" is the share of examples whose error rose. The last column is the mean squared change of the forecast over the factual-text MSE. Table from `eventtslm_repro/perm_table.py`.
- Label: diagnostic. It is not the published text-removed ablation.

## CPU job 2195272 `drift_mid` (weight-drift check, 23:07 to 23:10)

- Command: `venv/bin/python stage/drift.py ../shared/hf_pinned assets/derived/moment_stage1.pt <six checkpoints>` on partition `cpu`, 2 CPUs, 16 GB. COMPLETED 0:0 in 2 min 24 s. Log `logs/slurm-drift_mid-2195272.out`.

| checkpoint | GPT-2 block largest absolute change (smallest to largest block) | root mean square change | relative L2 | MOMENT equals stage-1 state |
|---|---|---|---|---|
| released Len35 | 1.146e-03 to 1.927e-03 | 2.252e-04 | 1.720e-03 | yes |
| released Len70 | 1.373e-03 to 1.905e-03 | 2.699e-04 | 2.062e-03 | yes |
| released Len140 | 1.331e-03 to 3.053e-03 | 2.720e-04 | 2.078e-03 | yes |
| `t35_notext_zip_s0_stage1` after about 6 epochs | 1.847e-03 to 2.862e-03 | 3.881e-04 | 2.964e-03 | yes |
| `t35_full_zip_s0_stage1` after about 6 epochs | 2.325e-03 to 3.954e-03 | 3.948e-04 | 3.015e-03 | yes |
| `t35_full_zip_s0_hf` after about 6 epochs | 2.574e-03 to 4.639e-03 | 4.705e-04 | 3.594e-03 | no (public weights, as intended) |

- The three retrained rows are snapshots of `lastest_model.pth` read while the run was in progress, so "about 6 epochs" is from the job's elapsed time, not from the file.

## Split-membership evaluations, 35 bars (jobs 2195468 and 2195469, 23:12 to 23:28)

- Command: `export_eval.py --listdir zip --split <train|vali>` on the released 35-bar checkpoint from `code/full3`, then `recompute.py`. COMPLETED 0:0, elapsed 12 min 50 s (train, 916 examples) and 5 min 21 s (validation, 306 examples). No test data.
- Export MSE (batch mean): train 0.000425077503143194, validation 0.00041093703741933467.

| split | event type | n | model MSE (mean over examples) | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|
| train | all | 916 | 0.00042623 | 0.00032158 | 1.325 | 2.340 |
| train | 1 claims | 632 | 0.00045527 | 0.00034091 | 1.335 | 2.380 |
| train | 2 employment | 196 | 0.00035001 | 0.00028841 | 1.214 | 1.833 |
| train | 3 GDP | 88 | 0.00038744 | 0.00025662 | 1.510 | 2.876 |
| test | all | 305 | 0.00047901 | 0.00032206 | 1.487 | 3.400 |
| test | 3 GDP | 106 | 0.00034496 | 0.00021856 | 1.578 | 4.137 |
| test | 4 FOMC | 125 | 0.00026643 | 0.00013276 | 2.007 | 4.749 |
| test | 5 CPI | 74 | 0.00103010 | 0.00079008 | 1.304 | 1.908 |
| validation | all | 306 | 0.00040101 | 0.00027995 | 1.432 | 3.340 |
| validation | 5 CPI | 120 | 0.00025627 | 0.00017347 | 1.477 | 2.938 |
| validation | 6 PPI | 186 | 0.00049440 | 0.00034865 | 1.418 | 3.565 |

- Table from `eventtslm_repro/member_table.py`.
- Resampling on the laptop (CPU, numpy, seed 0, 20,000 draws of 305 of the 1527 examples, errors under the zip-order scaler): mean 0.00043189, standard deviation 0.00006161, 2.5th, 50th and 97.5th percentiles 0.00032533, 0.00042762, 0.00056235. Share of draws at or above the paper's 0.0004886: 0.179. Share of draws in which the model beats the repeat-last-bar forecast on the same examples: 0. Share of test examples whose date also holds a train example in a random split: 0.148 on average (0.102 to 0.193 over 300 draws).

## Wave 6 short evaluations (jobs 2196511 to 2196517, submitted 23:32, ended by 00:01 on 2026-11-24)

- Command: `export_eval.py` from `code/full4` (commit bd54bbf) on the released checkpoint of the horizon, then `recompute.py`. All seven COMPLETED 0:0. Elapsed 5 min 20 s to 6 min 50 s for the 305 and 306 example sets and 13 min 40 s for the two train splits. About 1 GPU-hour in total.

Released 35-bar checkpoint on the shuffled test sets (`--seed <s> --shuffle`, reference only: the checkpoint has an unknown share of these examples in its own training set)

| run | test MSE (batch mean) | repeat-last-bar MSE, same examples | ratio | examples by event type 1 to 6 |
|---|---|---|---|---|
| e35_full_zip_shuf_s0 | 0.0004462821008587994 | 0.0003173667528743661 | 1.406 | 116, 38, 43, 24, 42, 42 |
| e35_full_zip_shuf_s1 | 0.0004848579953982998 | 0.0003450342191147844 | 1.405 | 135, 41, 34, 19, 37, 39 |
| e35_full_zip_shuf_s2 | 0.0004780769037895017 | 0.0003411406962829873 | 1.401 | 131, 37, 33, 22, 39, 43 |

Released 70 and 140 bar checkpoints on the train and validation splits of the zip order (no test data)

| horizon | split | n | model MSE (mean over examples) | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|
| 70 | train | 916 | 0.00057750 | 0.00039147 | 1.475 | 2.621 |
| 70 | test | 305 | 0.00064245 | 0.00036060 | 1.782 | 3.628 |
| 70 | validation | 306 | 0.00047390 | 0.00033047 | 1.434 | 3.274 |
| 140 | train | 915 | 0.00099214 | 0.00067210 | 1.476 | 2.145 |
| 140 | test | 305 | 0.00087934 | 0.00060348 | 1.457 | 2.681 |
| 140 | validation | 306 | 0.00086087 | 0.00058480 | 1.472 | 2.590 |

- By type at 70 bars the high test ratio comes from FOMC events (2.714). GDP is 1.400 in train and 1.547 in test. At 140 bars GDP is 1.645 in train and 1.680 in test.

Spread of each released model's score over random 20 percent draws of all examples (`member_table.py`, numpy seed 0, 20,000 draws, errors under the zip-order scaler)

| horizon | examples | released model, all examples | mean over draws | sd | 2.5th to 97.5th percentile | paper value | share of draws at or above paper | share of draws where the model beats repeat-last-bar |
|---|---|---|---|---|---|---|---|---|
| 35 | 1527 | 0.00043172 | 0.00043189 | 0.00006161 | 0.00032533 to 0.00056235 | 0.0004886 | 0.179 | 0 |
| 70 | 1527 | 0.00056971 | 0.00056896 | 0.00006868 | 0.00044638 to 0.00071179 | 0.0006478 | 0.133 | 0 |
| 140 | 1526 | 0.00094327 | 0.00094499 | 0.00011877 | 0.00073037 to 0.00119338 | 0.0010756 | 0.140 | 0 |

- All three paper values lie inside the central 95 percent of what the released checkpoints score on a random 20 percent draw, at the 82nd, 87th and 86th percentile. The 19 percent gap of the 140-bar README-split row is a property of that particular test set (0.00087934), not of the checkpoint.
- The draws use one scaler (zip order) for all examples. A real shuffled run fits its scaler on its own train rows, which the three `e35_full_zip_shuf` evaluations do, and they agree with the resampled spread.

## README protocol, 10 epochs: final states and results of the 33 retraining runs (read 02:08 on 2026-11-24)

- Jobs: wave 1 (2190646 to 2190653 without the cancelled 2190649), wave 2 (2190739 to 2190754), wave 3 (2191500 to 2191509 without 2191503), replacement 2191755. All 33 COMPLETED with exit 0:0. Queue wait, elapsed time and node of each are in `JOBS.md`.
- Each row below is one run: `train.py` with the README arguments (`--epochs 10`, batch 10, no shuffle), then `export_eval.py` on the run's `best_model.pth`, then `recompute.py`. "test MSE (export)" is upstream's batch-mean MSE recomputed from the saved per-example file. "training log test MSE at best epoch" is what `train.py` printed for the epoch whose checkpoint was kept. The two agree to all printed digits in every row.
- Evidence on the laptop: `_local/evidence/runs/<name>/eval_test/{pred.npz,meta.json,recomputed.json}` and `_local/evidence/runs/<name>/model/log.txt`, Slurm logs in `_local/evidence/logs/`. Checkpoints stay on Unity under `runs/<name>/model/`.
- Timing per run: about 3.0 to 4.2 hours of training (the "training seconds" column), about 8 minutes of final export. Peak GPU memory about 3.7 GiB.

| name | job | node | best epoch | best validation MSE | test MSE (export) | test MAE (export) | repeat-last-bar MSE | training log test MSE at best epoch | training seconds | peak GPU MiB | checkpoint sha256 (first 12) | pred.npz sha256 (first 12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t140_full_zip_s0_hf` | 2190754 | gypsum-gpu104 | 9 | 0.00723186 | 0.00886450 | 0.06843129 | 0.00059425 | 0.00886450 | 12617 | 3708 | a1a236912d26 | aa57261cba6e |
| `t140_full_zip_s0_stage1` | 2190742 | gypsum-gpu111 | 10 | 0.00573095 | 0.00708478 | 0.06084226 | 0.00059425 | 0.00708478 | 12462 | 3710 | 86aa5d3de210 | 42bd8f3bac4a |
| `t140_full_zip_s1_stage1` | 2190748 | gypsum-gpu153 | 10 | 0.00889395 | 0.01101505 | 0.07123887 | 0.00059425 | 0.01101505 | 15050 | 3710 | a922e73d33f3 | 77cfc2fe2729 |
| `t140_full_zip_s2_stage1` | 2190750 | gypsum-gpu144 | 9 | 0.00669318 | 0.00698057 | 0.06648677 | 0.00059425 | 0.00698057 | 11634 | 3710 | f96aca9293f9 | 470513d8a342 |
| `t140_notext_zip_s0_hf` | 2190753 | gypsum-gpu104 | 10 | 0.00489057 | 0.00576416 | 0.05367459 | 0.00059425 | 0.00576416 | 13727 | 3663 | 55485251c563 | 12767b3fe4a5 |
| `t140_notext_zip_s0_stage1` | 2190741 | gypsum-gpu130 | 10 | 0.00562786 | 0.00649351 | 0.05823753 | 0.00059425 | 0.00649351 | 13012 | 3664 | 652ee265cdbb | d121dc33ee14 |
| `t140_notext_zip_s1_stage1` | 2190747 | gypsum-gpu127 | 9 | 0.00574359 | 0.00635486 | 0.05381656 | 0.00059425 | 0.00635486 | 11935 | 3664 | e7b3a736f752 | 4cdb87599463 |
| `t140_notext_zip_s2_stage1` | 2190749 | gypsum-gpu144 | 9 | 0.01234690 | 0.01540142 | 0.09874312 | 0.00059425 | 0.01540142 | 12426 | 3664 | 2f0d8ff6a958 | 285b584863bb |
| `t35_full_sorted_s0_stage1` | 2191501 | gypsum-gpu152 | 10 | 0.04979646 | 0.04324772 | 0.16938865 | 0.00021718 | 0.04324772 | 11481 | 3683 | dca8177ef4b4 | e05d2543144d |
| `t35_full_sorted_s1_stage1` | 2191504 | gypsum-gpu140 | 8 | 0.01978284 | 0.01749337 | 0.10215761 | 0.00021718 | 0.01749337 | 11584 | 3683 | deda3513dcfb | b3320bd1eb34 |
| `t35_full_sorted_s2_stage1` | 2191506 | gypsum-gpu140 | 8 | 0.00728946 | 0.00637557 | 0.05687682 | 0.00021718 | 0.00637557 | 11483 | 3683 | f7e70e108144 | 277ba876500d |
| `t35_full_zip_s0_hf` | 2190653 | gypsum-gpu111 | 9 | 0.02432039 | 0.02583358 | 0.12780517 | 0.00031692 | 0.02583358 | 12099 | 3683 | 472542f32ea9 | 6b763d0f8cb3 |
| `t35_full_zip_s0_stage1` | 2190647 | gypsum-gpu121 | 10 | 0.01053878 | 0.01207578 | 0.08883115 | 0.00031692 | 0.01207578 | 12869 | 3683 | 0a68dc4b27d4 | a79e0b5d337e |
| `t35_full_zip_s1_stage1_r2` | 2191755 | gypsum-gpu104 | 9 | 0.01072631 | 0.01288838 | 0.08224811 | 0.00031692 | 0.01288838 | 11703 | 3683 | 841f9e57bb82 | d86787347bba |
| `t35_full_zip_s2_stage1` | 2190651 | gypsum-gpu132 | 10 | 0.00732988 | 0.00996180 | 0.07005644 | 0.00031692 | 0.00996180 | 11116 | 3683 | 8308dfcf45f8 | cc80d4adff84 |
| `t35_notext_sorted_s0_stage1` | 2191500 | gypsum-gpu113 | 10 | 0.01579330 | 0.01549863 | 0.09895974 | 0.00021718 | 0.01549863 | 11066 | 3638 | f504ee2bb14a | fb4ee1509341 |
| `t35_notext_sorted_s1_stage1` | 2191502 | gypsum-gpu152 | 9 | 0.01333844 | 0.01287358 | 0.07874426 | 0.00021718 | 0.01287358 | 11505 | 3638 | 24d530d89664 | 2b168d9602e9 |
| `t35_notext_sorted_s2_stage1` | 2191505 | gypsum-gpu140 | 10 | 0.00553164 | 0.00381899 | 0.04546754 | 0.00021718 | 0.00381899 | 11707 | 3638 | 59e69276f277 | d7cc6d1b0db3 |
| `t35_notext_zip_s0_hf` | 2190652 | gypsum-gpu126 | 8 | 0.00786260 | 0.00866104 | 0.07112907 | 0.00031692 | 0.00866104 | 13574 | 3636 | 6955b499bcfb | 782c505ca1e1 |
| `t35_notext_zip_s0_stage1` | 2190646 | gypsum-gpu121 | 10 | 0.00487179 | 0.00630991 | 0.05545010 | 0.00031692 | 0.00630991 | 13198 | 3638 | 50b1525f7dfb | adf6675a6340 |
| `t35_notext_zip_s1_stage1` | 2190648 | gypsum-gpu121 | 10 | 0.00845835 | 0.01066502 | 0.07620392 | 0.00031692 | 0.01066502 | 13098 | 3638 | 700c3fe791c5 | e2ee03beaf14 |
| `t35_notext_zip_s2_stage1` | 2190650 | gypsum-gpu126 | 9 | 0.00959634 | 0.01099868 | 0.07963754 | 0.00031692 | 0.01099868 | 12612 | 3638 | ac8e7dc46a3e | 6a2f4ce146e8 |
| `t35_notextcl_zip_s0_stage1` | 2191507 | gypsum-gpu132 | 8 | 0.00910588 | 0.00978367 | 0.08071896 | 0.00031692 | 0.00978367 | 12010 | 3657 | be51488759b2 | ee0ba63108fd |
| `t35_notextcl_zip_s1_stage1` | 2191508 | gypsum-gpu154 | 9 | 0.00466545 | 0.00531960 | 0.05084416 | 0.00031692 | 0.00531960 | 15395 | 3657 | 7ba49a290fa9 | aa2ff730e1f4 |
| `t35_notextcl_zip_s2_stage1` | 2191509 | gypsum-gpu154 | 8 | 0.01349175 | 0.01409741 | 0.08913221 | 0.00031692 | 0.01409741 | 15250 | 3657 | 427e9ab5ae6c | 10df61d9eb7f |
| `t70_full_zip_s0_hf` | 2190752 | gypsum-gpu149 | 9 | 0.02608012 | 0.03487527 | 0.13068534 | 0.00035484 | 0.03487527 | 11539 | 3688 | 4922101825a9 | 045fed2b1dc4 |
| `t70_full_zip_s0_stage1` | 2190740 | gypsum-gpu130 | 10 | 0.02125340 | 0.02213389 | 0.13139968 | 0.00035484 | 0.02213389 | 12053 | 3688 | fe4b3ac847da | d31b0a0b8fda |
| `t70_full_zip_s1_stage1` | 2190744 | gypsum-gpu124 | 9 | 0.01960357 | 0.02236996 | 0.12675617 | 0.00035484 | 0.02236996 | 11417 | 3688 | 86a99af46ec9 | 940a41ee8c48 |
| `t70_full_zip_s2_stage1` | 2190746 | gypsum-gpu127 | 10 | 0.00467247 | 0.00521057 | 0.05519585 | 0.00035484 | 0.00521057 | 11275 | 3688 | 5219c1aebd01 | ba0ae149ceeb |
| `t70_notext_zip_s0_hf` | 2190751 | gypsum-gpu149 | 10 | 0.00508550 | 0.00608295 | 0.05420777 | 0.00035484 | 0.00608295 | 11895 | 3641 | 8ca3bab4ace0 | c4d7164e32b7 |
| `t70_notext_zip_s0_stage1` | 2190739 | gypsum-gpu154 | 10 | 0.01182937 | 0.01390622 | 0.10252258 | 0.00035484 | 0.01390622 | 13210 | 3642 | 20965f865d01 | 5305e2351a8d |
| `t70_notext_zip_s1_stage1` | 2190743 | gypsum-gpu121 | 10 | 0.01218750 | 0.01436064 | 0.09420577 | 0.00035484 | 0.01436064 | 12819 | 3642 | 8b7e271c8b1c | b5b52faf8d67 |
| `t70_notext_zip_s2_stage1` | 2190745 | gypsum-gpu126 | 9 | 0.01026238 | 0.01270970 | 0.08641118 | 0.00035484 | 0.01270970 | 12174 | 3642 | 822d2edbb641 | 73d8c06f6d9d |

Pair table (from `eventtslm_repro/pair_table.py` at commit b50e8d9). The paired z compares the per-example squared errors of the two arms on identical examples, by example and with examples grouped by announcement date. Positive means the full model is worse.

| horizon, order, MOMENT init | seed | full retrained | text removed | full against text removed | paired z by example / by date | examples where full is better |
|---|---|---|---|---|---|---|
| 35, zip, stage 1 | 0 | 0.01207578 | 0.00630991 | +91.4% | +9.06 / +8.80 | 31.1% |
| 35, zip, stage 1 | 1 | 0.01288838 | 0.01066502 | +20.8% | +1.90 / +1.82 | 45.2% |
| 35, zip, stage 1 | 2 | 0.00996180 | 0.01099868 | -9.4% | -1.13 / -1.08 | 52.1% |
| 35, zip, public | 0 | 0.02583358 | 0.00866104 | +198.3% | +11.01 / +10.87 | 27.5% |
| 35, sorted, stage 1 | 0 | 0.04324772 | 0.01549863 | +179.0% | +9.37 / +8.87 | 27.5% |
| 35, sorted, stage 1 | 1 | 0.01749337 | 0.01287358 | +35.9% | +2.58 / +2.58 | 41.3% |
| 35, sorted, stage 1 | 2 | 0.00637557 | 0.00381899 | +66.9% | +6.04 / +5.69 | 43.3% |
| 70, zip, stage 1 | 0 | 0.02213389 | 0.01390622 | +59.2% | +10.29 / +10.03 | 39.7% |
| 70, zip, stage 1 | 1 | 0.02236996 | 0.01436064 | +55.8% | +7.67 / +7.56 | 37.4% |
| 70, zip, stage 1 | 2 | 0.00521057 | 0.01270970 | -59.0% | -8.56 / -8.01 | 67.5% |
| 70, zip, public | 0 | 0.03487527 | 0.00608295 | +473.3% | +11.98 / +11.53 | 6.2% |
| 140, zip, stage 1 | 0 | 0.00708478 | 0.00649351 | +9.1% | +1.74 / +1.73 | 52.1% |
| 140, zip, stage 1 | 1 | 0.01101505 | 0.00635486 | +73.3% | +5.14 / +5.07 | 24.9% |
| 140, zip, stage 1 | 2 | 0.00698057 | 0.01540142 | -54.7% | -6.68 / -6.33 | 74.1% |

- Table-flag variant at 35 bars (text removed, contrastive term kept), seeds 0 to 2: 0.00978367, 0.00531960, 0.01409741.
- Reference values on the same examples: repeat-last-bar 0.00031692 (35 zip), 0.00021718 (35 sorted), 0.00035484 (70), 0.00059425 (140). Released checkpoint 0.00047297, 0.00037219, 0.00063260, 0.00086787.
- Within one seed the two arms often differ by many standard errors, in either direction. The spread between seeds is the larger effect, so no ordering of the arms is supported.

## Wave 7 reference evaluations and the split rebuild (read 02:32 on 2026-11-24)

- Jobs 2202290 to 2202295 (`e70_full_zip_shuf_s0..2`, `e140_full_zip_shuf_s0..2`): `export_eval.py --seed s --shuffle` on the released 70 and 140 bar checkpoints from tree `code/full4`, then `recompute.py`. All COMPLETED 0:0. Reference only: the checkpoint has an unknown share of each shuffled test set in its own training data.
- CPU job 2202739 (`shuffled_splits`): `stage/split_ids.py` (sha256 a5b20ea48a7b69fb61560f4126c598b75901ce4098ccdabe3ef3fcd6b2a2d933, the file committed as `eventtslm_repro/split_ids.py`) with `PYTHONPATH=code/full4/eventtslm_repro`. COMPLETED 0:0 in 2 min 33 s. Output `runs/shuffled_splits.json`, sha256 6f634646771a7b2c05c572c226f1848232f6c1a41890e58216ec72d82726179f, pulled to `_local/evidence/runs/`.

| horizon | seed | released checkpoint, batch-mean MSE on the shuffled test set | train / test / validation sizes | test examples whose date is also in train | test ids of the JSON equal the export's ids |
|---|---|---|---|---|---|
| 35 | 0 | 0.00044628 | 916 / 305 / 306 | 43 | yes |
| 35 | 1 | 0.00048486 | 916 / 305 / 306 | 40 | yes |
| 35 | 2 | 0.00047808 | 916 / 305 / 306 | 52 | yes |
| 70 | 0 | 0.00062536 | 916 / 305 / 306 | 43 | yes |
| 70 | 1 | 0.00072169 | 916 / 305 / 306 | 40 | yes |
| 70 | 2 | 0.00057282 | 916 / 305 / 306 | 52 | yes |
| 140 | 0 | 0.00090060 | 915 / 305 / 306 | 46 | yes |
| 140 | 1 | 0.00124323 | 915 / 305 / 306 | 47 | yes |
| 140 | 2 | 0.00123405 | 915 / 305 / 306 | 45 | yes |

- The three splits of every seed are disjoint. The paper's Table 2 values are 0.00048860, 0.00064780 and 0.0010756.

## Wave 6 training: shuffled split at 35 bars, final states and results (jobs 2196505 to 2196510, read 03:07 on 2026-11-24)

- Command per run: `launch.py --seed s --listdir zip --moment-init assets/derived/moment_stage1.pt train.py ... --epochs 10 --shuffle`, then `export_eval.py --seed s --shuffle` on the run's `best_model.pth`, then `recompute.py`. Trees `code/full4` (bd54bbf) and `code/notext4` (ceea3dc).
- All six COMPLETED 0:0 after 3 h 8 min to 3 h 28 min. Queue wait 4 to 6 minutes.
- Check declared in A5: the export's test MSE equals the training log's test MSE at the best epoch in all six runs (last two numeric columns below).

| name | job | node | best epoch | best validation MSE | test MSE (export) | test MAE (export) | repeat-last-bar MSE | training log test MSE at best epoch | training seconds | peak GPU MiB | checkpoint sha256 (first 12) | pred.npz sha256 (first 12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t35_full_zip_s0_stage1_shuf` | 2196506 | gypsum-gpu112 | 8 | 0.00087844 | 0.00086137 | 0.02171751 | 0.00031737 | 0.00086137 | 11194 | 3683 | 203c665b84fa | a2501814309b |
| `t35_full_zip_s1_stage1_shuf` | 2196508 | gypsum-gpu152 | 10 | 0.00051253 | 0.00045417 | 0.01512849 | 0.00034503 | 0.00045417 | 11674 | 3683 | 0e63730ccbaf | 82055aa87c9a |
| `t35_full_zip_s2_stage1_shuf` | 2196510 | gypsum-gpu149 | 7 | 0.00066464 | 0.00049905 | 0.01582740 | 0.00034114 | 0.00049905 | 12028 | 3683 | f8b10a8a3d3d | b989c2811fba |
| `t35_notext_zip_s0_stage1_shuf` | 2196505 | gypsum-gpu108 | 7 | 0.00067138 | 0.00055255 | 0.01628911 | 0.00031737 | 0.00055255 | 10982 | 3638 | 346c98fe90ab | 5e36f5ab9d76 |
| `t35_notext_zip_s1_stage1_shuf` | 2196507 | gypsum-gpu112 | 9 | 0.00079521 | 0.00098505 | 0.01878360 | 0.00034503 | 0.00098505 | 11390 | 3638 | 8ed79fffc8b2 | 9ec429a1890c |
| `t35_notext_zip_s2_stage1_shuf` | 2196509 | gypsum-gpu113 | 10 | 0.00085620 | 0.00089102 | 0.01961534 | 0.00034114 | 0.00089102 | 11402 | 3638 | 2ccf810f89ad | f5ad1e5e96c9 |

Test MSE over the last four epochs (from the training logs)

| run | best epoch | test MSE at epochs 7 to 10 | lowest / highest of those | test MSE at the selected epoch |
|---|---|---|---|---|
| `t35_full_zip_s0_stage1_shuf` | 8 | 0.00085389, 0.00086137, 0.00092563, 0.00094683 | 0.00085389 / 0.00094683 | 0.00086137 |
| `t35_full_zip_s1_stage1_shuf` | 10 | 0.00052319, 0.00067892, 0.00049458, 0.00045417 | 0.00045417 / 0.00067892 | 0.00045417 |
| `t35_full_zip_s2_stage1_shuf` | 7 | 0.00049905, 0.00098806, 0.00047969, 0.00050201 | 0.00047969 / 0.00098806 | 0.00049905 |
| `t35_notext_zip_s0_stage1_shuf` | 7 | 0.00055255, 0.00074234, 0.00083851, 0.00061629 | 0.00055255 / 0.00083851 | 0.00055255 |
| `t35_notext_zip_s1_stage1_shuf` | 9 | 0.00210621, 0.00088655, 0.00098505, 0.00195065 | 0.00088655 / 0.00210621 | 0.00098505 |
| `t35_notext_zip_s2_stage1_shuf` | 10 | 0.00124275, 0.00143568, 0.00109262, 0.00089102 | 0.00089102 / 0.00143568 | 0.00089102 |

Date-overlap breakdown (A6 addition 6, `overlap_table.py`, means over examples, so the first row of each seed differs slightly from the batch-mean value above)

| horizon | seed | part | n | full, mean over examples | text removed | full vs text removed | paired z by date | examples where full is better | repeat-last-bar |
|---|---|---|---|---|---|---|---|---|---|
| 35 | 0 | all test examples | 305 | 0.00085899 | 0.00052897 | +62.4% | +3.75 | 36.1% | 0.00031528 |
| 35 | 0 | date also in train | 43 | 0.00101115 | 0.00071821 | +40.8% | +1.34 | 23.3% | 0.00040962 |
| 35 | 0 | date not in train | 262 | 0.00083402 | 0.00049791 | +67.5% | +3.50 | 38.2% | 0.00029980 |
| 35 | 1 | all test examples | 305 | 0.00043096 | 0.00092275 | -53.3% | -3.19 | 57.0% | 0.00032353 |
| 35 | 1 | date also in train | 40 | 0.00042885 | 0.00086211 | -50.3% | -1.11 | 60.0% | 0.00042487 |
| 35 | 1 | date not in train | 265 | 0.00043127 | 0.00093190 | -53.7% | -2.99 | 56.6% | 0.00030823 |
| 35 | 2 | all test examples | 305 | 0.00049923 | 0.00087956 | -43.2% | -4.35 | 56.1% | 0.00034372 |
| 35 | 2 | date also in train | 52 | 0.00047399 | 0.00087855 | -46.0% | -2.80 | 55.8% | 0.00037776 |
| 35 | 2 | date not in train | 253 | 0.00050441 | 0.00087976 | -42.7% | -3.71 | 56.1% | 0.00033672 |
| 35 | mean of 3 seeds | all test examples | | 0.00059639 | 0.00077709 | -23.3% | | | 0.00032751 |
| 35 | mean of 3 seeds | date also in train | | 0.00063800 | 0.00081962 | -22.2% | | | 0.00040409 |
| 35 | mean of 3 seeds | date not in train | | 0.00058990 | 0.00076986 | -23.4% | | | 0.00031491 |

## Wave 8: wrong-text check on our own 35-bar shuffled full checkpoints (jobs 2204206 to 2204211, read 03:14 on 2026-11-24)

- Command per job: `export_eval.py --listdir zip --checkpoint runs/t35_full_zip_s{s}_stage1_shuf/model/best_model.pth --seq-len 35 --pred-len 35 --seed s --shuffle --text-perm {all|type} --perm-seed s` from tree `code/full4`, then `recompute.py`. Wrapper `stage/unity_wrap_perm.sh`.
- All six COMPLETED 0:0 in 5 min 45 s to 5 min 57 s.
- `perm_table.py` (commit e60d7fb) asserts for every row that ids and targets equal the run's own factual export and that every example received a text other than its own.

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| retrained, shuffled split | 35 | all | 0 | 0.00086137 | 0.00077873 | -9.59% | -1.78 | 46.9% | 0.259 | 0.00055255 |
| retrained, shuffled split | 35 | all | 1 | 0.00045417 | 0.00044831 | -1.29% | -0.28 | 48.9% | 0.149 | 0.00098505 |
| retrained, shuffled split | 35 | all | 2 | 0.00049905 | 0.00052494 | +5.19% | +0.99 | 49.8% | 0.203 | 0.00089102 |
| retrained, shuffled split | 35 | type | 0 | 0.00086137 | 0.00089646 | +4.07% | +0.68 | 53.1% | 0.199 | 0.00055255 |
| retrained, shuffled split | 35 | type | 1 | 0.00045417 | 0.00048035 | +5.77% | +1.83 | 51.5% | 0.138 | 0.00098505 |
| retrained, shuffled split | 35 | type | 2 | 0.00049905 | 0.00047425 | -4.97% | -1.07 | 46.6% | 0.175 | 0.00089102 |

- Reading (fixed in A6 before the numbers): the wrong text changes the full model's error by -9.6 to +5.8 percent, never by more than 1.9 standard errors and with about half of the examples worse each time. The gap between the arms on the same examples is 44 to 56 percent. So where the full model is ahead (seeds 1 and 2) its advantage does not come from the announcement it is given.

## Wave 7 training: shuffled split at 70 and 140 bars, final states and results (jobs 2202278 to 2202289, read 05:50 on 2026-11-24)

- Command per run: as in wave 6 with `--seq_len` and `--pred_len` 70 or 140. `launch.py --seed s --listdir zip --moment-init assets/derived/moment_stage1.pt train.py ... --epochs 10 --shuffle`, then `export_eval.py --seed s --shuffle` on the run's `best_model.pth`, then `recompute.py`. Trees `code/full4` (bd54bbf) and `code/notext4` (ceea3dc).
- All twelve COMPLETED 0:0 after 3 h 1 min to 3 h 39 min. Queue wait 28 to 59 seconds. 39.80 GPU-hours allocated in all.
- Check declared in A5: the export's test MSE equals the training log's test MSE at the best epoch in all twelve runs (largest difference 0.00e+00, last two numeric columns below).
- The rebuilt split (`shuffled_splits.json`, sha256 6f634646...) gives test ids equal to the export ids of both arms in all six horizon and seed combinations (`check_splits.py`).

| name | job | node | best epoch | best validation MSE | test MSE (export) | test MAE (export) | repeat-last-bar MSE | training log test MSE at best epoch | training seconds | peak GPU MiB | checkpoint sha256 (first 12) | pred.npz sha256 (first 12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t140_full_zip_s0_stage1_shuf` | 2202285 | gypsum-gpu129 | 10 | 0.00120881 | 0.00101202 | 0.02285789 | 0.00059908 | 0.00101202 | 11005 | 3710 | 2de9b997316a | 1130a6f6407c |
| `t140_full_zip_s1_stage1_shuf` | 2202287 | gypsum-gpu130 | 9 | 0.00105010 | 0.00122476 | 0.02323379 | 0.00082642 | 0.00122476 | 11432 | 3710 | 0a1992ffd51f | ec1529564977 |
| `t140_full_zip_s2_stage1_shuf` | 2202289 | gypsum-gpu138 | 6 | 0.00227005 | 0.00277802 | 0.03983199 | 0.00075658 | 0.00277802 | 11335 | 3710 | f5e927b7505f | a46e48ec9ed0 |
| `t140_notext_zip_s0_stage1_shuf` | 2202284 | gypsum-gpu127 | 10 | 0.00134485 | 0.00125441 | 0.02278393 | 0.00059908 | 0.00125441 | 12815 | 3664 | 7684c2c97501 | e90f2a271b0a |
| `t140_notext_zip_s1_stage1_shuf` | 2202286 | gypsum-gpu130 | 9 | 0.00106783 | 0.00128362 | 0.02418646 | 0.00082642 | 0.00128362 | 11917 | 3664 | e2e886888d6b | cdf7b562c338 |
| `t140_notext_zip_s2_stage1_shuf` | 2202288 | gypsum-gpu132 | 4 | 0.00194011 | 0.00223325 | 0.03394232 | 0.00075658 | 0.00223325 | 11143 | 3664 | f7d11a6fe30d | dd408c54dbcd |
| `t70_full_zip_s0_stage1_shuf` | 2202279 | gypsum-gpu152 | 7 | 0.00173157 | 0.00186075 | 0.03262893 | 0.00037478 | 0.00186075 | 12022 | 3688 | 36bed0c6dd71 | 64aaa519388a |
| `t70_full_zip_s1_stage1_shuf` | 2202281 | gypsum-gpu117 | 10 | 0.00070348 | 0.00076645 | 0.01852444 | 0.00045403 | 0.00076645 | 11378 | 3688 | 3eef78cb7e5e | 9a1f8a175843 |
| `t70_full_zip_s2_stage1_shuf` | 2202283 | gypsum-gpu127 | 4 | 0.00118941 | 0.00125576 | 0.02575832 | 0.00040015 | 0.00125576 | 11965 | 3688 | 2eb7502f7572 | a1fcac45a968 |
| `t70_notext_zip_s0_stage1_shuf` | 2202278 | gypsum-gpu152 | 7 | 0.00072823 | 0.00056843 | 0.01739153 | 0.00037478 | 0.00056843 | 11920 | 3642 | c07961e6e954 | 9308bd7d68f3 |
| `t70_notext_zip_s1_stage1_shuf` | 2202280 | gypsum-gpu116 | 10 | 0.00078813 | 0.00076104 | 0.01974927 | 0.00045403 | 0.00076104 | 10574 | 3642 | f028f1d3cb32 | 27a99e83d3ae |
| `t70_notext_zip_s2_stage1_shuf` | 2202282 | gypsum-gpu127 | 9 | 0.00083431 | 0.00086347 | 0.02004372 | 0.00040015 | 0.00086347 | 11877 | 3642 | 263a1719c4a7 | e9f777d3f87c |

Test MSE over the last four epochs (from the training logs)

| run | best epoch | test MSE at epochs 7 to 10 | lowest / highest of those | test MSE at the selected epoch |
|---|---|---|---|---|
| `t140_full_zip_s0_stage1_shuf` | 10 | 0.00115983, 0.00113410, 0.00108391, 0.00101202 | 0.00101202 / 0.00115983 | 0.00101202 |
| `t140_full_zip_s1_stage1_shuf` | 9 | 0.00141657, 0.00145128, 0.00122476, 0.00122564 | 0.00122476 / 0.00145128 | 0.00122476 |
| `t140_full_zip_s2_stage1_shuf` | 6 | 0.00428916, 0.00468773, 0.00583909, 0.00381028 | 0.00381028 / 0.00583909 | 0.00277802 |
| `t140_notext_zip_s0_stage1_shuf` | 10 | 0.00104114, 0.00139739, 0.00145503, 0.00125441 | 0.00104114 / 0.00145503 | 0.00125441 |
| `t140_notext_zip_s1_stage1_shuf` | 9 | 0.00187330, 0.00145211, 0.00128362, 0.00137047 | 0.00128362 / 0.00187330 | 0.00128362 |
| `t140_notext_zip_s2_stage1_shuf` | 4 | 0.00392523, 0.00426126, 0.00419979, 0.00324877 | 0.00324877 / 0.00426126 | 0.00223325 |
| `t70_full_zip_s0_stage1_shuf` | 7 | 0.00186075, 0.00197181, 0.00194755, 0.00210361 | 0.00186075 / 0.00210361 | 0.00186075 |
| `t70_full_zip_s1_stage1_shuf` | 10 | 0.00088025, 0.00079062, 0.00076349, 0.00076645 | 0.00076349 / 0.00088025 | 0.00076645 |
| `t70_full_zip_s2_stage1_shuf` | 4 | 0.00318264, 0.00149918, 0.00123612, 0.00121173 | 0.00121173 / 0.00318264 | 0.00125576 |
| `t70_notext_zip_s0_stage1_shuf` | 7 | 0.00056843, 0.00064817, 0.00059699, 0.00056978 | 0.00056843 / 0.00064817 | 0.00056843 |
| `t70_notext_zip_s1_stage1_shuf` | 10 | 0.00092767, 0.00091744, 0.00090364, 0.00076104 | 0.00076104 / 0.00092767 | 0.00076104 |
| `t70_notext_zip_s2_stage1_shuf` | 9 | 0.00190000, 0.00119817, 0.00086347, 0.00093500 | 0.00086347 / 0.00190000 | 0.00086347 |

Date-overlap breakdown (A6 addition 6, `overlap_table.py`, means over examples, so the first row of each seed differs slightly from the batch-mean value above)

| horizon | seed | part | n | full, mean over examples | text removed | full vs text removed | paired z by date | examples where full is better | repeat-last-bar |
|---|---|---|---|---|---|---|---|---|---|
| 70 | 0 | all test examples | 305 | 0.00184248 | 0.00056475 | +226.2% | +8.24 | 24.3% | 0.00037413 |
| 70 | 0 | date also in train | 43 | 0.00235155 | 0.00060820 | +286.6% | +3.83 | 20.9% | 0.00044565 |
| 70 | 0 | date not in train | 262 | 0.00175893 | 0.00055761 | +215.4% | +7.31 | 24.8% | 0.00036240 |
| 70 | 1 | all test examples | 305 | 0.00070894 | 0.00071678 | -1.1% | -0.15 | 56.7% | 0.00041671 |
| 70 | 1 | date also in train | 40 | 0.00094996 | 0.00080891 | +17.4% | +0.82 | 57.5% | 0.00062589 |
| 70 | 1 | date not in train | 265 | 0.00067256 | 0.00070287 | -4.3% | -0.57 | 56.6% | 0.00038513 |
| 70 | 2 | all test examples | 305 | 0.00126252 | 0.00085896 | +47.0% | +5.13 | 31.8% | 0.00040280 |
| 70 | 2 | date also in train | 52 | 0.00124296 | 0.00103482 | +20.1% | +1.01 | 48.1% | 0.00048935 |
| 70 | 2 | date not in train | 253 | 0.00126653 | 0.00082282 | +53.9% | +5.24 | 28.5% | 0.00038501 |
| 70 | mean of 3 seeds | all test examples | | 0.00127131 | 0.00071349 | +78.2% | | | 0.00039788 |
| 70 | mean of 3 seeds | date also in train | | 0.00151482 | 0.00081731 | +85.3% | | | 0.00052030 |
| 70 | mean of 3 seeds | date not in train | | 0.00123268 | 0.00069443 | +77.5% | | | 0.00037751 |
| 140 | 0 | all test examples | 305 | 0.00101689 | 0.00126297 | -19.5% | -1.28 | 42.6% | 0.00060252 |
| 140 | 0 | date also in train | 46 | 0.00147431 | 0.00272437 | -45.9% | -1.97 | 56.5% | 0.00142879 |
| 140 | 0 | date not in train | 259 | 0.00093565 | 0.00100341 | -6.8% | -0.35 | 40.2% | 0.00045577 |
| 140 | 1 | all test examples | 305 | 0.00118918 | 0.00125180 | -5.0% | -0.89 | 50.2% | 0.00078518 |
| 140 | 1 | date also in train | 47 | 0.00177567 | 0.00148238 | +19.8% | +1.23 | 46.8% | 0.00144066 |
| 140 | 1 | date not in train | 258 | 0.00108233 | 0.00120980 | -10.5% | -1.79 | 50.8% | 0.00066577 |
| 140 | 2 | all test examples | 305 | 0.00270284 | 0.00218398 | +23.8% | +4.04 | 41.0% | 0.00075158 |
| 140 | 2 | date also in train | 45 | 0.00430740 | 0.00296921 | +45.1% | +3.64 | 31.1% | 0.00169533 |
| 140 | 2 | date not in train | 260 | 0.00242513 | 0.00204807 | +18.4% | +2.79 | 42.7% | 0.00058824 |
| 140 | mean of 3 seeds | all test examples | | 0.00163630 | 0.00156625 | +4.5% | | | 0.00071309 |
| 140 | mean of 3 seeds | date also in train | | 0.00251913 | 0.00239199 | +5.3% | | | 0.00152159 |
| 140 | mean of 3 seeds | date not in train | | 0.00148104 | 0.00142043 | +4.3% | | | 0.00056993 |

## Wave 9: wrong-text check on our own 70 and 140 bar shuffled full checkpoints (jobs 2207521 to 2207532, read 05:57 on 2026-11-24)

- Command per job: `export_eval.py --listdir zip --checkpoint runs/t{L}_full_zip_s{s}_stage1_shuf/model/best_model.pth --seq-len L --pred-len L --seed s --shuffle --text-perm {all|type} --perm-seed s` from tree `code/full4`, then `recompute.py`. Wrapper `stage/unity_wrap_perm.sh`.
- Submitted at 05:49, before the scores of the 70 and 140 bar pairs were read. All twelve COMPLETED 0:0 in 5 min 11 s to 6 min 32 s. Queue wait 29 to 60 seconds. 1.16 GPU-hours allocated in all.
- `perm_table.py` (commit e60d7fb) asserts for every row that ids and targets equal the run's own factual export and that every example received a text other than its own.

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| retrained, shuffled split | 70 | all | 0 | 0.00186075 | 0.00196196 | +5.44% | +1.04 | 46.9% | 0.126 | 0.00056843 |
| retrained, shuffled split | 70 | all | 1 | 0.00076645 | 0.00075086 | -2.03% | -0.46 | 49.8% | 0.092 | 0.00076104 |
| retrained, shuffled split | 70 | all | 2 | 0.00125576 | 0.00131564 | +4.77% | +1.11 | 53.8% | 0.164 | 0.00086347 |
| retrained, shuffled split | 70 | type | 0 | 0.00186075 | 0.00181455 | -2.48% | -0.65 | 46.6% | 0.105 | 0.00056843 |
| retrained, shuffled split | 70 | type | 1 | 0.00076645 | 0.00073589 | -3.99% | -0.96 | 46.2% | 0.076 | 0.00076104 |
| retrained, shuffled split | 70 | type | 2 | 0.00125576 | 0.00125346 | -0.18% | -0.00 | 47.9% | 0.103 | 0.00086347 |
| retrained, shuffled split | 140 | all | 0 | 0.00101202 | 0.00099479 | -1.70% | -0.67 | 50.5% | 0.077 | 0.00125441 |
| retrained, shuffled split | 140 | all | 1 | 0.00122476 | 0.00127054 | +3.74% | +1.46 | 53.8% | 0.049 | 0.00128362 |
| retrained, shuffled split | 140 | all | 2 | 0.00277802 | 0.00279970 | +0.78% | +0.64 | 48.9% | 0.023 | 0.00223325 |
| retrained, shuffled split | 140 | type | 0 | 0.00101202 | 0.00097912 | -3.25% | -1.63 | 51.1% | 0.051 | 0.00125441 |
| retrained, shuffled split | 140 | type | 1 | 0.00122476 | 0.00123481 | +0.82% | +0.25 | 53.1% | 0.035 | 0.00128362 |
| retrained, shuffled split | 140 | type | 2 | 0.00277802 | 0.00278569 | +0.28% | +0.08 | 44.9% | 0.016 | 0.00223325 |

## Wave 10: own-split exports of retrained checkpoints, SPEC A7 addition 8 (jobs 2207949 to 2207972, read 06:39 on 2026-11-24)

- Command per job: `export_eval.py --listdir zip --checkpoint runs/<source run>/model/best_model.pth --seq-len L --pred-len L --split {train|vali}`, with `--seed s --shuffle` for the shuffled checkpoints, then `recompute.py`. Tree `code/full4` for full checkpoints and `code/notext4` for text-removed ones. Wrapper `stage/unity_wrap_split.sh`.
- Run names: `r35_{full|notext}_train_zip_s{s}` is the README-protocol checkpoint of that arm and seed on the README train split. `s{L}_full_{train|vali}_zip_shuf_s{s}` is the shuffled full checkpoint of that horizon and seed on its own train or validation split.
- All 24 logs end with their `END` line and all 24 exports are on the laptop. Queue wait 8 to 71 seconds. A train export takes 11 to 14 minutes of evaluation, a validation export 4 to 5. Final Slurm states are filled into `JOBS.md` by `jobs_state.py` once accounting has caught up.
- Table tool: `eventtslm_repro/own_split_table.py` (commit 9e3d971). It asserts that the three exports of a shuffled checkpoint cover every example of the README split exactly once.

### README-protocol checkpoints on their own train and test splits, 35 bars
| arm | seed | split | events | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|---|---|
| full | 0 | train | all | 916 | 0.01157691 | 0.00032158 | 36.000 | 47.094 |
| full | 0 | train | GDP | 88 | 0.01278100 | 0.00025662 | 49.806 | 35.829 |
| full | 0 | test | all | 305 | 0.01225048 | 0.00032206 | 38.038 | 126.966 |
| full | 0 | test | GDP | 106 | 0.01079347 | 0.00021856 | 49.384 | 163.003 |
| full | 1 | train | all | 916 | 0.01404612 | 0.00032158 | 43.678 | 49.442 |
| full | 1 | train | GDP | 88 | 0.01843148 | 0.00025662 | 71.825 | 53.175 |
| full | 1 | test | all | 305 | 0.01290550 | 0.00032206 | 40.072 | 74.588 |
| full | 1 | test | GDP | 106 | 0.00781777 | 0.00021856 | 35.769 | 49.772 |
| full | 2 | train | all | 916 | 0.01333009 | 0.00032158 | 41.452 | 48.146 |
| full | 2 | train | GDP | 88 | 0.01841281 | 0.00025662 | 71.752 | 59.202 |
| full | 2 | test | all | 305 | 0.01000217 | 0.00032206 | 31.057 | 62.459 |
| full | 2 | test | GDP | 106 | 0.00317003 | 0.00021856 | 14.504 | 49.139 |
| notext | 0 | train | all | 916 | 0.00771014 | 0.00032158 | 23.976 | 35.130 |
| notext | 0 | train | GDP | 88 | 0.01052538 | 0.00025662 | 41.016 | 43.341 |
| notext | 0 | test | all | 305 | 0.00634318 | 0.00032206 | 19.696 | 48.979 |
| notext | 0 | test | GDP | 106 | 0.00264648 | 0.00021856 | 12.109 | 31.668 |
| notext | 1 | train | all | 916 | 0.01258836 | 0.00032158 | 39.145 | 59.948 |
| notext | 1 | train | GDP | 88 | 0.01588455 | 0.00025662 | 61.900 | 119.083 |
| notext | 1 | test | all | 305 | 0.01072409 | 0.00032206 | 33.298 | 64.756 |
| notext | 1 | test | GDP | 106 | 0.00599008 | 0.00021856 | 27.407 | 40.227 |
| notext | 2 | train | all | 916 | 0.01161013 | 0.00032158 | 36.103 | 47.611 |
| notext | 2 | train | GDP | 88 | 0.01252534 | 0.00025662 | 48.810 | 63.106 |
| notext | 2 | test | all | 305 | 0.01114128 | 0.00032206 | 34.594 | 88.676 |
| notext | 2 | test | GDP | 106 | 0.00828122 | 0.00021856 | 37.890 | 96.101 |

### Shuffled-split full checkpoints on their own splits
| horizon | seed | own split | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|---|
| 35 | 0 | train | 916 | 0.00075520 | 0.00034088 | 2.215 | 5.013 |
| 35 | 0 | test | 305 | 0.00085899 | 0.00031528 | 2.725 | 5.036 |
| 35 | 0 | validation | 306 | 0.00087686 | 0.00038676 | 2.267 | 4.388 |
| 35 | 1 | train | 916 | 0.00046560 | 0.00036259 | 1.284 | 2.025 |
| 35 | 1 | test | 305 | 0.00043096 | 0.00032353 | 1.332 | 2.055 |
| 35 | 1 | validation | 306 | 0.00051628 | 0.00036218 | 1.425 | 2.531 |
| 35 | 2 | train | 916 | 0.00053381 | 0.00031249 | 1.708 | 2.742 |
| 35 | 2 | test | 305 | 0.00049923 | 0.00034372 | 1.452 | 3.034 |
| 35 | 2 | validation | 306 | 0.00067223 | 0.00045236 | 1.486 | 3.009 |
| 70 | 0 | train | 916 | 0.00170711 | 0.00040899 | 4.174 | 8.384 |
| 70 | 0 | test | 305 | 0.00184248 | 0.00037413 | 4.925 | 10.376 |
| 70 | 0 | validation | 306 | 0.00174466 | 0.00045285 | 3.853 | 8.746 |
| 70 | 1 | train | 916 | 0.00064448 | 0.00042333 | 1.522 | 2.678 |
| 70 | 1 | test | 305 | 0.00070894 | 0.00041671 | 1.701 | 2.580 |
| 70 | 1 | validation | 306 | 0.00070357 | 0.00042509 | 1.655 | 3.014 |
| 70 | 2 | train | 916 | 0.00113331 | 0.00037136 | 3.052 | 6.502 |
| 70 | 2 | test | 305 | 0.00126252 | 0.00040280 | 3.134 | 6.474 |
| 70 | 2 | validation | 306 | 0.00119972 | 0.00054756 | 2.191 | 6.338 |
| 140 | 0 | train | 915 | 0.00113384 | 0.00070754 | 1.602 | 2.463 |
| 140 | 0 | test | 305 | 0.00101689 | 0.00060252 | 1.688 | 2.648 |
| 140 | 0 | validation | 306 | 0.00120994 | 0.00079391 | 1.524 | 2.385 |
| 140 | 1 | train | 915 | 0.00101475 | 0.00070981 | 1.430 | 2.454 |
| 140 | 1 | test | 305 | 0.00118918 | 0.00078518 | 1.515 | 2.336 |
| 140 | 1 | validation | 306 | 0.00105467 | 0.00065292 | 1.615 | 2.583 |
| 140 | 2 | train | 915 | 0.00230380 | 0.00073076 | 3.153 | 7.701 |
| 140 | 2 | test | 305 | 0.00270284 | 0.00075158 | 3.596 | 8.053 |
| 140 | 2 | validation | 306 | 0.00229037 | 0.00065245 | 3.510 | 8.703 |

### The same examples regrouped by the README split, beside the released checkpoint
| horizon | model | events | README train n | README test n | median ratio, README train | median ratio, README test | test over train | ratio of means, README train | ratio of means, README test |
|---|---|---|---|---|---|---|---|---|---|
| 35 | released | all | 916 | 305 | 2.340 | 3.400 | 1.453 | 1.325 | 1.487 |
| 35 | released | GDP | 88 | 106 | 2.876 | 4.137 | 1.439 | 1.510 | 1.578 |
| 35 | shuffled, seed 0 | all | 916 | 305 | 4.156 | 6.795 | 1.635 | 2.283 | 2.297 |
| 35 | shuffled, seed 0 | GDP | 88 | 106 | 4.337 | 9.108 | 2.100 | 3.255 | 2.711 |
| 35 | shuffled, seed 1 | all | 916 | 305 | 1.908 | 2.636 | 1.382 | 1.331 | 1.398 |
| 35 | shuffled, seed 1 | GDP | 88 | 106 | 1.770 | 2.755 | 1.557 | 1.388 | 1.213 |
| 35 | shuffled, seed 2 | all | 916 | 305 | 2.693 | 3.094 | 1.149 | 1.625 | 1.564 |
| 35 | shuffled, seed 2 | GDP | 88 | 106 | 2.534 | 3.865 | 1.525 | 1.592 | 1.737 |
| 70 | released | all | 916 | 305 | 2.621 | 3.628 | 1.384 | 1.475 | 1.782 |
| 70 | released | GDP | 88 | 106 | 3.518 | 4.208 | 1.196 | 1.400 | 1.547 |
| 70 | shuffled, seed 0 | all | 916 | 305 | 7.379 | 12.140 | 1.645 | 4.040 | 4.530 |
| 70 | shuffled, seed 0 | GDP | 88 | 106 | 9.008 | 14.634 | 1.625 | 5.614 | 6.132 |
| 70 | shuffled, seed 1 | all | 916 | 305 | 2.525 | 3.406 | 1.349 | 1.586 | 1.627 |
| 70 | shuffled, seed 1 | GDP | 88 | 106 | 1.886 | 2.963 | 1.571 | 1.487 | 1.208 |
| 70 | shuffled, seed 2 | all | 916 | 305 | 4.735 | 10.105 | 2.134 | 2.708 | 2.781 |
| 70 | shuffled, seed 2 | GDP | 88 | 106 | 4.376 | 14.216 | 3.248 | 2.820 | 3.631 |
| 140 | released | all | 915 | 305 | 2.145 | 2.681 | 1.250 | 1.476 | 1.457 |
| 140 | released | GDP | 88 | 106 | 1.708 | 3.103 | 1.817 | 1.645 | 1.680 |
| 140 | shuffled, seed 0 | all | 915 | 305 | 2.053 | 3.139 | 1.529 | 1.492 | 1.737 |
| 140 | shuffled, seed 0 | GDP | 88 | 106 | 1.778 | 5.022 | 2.824 | 1.394 | 2.342 |
| 140 | shuffled, seed 1 | all | 915 | 305 | 2.170 | 2.666 | 1.229 | 1.447 | 1.637 |
| 140 | shuffled, seed 1 | GDP | 88 | 106 | 2.351 | 3.388 | 1.441 | 1.833 | 1.706 |
| 140 | shuffled, seed 2 | all | 915 | 305 | 8.413 | 8.202 | 0.975 | 3.500 | 3.296 |
| 140 | shuffled, seed 2 | GDP | 88 | 106 | 5.989 | 6.902 | 1.152 | 4.752 | 3.248 |

## Wave 5 training: 30-epoch extension at 35 bars, final states and results (jobs 2199176 to 2199181, read 12:00 on 2026-11-24)

- Declared in SPEC A4 (addition 1) with a trigger on validation only. Command per run: the primary 35-bar command with `--epochs 30`. `launch.py --seed s --listdir zip --moment-init assets/derived/moment_stage1.pt train.py ... --epochs 30`, then `export_eval.py` on the run's `best_model.pth`, then `recompute.py`. Trees `code/full3` (4bada28) and `code/notext3` (5f74f68).
- All six COMPLETED 0:0 after 9 h 31 min to 11 h 5 min. Queue wait 5 seconds. 62.89 GPU-hours allocated in all.
- The export's test MSE equals the training log's test MSE at the selected epoch in all six runs (largest difference 0.00e+00).
- Epochs 1 to 10 of every run print the same validation and test MSE as the 10-epoch run of the same arm and seed, to the last digit (`e30_check.py` in the session scratchpad, against `summary.json`).

| name | job | node | best epoch | best validation MSE | test MSE (export) | test MAE (export) | repeat-last-bar MSE | training log test MSE at best epoch | training seconds | peak GPU MiB | checkpoint sha256 (first 12) | pred.npz sha256 (first 12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t35_full_zip_s0_stage1_e30` | 2199177 | gypsum-gpu149 | 30 | 0.00085468 | 0.00092737 | 0.02186551 | 0.00031692 | 0.00092737 | 36841 | 3683 | 54d7134a2e92 | ca6242300c50 |
| `t35_full_zip_s1_stage1_e30` | 2199179 | gypsum-gpu149 | 26 | 0.00071375 | 0.00078245 | 0.01921440 | 0.00031692 | 0.00078245 | 36552 | 3683 | 320f33efc971 | 9508db9c5693 |
| `t35_full_zip_s2_stage1_e30` | 2199181 | gypsum-gpu152 | 30 | 0.00056087 | 0.00068753 | 0.01863175 | 0.00031692 | 0.00068753 | 33968 | 3683 | 498ee9cb9354 | c2b7671f70b4 |
| `t35_notext_zip_s0_stage1_e30` | 2199176 | gypsum-gpu149 | 28 | 0.00065897 | 0.00065604 | 0.01628690 | 0.00031692 | 0.00065604 | 39581 | 3638 | c0371b0fabd8 | 68e0d85b5e63 |
| `t35_notext_zip_s1_stage1_e30` | 2199178 | gypsum-gpu149 | 30 | 0.00074302 | 0.00081547 | 0.01844733 | 0.00031692 | 0.00081547 | 38632 | 3638 | b8316f8fecde | f8e37c9158fb |
| `t35_notext_zip_s2_stage1_e30` | 2199180 | gypsum-gpu149 | 30 | 0.00079478 | 0.00076522 | 0.01789215 | 0.00031692 | 0.00076522 | 38722 | 3638 | e5f126e2fe07 | 9f85da7ac9f2 |

Validation and test MSE along training (from the training logs)

| run | selected epoch | epoch 1 | epoch 5 | epoch 10 | epoch 15 | epoch 20 | epoch 25 | epoch 26 | epoch 27 | epoch 28 | epoch 29 | epoch 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t35_full_zip_s0_stage1_e30` test | 30 | 0.814096 | 0.150495 | 0.012076 | 0.006342 | 0.002391 | 0.001043 | 0.001034 | 0.000988 | 0.000972 | 0.000942 | 0.000927 |
| `t35_full_zip_s0_stage1_e30` validation | 30 | 0.652108 | 0.119447 | 0.010539 | 0.004935 | 0.001915 | 0.000963 | 0.000953 | 0.000934 | 0.000906 | 0.000872 | 0.000855 |
| `t35_full_zip_s1_stage1_e30` test | 26 | 0.807041 | 0.137289 | 0.017371 | 0.030267 | 0.004810 | 0.000846 | 0.000782 | 0.000759 | 0.000764 | 0.000795 | 0.000853 |
| `t35_full_zip_s1_stage1_e30` validation | 26 | 0.647859 | 0.143587 | 0.013649 | 0.033336 | 0.004790 | 0.000780 | 0.000714 | 0.000731 | 0.000743 | 0.000795 | 0.000866 |
| `t35_full_zip_s2_stage1_e30` test | 30 | 0.813896 | 0.191521 | 0.009962 | 0.010664 | 0.004538 | 0.000822 | 0.000796 | 0.000688 | 0.000657 | 0.000667 | 0.000688 |
| `t35_full_zip_s2_stage1_e30` validation | 30 | 0.652329 | 0.169010 | 0.007330 | 0.010303 | 0.005129 | 0.000892 | 0.000830 | 0.000635 | 0.000623 | 0.000566 | 0.000561 |
| `t35_notext_zip_s0_stage1_e30` test | 28 | 0.699864 | 0.042640 | 0.006310 | 0.003271 | 0.002110 | 0.000837 | 0.000745 | 0.000678 | 0.000656 | 0.000662 | 0.000657 |
| `t35_notext_zip_s0_stage1_e30` validation | 28 | 0.543615 | 0.037141 | 0.004872 | 0.002864 | 0.002037 | 0.000891 | 0.000782 | 0.000683 | 0.000659 | 0.000665 | 0.000661 |
| `t35_notext_zip_s1_stage1_e30` test | 30 | 0.629128 | 0.021555 | 0.010665 | 0.004610 | 0.001746 | 0.001013 | 0.001001 | 0.000899 | 0.000883 | 0.000830 | 0.000815 |
| `t35_notext_zip_s1_stage1_e30` validation | 30 | 0.480301 | 0.019967 | 0.008458 | 0.004277 | 0.001639 | 0.000941 | 0.000920 | 0.000832 | 0.000806 | 0.000764 | 0.000743 |
| `t35_notext_zip_s2_stage1_e30` test | 30 | 0.642291 | 0.022882 | 0.015131 | 0.002513 | 0.001742 | 0.000860 | 0.000852 | 0.000814 | 0.000797 | 0.000782 | 0.000765 |
| `t35_notext_zip_s2_stage1_e30` validation | 30 | 0.523116 | 0.018576 | 0.013580 | 0.002370 | 0.001525 | 0.000903 | 0.000884 | 0.000851 | 0.000829 | 0.000813 | 0.000795 |

- The test MSE first falls below 0.001 at epoch 27, 23, 25 (full, seeds 0 to 2) and 23, 27, 23 (text removed). It is still above 5 times repeat-last-bar at epoch 20 or 22 in every run. Under StepLR (factor 0.8 every 2 epochs) the learning rate at epoch 23 is 8.6 percent of its starting value.
- Within one run the test MSE over epochs 26 to 30 spans 0.000927 to 0.001034 (full, seed 0), 0.000759 to 0.000853 (full, seed 1), 0.000657 to 0.000796 (full, seed 2), 0.000656 to 0.000745 (text removed, seed 0), 0.000815 to 0.001001 (text removed, seed 1) and 0.000765 to 0.000852 (text removed, seed 2).

Pair table (`pair_table.py`, block "35 bars, zip order, MOMENT init stage1, 30 epochs")

paper: text removed 0.00074, full 0.0004886
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00092737 | 0.00065604 | not run | +41.4% | +3.57 / +3.53 | 23.3% | 30 / 28 | 0.000855 / 0.000659 | 0.00031692 | 0.00047297 | -27.9% | -2.32 / -2.31 | 52.5% |
| 1 | 0.00078245 | 0.00081547 | not run | -4.0% | -0.31 / -0.31 | 38.7% | 26 / 30 | 0.000714 / 0.000743 | 0.00031692 | 0.00047297 | -42.0% | -3.10 / -3.10 | 62.6% |
| 2 | 0.00068753 | 0.00076522 | not run | -10.2% | -1.18 / -1.18 | 37.0% | 30 / 30 | 0.000561 / 0.000795 | 0.00031692 | 0.00047297 | -38.2% | -4.48 / -4.47 | 52.8% |
| mean | 0.00079912 | 0.00074558 | not run | +7.2% over seeds [0, 1, 2] | | | | 0.000710 / 0.000732 | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

## Wave 11 evaluations: checks on the 35-bar 30-epoch checkpoints, SPEC A8 (jobs 2218925 to 2218938 without 2218935, read 12:30 on 2026-11-24)

- All declared in SPEC A8 at 12:05 and submitted at 12:06. No training. Trees `code/full4` (bd54bbf) and `code/notext4` (ceea3dc) for the exports, as in wave 10.
- Twelve GPU jobs: six exports on the README train split (`stage/unity_wrap_split.sh`, `export_eval.py --split train`) and six on the README test split with permuted texts (`stage/unity_wrap_perm2.sh`, `export_eval.py --text-perm all|type --perm-seed s`). Every log ends with its END line and every export's checkpoint sha256 equals the one in the 30-epoch run's own export. The six train exports shared one node and took about 21 minutes each, the permutation exports 5 to 7 minutes.
- One CPU job, 2218938 `drift_final`: `stage/drift.py` on 19 checkpoints, COMPLETED 0:0 in 2 min 46 s. No forecast.

Addition 11, own-train export (`own_split_table.py`, rows with epochs 30. Ratio of means and median ratio are to the repeat-last-bar forecast, plain means over examples)

| epochs | arm | seed | split | events | n | model MSE | repeat-last-bar MSE | ratio of means | median per-example ratio |
|---|---|---|---|---|---|---|---|---|---|
| 30 | full | 0 | train | all | 916 | 0.00102277 | 0.00032158 | 3.180 | 4.509 |
| 30 | full | 0 | train | GDP | 88 | 0.00102138 | 0.00025662 | 3.980 | 2.451 |
| 30 | full | 0 | test | all | 305 | 0.00094078 | 0.00032206 | 2.921 | 7.932 |
| 30 | full | 0 | test | GDP | 106 | 0.00078769 | 0.00021856 | 3.604 | 12.013 |
| 30 | full | 1 | train | all | 916 | 0.00094563 | 0.00032158 | 2.941 | 3.443 |
| 30 | full | 1 | train | GDP | 88 | 0.00103256 | 0.00025662 | 4.024 | 2.698 |
| 30 | full | 1 | test | all | 305 | 0.00079403 | 0.00032206 | 2.465 | 7.010 |
| 30 | full | 1 | test | GDP | 106 | 0.00052999 | 0.00021856 | 2.425 | 9.002 |
| 30 | full | 2 | train | all | 916 | 0.00087008 | 0.00032158 | 2.706 | 5.451 |
| 30 | full | 2 | train | GDP | 88 | 0.00086819 | 0.00025662 | 3.383 | 6.174 |
| 30 | full | 2 | test | all | 305 | 0.00069785 | 0.00032206 | 2.167 | 6.319 |
| 30 | full | 2 | test | GDP | 106 | 0.00049916 | 0.00021856 | 2.284 | 9.872 |
| 30 | notext | 0 | train | all | 916 | 0.00070661 | 0.00032158 | 2.197 | 2.240 |
| 30 | notext | 0 | train | GDP | 88 | 0.00069879 | 0.00025662 | 2.723 | 1.862 |
| 30 | notext | 0 | test | all | 305 | 0.00066644 | 0.00032206 | 2.069 | 4.077 |
| 30 | notext | 0 | test | GDP | 106 | 0.00056454 | 0.00021856 | 2.583 | 5.111 |
| 30 | notext | 1 | train | all | 916 | 0.00080795 | 0.00032158 | 2.512 | 3.361 |
| 30 | notext | 1 | train | GDP | 88 | 0.00075261 | 0.00025662 | 2.933 | 3.054 |
| 30 | notext | 1 | test | all | 305 | 0.00082705 | 0.00032206 | 2.568 | 5.589 |
| 30 | notext | 1 | test | GDP | 106 | 0.00095417 | 0.00021856 | 4.366 | 7.287 |
| 30 | notext | 2 | train | all | 916 | 0.00057084 | 0.00032158 | 1.775 | 1.920 |
| 30 | notext | 2 | train | GDP | 88 | 0.00045726 | 0.00025662 | 1.782 | 1.397 |
| 30 | notext | 2 | test | all | 305 | 0.00077757 | 0.00032206 | 2.414 | 3.300 |
| 30 | notext | 2 | test | GDP | 106 | 0.00080579 | 0.00021856 | 3.687 | 6.719 |

- Ratio of means on train: 3.18, 2.94, 2.71 (full) and 2.20, 2.51, 1.78 (text removed), seeds 0 to 2. On test: 2.92, 2.47, 2.17 and 2.07, 2.57, 2.41. The 10-epoch checkpoints stood at 24 to 44 on train. The released checkpoint stands at 1.33 on train and 1.49 on test.
- Reading by the rule fixed in A8: every 30-epoch run is below 5 on train, so "the README command does not fit its own training data" holds for 10 epochs only, and the unseeded-shuffle hypothesis is one of two candidate explanations of the released weights.

Addition 10, wrong-text check (`perm_table.py`)

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z by example / by date | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| retrained, README split, 30 epochs | 35 | all | 0 | 0.00092737 | 0.00094473 | +1.87% | +0.73 / +0.73 | 50.2% | 0.075 | 0.00065604 |
| retrained, README split, 30 epochs | 35 | all | 1 | 0.00078245 | 0.00079068 | +1.05% | +0.42 / +0.42 | 48.2% | 0.073 | 0.00081547 |
| retrained, README split, 30 epochs | 35 | all | 2 | 0.00068753 | 0.00071143 | +3.48% | +0.85 / +0.86 | 55.7% | 0.141 | 0.00076522 |
| retrained, README split, 30 epochs | 35 | type | 0 | 0.00092737 | 0.00091932 | -0.87% | -0.45 / -0.45 | 51.8% | 0.050 | 0.00065604 |
| retrained, README split, 30 epochs | 35 | type | 1 | 0.00078245 | 0.00077492 | -0.96% | -0.43 / -0.43 | 43.9% | 0.057 | 0.00081547 |
| retrained, README split, 30 epochs | 35 | type | 2 | 0.00068753 | 0.00067632 | -1.63% | -0.39 / -0.39 | 48.2% | 0.089 | 0.00076522 |

- Change in MSE -1.63 to +3.48 percent, paired z by date between -0.45 and +0.86, 43.9 to 55.7 percent of the examples worse. Positive in the three across-type permutations and negative in the three within-type ones, all within one standard error.
- Reading by A8: neither permutation moves the error by more than two standard errors, so the fitted 30-epoch model does not depend on which announcement it reads.

Weight-drift check on final checkpoints at 35 bars (SPEC A4 addition 3, log `logs/slurm-drift_final-2218938.out`)

| checkpoint | GPT-2 block largest absolute change (smallest to largest block) | root mean square change | relative L2 | MOMENT equals stage-1 state |
|---|---|---|---|---|
| `released CAMEF_SP500_Len35` | 1.146e-03 to 1.927e-03 | 2.252e-04 | 1.720e-03 | True |
| `t35_full_zip_s0_stage1_e30` | 2.517e-03 to 4.139e-03 | 4.798e-04 | 3.665e-03 | True |
| `t35_full_zip_s1_stage1_e30` | 2.493e-03 to 3.168e-03 | 3.989e-04 | 3.047e-03 | True |
| `t35_full_zip_s2_stage1_e30` | 2.392e-03 to 3.258e-03 | 4.735e-04 | 3.616e-03 | True |
| `t35_notext_zip_s0_stage1_e30` | 2.623e-03 to 3.477e-03 | 4.317e-04 | 3.297e-03 | True |
| `t35_notext_zip_s1_stage1_e30` | 2.302e-03 to 3.363e-03 | 4.233e-04 | 3.233e-03 | True |
| `t35_notext_zip_s2_stage1_e30` | 2.296e-03 to 3.803e-03 | 4.542e-04 | 3.469e-03 | True |
| `t35_full_zip_s0_stage1` | 2.389e-03 to 4.075e-03 | 4.472e-04 | 3.416e-03 | True |
| `t35_full_zip_s1_stage1_r2` | 2.139e-03 to 2.857e-03 | 3.824e-04 | 2.920e-03 | True |
| `t35_full_zip_s2_stage1` | 2.334e-03 to 3.127e-03 | 4.632e-04 | 3.538e-03 | True |
| `t35_notext_zip_s0_stage1` | 2.275e-03 to 3.226e-03 | 4.139e-04 | 3.161e-03 | True |
| `t35_notext_zip_s1_stage1` | 2.023e-03 to 3.067e-03 | 4.057e-04 | 3.099e-03 | True |
| `t35_notext_zip_s2_stage1` | 2.136e-03 to 3.149e-03 | 4.298e-04 | 3.283e-03 | True |
| `t35_full_zip_s0_stage1_shuf` | 1.633e-03 to 4.067e-03 | 3.406e-04 | 2.601e-03 | True |
| `t35_full_zip_s1_stage1_shuf` | 1.331e-03 to 1.952e-03 | 2.350e-04 | 1.795e-03 | True |
| `t35_full_zip_s2_stage1_shuf` | 1.295e-03 to 1.878e-03 | 2.467e-04 | 1.885e-03 | True |
| `t35_notext_zip_s0_stage1_shuf` | 1.776e-03 to 3.349e-03 | 3.176e-04 | 2.426e-03 | True |
| `t35_notext_zip_s1_stage1_shuf` | 1.738e-03 to 3.757e-03 | 3.380e-04 | 2.581e-03 | True |
| `t35_notext_zip_s2_stage1_shuf` | 1.762e-03 to 3.263e-03 | 3.236e-04 | 2.471e-03 | True |

- Root mean square change of the GPT-2 blocks from the public weights: released 2.25e-4. Shuffled 10-epoch runs 2.35e-4 to 3.41e-4 (full 3.41e-4, 2.35e-4, 2.47e-4 and text removed 3.18e-4, 3.38e-4, 3.24e-4). README 10-epoch runs 3.82e-4 to 4.63e-4. README 30-epoch runs 3.99e-4 to 4.80e-4, each farther out than the 10-epoch run of the same arm and seed.
- Every checkpoint carries the stage-1 MOMENT state unchanged.

## Wave 11 training: 30-epoch extension at 70 and 140 bars, final states and results (jobs 2218913 to 2218924, read 22:57 on 2026-11-24)

- Declared in SPEC A8 (addition 9) before submission. Command per run: the primary command of that horizon with `--epochs 30`. `launch.py --seed s --listdir zip --moment-init assets/derived/moment_stage1.pt train.py ... --epochs 30`, then `export_eval.py` on the run's `best_model.pth`, then `recompute.py`. Trees `code/full3` (4bada28) and `code/notext3` (5f74f68), the ones that trained the 35-bar extension.
- All twelve COMPLETED 0:0 after 9 h 3 min to 10 h 41 min. Queue wait 16 to 48 seconds. 120.24 GPU-hours allocated in all.
- The export's test MSE equals the training log's test MSE at the selected epoch in all twelve runs (largest difference 0.00e+00).
- Epochs 1 to 10 of every run print the same validation and test MSE as the 10-epoch run of the same horizon, arm and seed, to the last digit (`final_rows.py` in the session scratchpad, against `summary.json`).
- No test score of these runs was read before all twelve had ended. While they ran, the lead read only training-loss lines and epoch counters (19:34).

| name | job | node | best epoch | best validation MSE | test MSE (export) | test MAE (export) | repeat-last-bar MSE | training log test MSE at best epoch | training seconds | peak GPU MiB | checkpoint sha256 (first 12) | pred.npz sha256 (first 12) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t140_full_zip_s0_stage1_e30` | 2218920 | gypsum-gpu132 | 30 | 0.00120678 | 0.00130126 | 0.02517501 | 0.00059425 | 0.00130126 | 32308 | 3710 | ea49a7f1d3b5 | e6723bfc7bb0 |
| `t140_full_zip_s1_stage1_e30` | 2218922 | gypsum-gpu109 | 30 | 0.00115128 | 0.00125481 | 0.02381209 | 0.00059425 | 0.00125481 | 33949 | 3710 | 5ca24ae9678f | c9b3e73c7a9a |
| `t140_full_zip_s2_stage1_e30` | 2218924 | gypsum-gpu110 | 30 | 0.00108541 | 0.00112643 | 0.02264943 | 0.00059425 | 0.00112643 | 32556 | 3710 | 146929727297 | e62d9c54a500 |
| `t140_notext_zip_s0_stage1_e30` | 2218919 | gypsum-gpu130 | 30 | 0.00112189 | 0.00131187 | 0.02459045 | 0.00059425 | 0.00131187 | 38126 | 3664 | 0e16ebfa1abe | e294f3afb44f |
| `t140_notext_zip_s1_stage1_e30` | 2218921 | gypsum-gpu104 | 30 | 0.00117235 | 0.00128718 | 0.02429492 | 0.00059425 | 0.00128718 | 34667 | 3664 | a560c95fd659 | 3574f3c7978f |
| `t140_notext_zip_s2_stage1_e30` | 2218923 | gypsum-gpu109 | 30 | 0.00128262 | 0.00127783 | 0.02343968 | 0.00059425 | 0.00127783 | 35159 | 3664 | b1999294cead | 4e3de9f93fef |
| `t70_full_zip_s0_stage1_e30` | 2218914 | gypsum-gpu127 | 30 | 0.00083177 | 0.00091741 | 0.02240434 | 0.00035484 | 0.00091741 | 35093 | 3688 | c0e720425b66 | 1e3392551530 |
| `t70_full_zip_s1_stage1_e30` | 2218916 | gypsum-gpu129 | 30 | 0.00072782 | 0.00078196 | 0.02028352 | 0.00035484 | 0.00078196 | 38082 | 3688 | b368f772e20f | 8adddbd29e3d |
| `t70_full_zip_s2_stage1_e30` | 2218918 | gypsum-gpu130 | 25 | 0.00083768 | 0.00097782 | 0.02253134 | 0.00035484 | 0.00097782 | 34838 | 3688 | b463e23fcde9 | d93a78ea0a35 |
| `t70_notext_zip_s0_stage1_e30` | 2218913 | gypsum-gpu149 | 30 | 0.00064007 | 0.00068415 | 0.01794889 | 0.00035484 | 0.00068415 | 37827 | 3642 | df9f7d64bc66 | 59d61f77c169 |
| `t70_notext_zip_s1_stage1_e30` | 2218915 | gypsum-gpu129 | 30 | 0.00110308 | 0.00118234 | 0.02289345 | 0.00035484 | 0.00118234 | 37991 | 3642 | 91d09ba8d2cb | fbefd12faa93 |
| `t70_notext_zip_s2_stage1_e30` | 2218917 | gypsum-gpu129 | 30 | 0.00084214 | 0.00080633 | 0.02005193 | 0.00035484 | 0.00080633 | 37957 | 3642 | 810f73b21d44 | 16a26b48391e |

Validation and test MSE along training (from the training logs)

| run | selected epoch | epoch 1 | epoch 5 | epoch 10 | epoch 15 | epoch 20 | epoch 25 | epoch 26 | epoch 27 | epoch 28 | epoch 29 | epoch 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `t140_full_zip_s0_stage1_e30` test | 30 | 0.721273 | 0.100994 | 0.007085 | 0.005538 | 0.002002 | 0.001569 | 0.001610 | 0.001461 | 0.001435 | 0.001315 | 0.001301 |
| `t140_full_zip_s0_stage1_e30` validation | 30 | 0.580903 | 0.111039 | 0.005731 | 0.005671 | 0.001755 | 0.001454 | 0.001495 | 0.001361 | 0.001335 | 0.001217 | 0.001207 |
| `t140_full_zip_s1_stage1_e30` test | 30 | 0.813036 | 0.171457 | 0.011015 | 0.004938 | 0.002224 | 0.001360 | 0.001340 | 0.001307 | 0.001281 | 0.001278 | 0.001255 |
| `t140_full_zip_s1_stage1_e30` validation | 30 | 0.652901 | 0.149234 | 0.008894 | 0.003853 | 0.001861 | 0.001247 | 0.001210 | 0.001207 | 0.001172 | 0.001180 | 0.001151 |
| `t140_full_zip_s2_stage1_e30` test | 30 | 0.811961 | 0.043535 | 0.019950 | 0.003218 | 0.001771 | 0.001180 | 0.001156 | 0.001162 | 0.001141 | 0.001138 | 0.001126 |
| `t140_full_zip_s2_stage1_e30` validation | 30 | 0.651924 | 0.038160 | 0.018537 | 0.002666 | 0.001513 | 0.001137 | 0.001101 | 0.001126 | 0.001097 | 0.001102 | 0.001085 |
| `t140_notext_zip_s0_stage1_e30` test | 30 | 0.677472 | 0.053163 | 0.006494 | 0.003470 | 0.001863 | 0.001422 | 0.001429 | 0.001390 | 0.001366 | 0.001334 | 0.001312 |
| `t140_notext_zip_s0_stage1_e30` validation | 30 | 0.548150 | 0.044238 | 0.005628 | 0.002915 | 0.001638 | 0.001196 | 0.001177 | 0.001152 | 0.001146 | 0.001134 | 0.001122 |
| `t140_notext_zip_s1_stage1_e30` test | 30 | 0.716241 | 0.035791 | 0.010213 | 0.004663 | 0.002415 | 0.001700 | 0.001389 | 0.001478 | 0.001319 | 0.001348 | 0.001287 |
| `t140_notext_zip_s1_stage1_e30` validation | 30 | 0.563401 | 0.034393 | 0.009453 | 0.004266 | 0.002150 | 0.001585 | 0.001279 | 0.001362 | 0.001208 | 0.001233 | 0.001172 |
| `t140_notext_zip_s2_stage1_e30` test | 30 | 0.809210 | 0.042955 | 0.016877 | 0.004478 | 0.001789 | 0.001404 | 0.001363 | 0.001338 | 0.001306 | 0.001296 | 0.001278 |
| `t140_notext_zip_s2_stage1_e30` validation | 30 | 0.650103 | 0.033768 | 0.014643 | 0.004091 | 0.001790 | 0.001412 | 0.001381 | 0.001346 | 0.001319 | 0.001301 | 0.001283 |
| `t70_full_zip_s0_stage1_e30` test | 30 | 0.813512 | 0.097054 | 0.022134 | 0.019472 | 0.003005 | 0.001038 | 0.001087 | 0.001038 | 0.001060 | 0.000921 | 0.000917 |
| `t70_full_zip_s0_stage1_e30` validation | 30 | 0.651774 | 0.080184 | 0.021253 | 0.021389 | 0.002992 | 0.000910 | 0.000948 | 0.000924 | 0.000943 | 0.000837 | 0.000832 |
| `t70_full_zip_s1_stage1_e30` test | 30 | 0.688817 | 0.099517 | 0.024280 | 0.005746 | 0.002231 | 0.000892 | 0.001014 | 0.000818 | 0.000850 | 0.000784 | 0.000782 |
| `t70_full_zip_s1_stage1_e30` validation | 30 | 0.550654 | 0.092177 | 0.024343 | 0.005655 | 0.001836 | 0.000833 | 0.000907 | 0.000772 | 0.000781 | 0.000735 | 0.000728 |
| `t70_full_zip_s2_stage1_e30` test | 25 | 0.692840 | 0.035341 | 0.005211 | 0.003385 | 0.002133 | 0.000978 | 0.000987 | 0.001020 | 0.001013 | 0.001132 | 0.001178 |
| `t70_full_zip_s2_stage1_e30` validation | 25 | 0.561207 | 0.032718 | 0.004672 | 0.003225 | 0.002056 | 0.000838 | 0.000850 | 0.000898 | 0.000897 | 0.001033 | 0.001084 |
| `t70_notext_zip_s0_stage1_e30` test | 30 | 0.640960 | 0.034755 | 0.013906 | 0.004502 | 0.001405 | 0.000782 | 0.000787 | 0.000750 | 0.000737 | 0.000702 | 0.000684 |
| `t70_notext_zip_s0_stage1_e30` validation | 30 | 0.494277 | 0.027688 | 0.011829 | 0.003878 | 0.001169 | 0.000737 | 0.000756 | 0.000709 | 0.000699 | 0.000654 | 0.000640 |
| `t70_notext_zip_s1_stage1_e30` test | 30 | 0.672203 | 0.048736 | 0.014361 | 0.004275 | 0.002603 | 0.001306 | 0.001289 | 0.001244 | 0.001236 | 0.001195 | 0.001182 |
| `t70_notext_zip_s1_stage1_e30` validation | 30 | 0.520554 | 0.046655 | 0.012187 | 0.003659 | 0.002374 | 0.001221 | 0.001200 | 0.001170 | 0.001157 | 0.001121 | 0.001103 |
| `t70_notext_zip_s2_stage1_e30` test | 30 | 0.713584 | 0.072535 | 0.014624 | 0.006076 | 0.002407 | 0.000935 | 0.000989 | 0.000905 | 0.000907 | 0.000831 | 0.000806 |
| `t70_notext_zip_s2_stage1_e30` validation | 30 | 0.575591 | 0.066121 | 0.012551 | 0.005260 | 0.002128 | 0.000925 | 0.000953 | 0.000924 | 0.000915 | 0.000874 | 0.000842 |

- 5 times repeat-last-bar is 0.0017742 at 70 bars and 0.0029713 at 140 bars. At epoch 20 the test MSE is still above it in five of the six 70-bar runs (0.0021 to 0.0030, the exception is the text-removed run of seed 0 at 0.0014) and below it in all six 140-bar runs (0.0018 to 0.0024).
- In 11 of the 12 runs the selected epoch is the last one. The exception is the full run of seed 2 at 70 bars (epoch 25).
- Within one run the test MSE over epochs 26 to 30 spans up to 30 percent (0.000782 to 0.001014 for the full run of seed 1 at 70 bars).
- Training is unstable in the first half here too: the full run of seed 0 at 140 bars rises from 0.0071 at epoch 10 to 0.036 at epoch 12, and the full run of seed 0 at 70 bars from 0.0049 at epoch 13 to 0.019 at epoch 15.

Readings fixed in SPEC A8, addition 9
- Fitted or not: test MSE over repeat-last-bar is 2.59, 2.20, 2.76 (full) and 1.93, 3.33, 2.27 (text removed) at 70 bars, and 2.19, 2.11, 1.90 (full) and 2.21, 2.17, 2.15 (text removed) at 140 bars. Every run is below 5, so both arms count as fitted at both horizons.
- Direction at 70 bars, A6 rule: not determined by three seeds. Full against text removed +34.1, -33.9, +21.3 percent (paired z by date +5.30, -3.26, +2.19). The means of the two arms differ by 0.2 percent.
- Direction at 140 bars, A6 rule: not determined by three seeds. Full against text removed -0.8, -2.5, -11.8 percent (paired z by date -0.12, -0.60, -2.10). The full model is below in all three seeds, and the rule asks for z beyond 2 in at least two. It is beyond 2 in one.
- The 70-bar gap: text removed over full is 0.75, 1.51, 0.82, against 5.25 in the paper. The gap is present (ratio at least 2) in 0 of 3 seeds.
- Against the paper: at 70 bars the full arm is at 1.21 to 1.51 times the paper's full cell and the text-removed arm at 0.20 to 0.35 times the paper's text-removed cell. At 140 bars the full arm is at 1.05 to 1.21 times and the text-removed arm at 1.06 to 1.09 times.
- Released checkpoint on the same examples: 19.1 to 35.3 percent below the full arm and 7.5 to 46.5 percent below the text-removed arm at 70 bars, 23.0 to 33.3 percent and 32.1 to 33.8 percent below at 140 bars.

Pair table (`pair_table.py`, block "70 bars, zip order, MOMENT init stage1, 30 epochs")

paper: text removed 0.0034, full 0.0006478
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00091741 | 0.00068415 | not run | +34.1% | +5.47 / +5.30 | 28.5% | 30 / 30 | 0.000832 / 0.000640 | 0.00035484 | 0.00063260 | -7.5% | -0.87 / -0.87 | 65.2% | -31.0% | -3.50 / -3.43 | 73.8% |
| 1 | 0.00078196 | 0.00118234 | not run | -33.9% | -3.27 / -3.26 | 53.4% | 30 / 30 | 0.000728 / 0.001103 | 0.00035484 | 0.00063260 | -46.5% | -3.81 / -3.80 | 70.2% | -19.1% | -2.20 / -2.20 | 73.1% |
| 2 | 0.00097782 | 0.00080633 | not run | +21.3% | +2.23 / +2.19 | 37.0% | 25 / 30 | 0.000838 / 0.000842 | 0.00035484 | 0.00063260 | -21.5% | -1.93 / -1.92 | 69.2% | -35.3% | -3.84 / -3.74 | 71.8% |
| mean | 0.00089240 | 0.00089094 | not run | +0.2% over seeds [0, 1, 2] | | | | 0.000799 / 0.000862 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

Pair table (`pair_table.py`, block "140 bars, zip order, MOMENT init stage1, 30 epochs")

paper: text removed 0.0012, full 0.0010756
| seed | full retrained | text removed | text removed, contrastive kept | full vs text removed | paired z by example / by date | examples where full is better | best epoch full / removed | best validation MSE full / removed | repeat-last-bar, same examples | released checkpoint, same examples | released vs text removed | paired z by example / by date | examples where released is better | released vs full retrained | paired z by example / by date | examples where released is better |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.00130126 | 0.00131187 | not run | -0.8% | -0.12 / -0.12 | 50.2% | 30 / 30 | 0.001207 / 0.001122 | 0.00059425 | 0.00086787 | -33.8% | -3.83 / -3.82 | 73.4% | -33.3% | -4.44 / -4.35 | 75.1% |
| 1 | 0.00125481 | 0.00128718 | not run | -2.5% | -0.60 / -0.60 | 42.0% | 30 / 30 | 0.001151 / 0.001172 | 0.00059425 | 0.00086787 | -32.6% | -3.99 / -3.97 | 68.9% | -30.8% | -3.31 / -3.29 | 70.8% |
| 2 | 0.00112643 | 0.00127783 | not run | -11.8% | -2.11 / -2.10 | 53.4% | 30 / 30 | 0.001085 / 0.001283 | 0.00059425 | 0.00086787 | -32.1% | -2.72 / -2.71 | 66.9% | -23.0% | -2.67 / -2.65 | 71.8% |
| mean | 0.00122750 | 0.00129229 | not run | -5.0% over seeds [0, 1, 2] | | | | 0.001148 / 0.001192 | | | | | | | | |
largest difference between an export and its training log at the best epoch: 0.00e+00

## Wave 12: wrong-text check on the 70 and 140 bar 30-epoch full checkpoints, SPEC A8 addition 10 (jobs 2237610 to 2237631, read 22:57 on 2026-11-24)

- Declared in SPEC A8 at 12:05. Submitted at 19:35 while training was still running, each with `--dependency=afterok` on the training job of its checkpoint (`stage/unity_wrap_perm3.sh`, the wrapper of wave 11 with the job id to wait for as a sixth field). The command itself is unchanged: `export_eval.py --text-perm all|type --perm-seed s` in tree `code/full4` (bd54bbf), after a check that the training log holds its END line.
- All twelve COMPLETED 0:0 in 4 min 46 s to 5 min 33 s, except two jobs on node gypsum-gpu117 that took 24 min. 1.66 GPU-hours in all. Each log's `start=` is 6 to 32 seconds after the END line of its training log, and each export's checkpoint sha256 equals the one in the training run's own export, so every evaluation scored the final checkpoint.
- ids and targets equal the factual export of the same checkpoint, and every example carries another example's text (asserted by `perm_table.py`).
- Change in MSE with another example's text: -1.58 to +1.87 percent at 70 bars and -1.74 to +1.04 percent at 140 bars. Paired z by date between -0.81 and +0.58. 44.6 to 54.4 percent of the examples get worse. The forecast shift is 4 to 10 percent of the squared error at 70 bars and 2 to 5 percent at 140 bars.
- Reading fixed in A8, addition 10: neither permutation moves the error by more than two standard errors in any of the six models, so a fitted model does not depend on which announcement it reads, and a gap between the arms is not a gap in announcement content.

| model | horizon | scheme | seed | MSE factual text | MSE permuted text | change | paired z by example / by date | examples worse | forecast shift / factual MSE | text-removed arm, same examples |
|---|---|---|---|---|---|---|---|---|---|---|
| retrained, README split, 30 epochs | 70 | all | 0 | 0.00091741 | 0.00092925 | +1.29% | +0.46 / +0.46 | 49.2% | 0.060 | 0.00068415 |
| retrained, README split, 30 epochs | 70 | all | 1 | 0.00078196 | 0.00076960 | -1.58% | -0.81 / -0.81 | 53.4% | 0.097 | 0.00118234 |
| retrained, README split, 30 epochs | 70 | all | 2 | 0.00097782 | 0.00099609 | +1.87% | +0.58 / +0.57 | 51.8% | 0.085 | 0.00080633 |
| retrained, README split, 30 epochs | 70 | type | 0 | 0.00091741 | 0.00092171 | +0.47% | +0.23 / +0.23 | 54.4% | 0.040 | 0.00068415 |
| retrained, README split, 30 epochs | 70 | type | 1 | 0.00078196 | 0.00078695 | +0.64% | +0.39 / +0.39 | 53.4% | 0.039 | 0.00118234 |
| retrained, README split, 30 epochs | 70 | type | 2 | 0.00097782 | 0.00099305 | +1.56% | +0.55 / +0.55 | 48.5% | 0.056 | 0.00080633 |
| retrained, README split, 30 epochs | 140 | all | 0 | 0.00130126 | 0.00130967 | +0.65% | +0.36 / +0.36 | 50.2% | 0.029 | 0.00131187 |
| retrained, README split, 30 epochs | 140 | all | 1 | 0.00125481 | 0.00123303 | -1.74% | -0.65 / -0.65 | 49.2% | 0.046 | 0.00128718 |
| retrained, README split, 30 epochs | 140 | all | 2 | 0.00112643 | 0.00111619 | -0.91% | -0.40 / -0.40 | 52.1% | 0.032 | 0.00127783 |
| retrained, README split, 30 epochs | 140 | type | 0 | 0.00130126 | 0.00129722 | -0.31% | -0.20 / -0.20 | 50.2% | 0.027 | 0.00131187 |
| retrained, README split, 30 epochs | 140 | type | 1 | 0.00125481 | 0.00125068 | -0.33% | -0.26 / -0.26 | 44.6% | 0.019 | 0.00128718 |
| retrained, README split, 30 epochs | 140 | type | 2 | 0.00112643 | 0.00113813 | +1.04% | +0.53 / +0.52 | 48.2% | 0.026 | 0.00127783 |
