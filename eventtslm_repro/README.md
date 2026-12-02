# CAMEF reproduction wrappers

Wrappers around the upstream CAMEF code (`lakebodhi/CAMEF`, commit `bd31b0c`) for reproducing Table 3 of arXiv 2502.04592v2 on S&P 500. Upstream files are not edited on `repro/camef`. The result and its reading are in `research_lead_report.md` in the records folder `reproduction_coordination\camef`, next to this clone.

Upstream ships no license file. The upstream code, data and checkpoints stay the authors'. Nothing here is pushed or redistributed.

## Branches

- `repro/camef`: upstream plus this folder. The full model.
- `repro/camef-notext`: the same plus patch `a6b7887`, which switches on upstream's commented "No Textual Modality" path in `CAMEF/model/CAMEF.py`. The text-removed model.
- `repro/camef-notext-cl`: the text-removed forecast input with the contrastive loss term kept (variant).

## Setup

1. `extract_release.py` unpacks the used parts of the authors' `dataset.zip` and records the zip's entry order in `zip_order.json`. `audit_zip.py` and `split_replica.py` describe the split without running a model.
2. `fetch_backbones.sh` downloads the three pinned Hugging Face models as plain folders.
3. `make_env.sh <venv>` builds the environment from `requirements.txt` (upstream's `moment.yml`, Python 3.11.9).
4. `extract_moment.py` saves the MOMENT state of a released checkpoint. Retrained runs start from it (`--moment-init`).
5. `unity_stage.sh` and `stage_remote.sh` do the same on the cluster.

## Running

`run_arm.sh <mode> <code tree> <work dir> <pinned models> <length> <order> <run dir> [seed] [init]` runs one job. `slurm_arm.sbatch` wraps it for Slurm.

- `mode` is `eval` (released checkpoint), `train` (retrain, then export), `perm` (released checkpoint with permuted texts, scheme in `PERM`) or `smoke`.
- `order` is `zip` or `sorted`, the directory listing order that fixes upstream's positional split.
- `init` is `stage1` or `hf` (public MOMENT weights).
- `EPOCHS=30` trains 30 epochs. `SHUFFLE=1` passes upstream's `--shuffle` with the given seed.

`launch.py` fixes the listing order, seeds Python, NumPy and torch, optionally injects the MOMENT state, and then runs upstream's `train.py` or `test.py` unchanged. `export_eval.py` runs upstream's own evaluation loop and saves every test example to `pred.npz` (ids, forecasts, targets, inputs, scaler). `recompute.py` recreates the aggregates from that file in float64.

## Cluster submission

`unity/` holds the wrappers that submitted the jobs on the Unity cluster, copied unchanged from the workspace. Paths and Slurm options are those of that workspace. Each reads one job per line from stdin and skips a run whose folder exists.

- `unity_submit5.sh` submits `slurm_arm.sbatch`. Line: `name tree mode length order seed init limit perm epochs shuffle`.
- `unity_wrap_eval.sh` scores a released checkpoint on another split. Line: `name length split extra`, where `extra` is passed to `export_eval.py`.
- `unity_wrap_split.sh` scores a retrained checkpoint on its own train or validation split. Line: `name tree source-run length split seed shuffle`.
- `unity_wrap_perm.sh` scores a retrained shuffled full checkpoint with permuted texts. Line: `name length seed scheme`.
- `unity_wrap_perm2.sh` does the same for a checkpoint trained on the README split. Line: `name source-run length seed scheme`. `unity_wrap_perm3.sh` takes a sixth field, the id of the training job to wait for.

## Recreating the reported numbers

`pull_evidence.sh` copies the per-example outputs and logs of every run from the cluster into `_local/evidence` (untracked). With `R=_local/evidence/runs`:

- `python eventtslm_repro/pair_table.py $R` prints every pair of arms: MSE per seed, relative difference, paired z by example and by announcement date, the repeat-last-bar forecast, the released checkpoint on the same examples against each arm, and a check that each export equals its training log.
- `python eventtslm_repro/overlap_table.py $R` splits the shuffled pairs by whether a test date also occurs in train. It needs `shuffled_splits.json`, written by `split_ids.py`.
- `python eventtslm_repro/perm_table.py $R` prints the text-permutation runs against their factual runs.
- `python eventtslm_repro/member_table.py $R` prints the released checkpoints by split and event type, and their spread over random 20 percent draws.
- `python eventtslm_repro/own_split_table.py $R` prints retrained checkpoints on their own train and validation splits, and the same examples regrouped by the README split beside the released checkpoint.
- `collect.py` builds `summary.json` from the logs and exports. `compare_ckpt.py`, `compare_pair.py` and `drift.py` compare checkpoint tensors with the public weights.

Scores are upstream's: MSE of z-scored index levels, the mean over batches of 10 of the batch mean.
