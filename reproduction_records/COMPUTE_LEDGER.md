# CAMEF reproduction: compute ledger

Actual use only. Queue wait, preprocessing, active evaluation and active training are kept apart, and wall time is never reported as GPU time. Per-job detail is in `RUN_LEDGER.md`.

## Backends

Unity
- Authorized by the CEO at 20:55 on 2026-11-23 for the general partitions (see `UNITY.md` one folder up). Lead 2 uses partition `gpu` only, GTX 1080 Ti, one GPU per job.

Colab
- Not used. No runtime was started, no balance was read, no units were spent. Unity became available before the first GPU job was ready.

Local RTX 4060 (8 GB, shared)
- Short smoke tests and pilots only, under `D:/tmp/gpu.lock`.

## Use so far

| date | backend | job | GPU | queue wait | preprocessing | active eval | active training | GPU-hours | note |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | Unity login node | preflight and workspace allocation | none | 0 | 0 | 0 | 0 | 0 | no Slurm job |
| 2026-11-23 | Unity `gpu`, 1080 Ti | U003 smoke 2190581 | 1 x GTX 1080 Ti | 5 s | about 55 s | 19 s | 0 | 0.026 (1 min 33 s allocated) | completed |
| 2026-11-23 | Unity `gpu`, 1080 Ti | U004 to U005, U014 to U017: six released-checkpoint evaluations | 6 x GTX 1080 Ti, one per job | 4 s to 2 min | about 1.8 min per job (two passes of dataset build and model load) | about 7 to 9 min per job (two passes) | 0 | 0.98 in all (58 min 50 s allocated across the six jobs) | all completed, exit 0 |
| 2026-11-23 | Unity `gpu`, 1080 Ti | U034 to U036: released checkpoints under transformers 4.33.3 (declared environment variant) | 3 x GTX 1080 Ti, one per job | 20 s | not separated: each job is model load plus two evaluation passes | 14 to 17 min per job including load | 0 | 0.78 in all (46 min 39 s allocated across the three jobs) | all COMPLETED, exit 0 |
| 2026-11-23 to 11-24 | Unity `gpu`, 1080 Ti | README protocol, 10 epochs: 33 retraining runs (U006 to U008, U010 to U013, U018 to U033, U037 to U046) | 33 x GTX 1080 Ti, one per job | 4 s to 16 min | under 2 min per job | about 8 min per job (final export, two passes) and about 1.5 min of validation and test passes per epoch | about 3.0 to 4.2 h per job | 117.29 allocated in all (3 h 10 min to 4 h 23 min per job) | all COMPLETED, exit 0 |
| 2026-11-23 | Unity `gpu`, 1080 Ti | U009 (2190649), cancelled by the lead | 1 x GTX 1080 Ti | 4 s | under 2 min | 0 | about 28 min, no epoch finished | 0.50 | cancelled: the node's GPU ran at a throttled clock, replaced by U046 |
| 2026-11-23 | Unity `gpu`, 1080 Ti | U047 to U052, U056 to U067: 18 text-permutation evaluations | 18 x GTX 1080 Ti, one per job | up to 17 min | about 1 min per job | about 4 to 5 min per job | 0 | 1.72 in all | all COMPLETED, exit 0 |
| 2026-11-23 | Unity `cpu` | U053 weight-drift check | none | 29 s | 0 | 2 min 24 s of CPU work | 0 | 0 | COMPLETED, exit 0 |
| 2026-11-23 to 11-24 | Unity `gpu`, 1080 Ti | U054 to U055, U077 to U080: six split-membership evaluations (train and validation splits) | 6 x GTX 1080 Ti, one per job | up to 16 min | about 1 min per job | 4 to 13 min per job | 0 | 0.96 in all | all COMPLETED, exit 0 |
| 2026-11-23 | Unity `gpu`, 1080 Ti | U074 to U076: released 35-bar checkpoint on three shuffled test sets | 3 x GTX 1080 Ti, one per job | up to 9 min | about 1 min per job | about 5 min per job | 0 | 0.29 in all | all COMPLETED, exit 0 |
| 2026-11-23 to 11-24 | Unity `gpu`, 1080 Ti | U068 to U073: shuffled split, 35 bars, six runs | 6 x GTX 1080 Ti, one per job | 4 to 6 min | under 2 min | about 8 min per job (final export, two passes) and about 1.5 min of validation and test passes per epoch | about 3.0 to 3.3 h per job | 19.64 allocated in all (3 h 8 min to 3 h 28 min per job) | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U081 to U086: 30-epoch extension at 35 bars, six runs | 6 x GTX 1080 Ti, one per job | 5 s | under 2 min | about 8 min per job (final export, two passes) and about 1.5 min of validation and test passes per epoch | about 9.4 to 11.0 h per job | 62.89 allocated in all (9 h 31 min to 11 h 5 min per job) | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U087 to U098: shuffled split at 70 and 140 bars, twelve runs | 12 x GTX 1080 Ti, one per job | 28 to 59 s | under 2 min | about 8 to 12 min per job (final export, two passes) and validation and test passes per epoch | about 2.9 to 3.6 h per job | 39.80 allocated in all (3 h 1 min to 3 h 39 min per job) | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U099 to U104: released 70 and 140 bar checkpoints on six shuffled test sets | 6 x GTX 1080 Ti, one per job | 58 s | about 1 min per job | about 5 min per job | 0 | 0.59 in all | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `cpu` | U105 rebuild of the nine shuffled splits (ids only) | none | 41 s | 2 min 33 s of CPU work | 0 | 0 | 0 | COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U106 to U111: wrong-text check on our three 35-bar shuffled full checkpoints | 6 x GTX 1080 Ti, one per job | 28 s | about 1 min per job | about 5 min per job | 0 | 0.58 in all | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U112 to U123: wrong-text check on our six 70 and 140 bar shuffled full checkpoints | 12 x GTX 1080 Ti, one per job | 29 to 60 s | about 1 min per job | about 4 to 5 min per job | 0 | 1.16 in all | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U124 to U147: own-split exports of retrained checkpoints (SPEC A7 addition 8), 15 on a train split and 9 on a validation split | 24 x GTX 1080 Ti, one per job | 8 to 71 s | about 1 min per job | 11 to 14 min per train export, 4 to 5 min per validation export | 0 | 4.92 in all (5 min 53 s to 19 min 7 s per job) | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U148 to U159: 30-epoch extension at 70 and 140 bars, twelve runs (SPEC A8 addition 9) | 12 x GTX 1080 Ti, one per job | 16 to 48 s | under 2 min | about 8 to 12 min per job (final export, two passes) and validation and test passes per epoch | about 9.0 to 10.6 h per job | 120.24 allocated in all (9 h 3 min to 10 h 41 min per job) | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U160 to U171: own-train exports and wrong-text check on the six 35-bar 30-epoch checkpoints (SPEC A8 additions 10 and 11) | 12 x GTX 1080 Ti, one per job | 48 s to 6 min 35 s | about 1 min per job | about 17 min per train export (six jobs on one node), 4 to 6 min per permutation export | 0 | 2.38 in all (0.54 for the six permutation exports at 4 min 42 s to 7 min 13 s per job, 1.84 for the six train exports at 18 min 17 s to 18 min 28 s per job) | all COMPLETED, exit 0 |
| 2026-11-24 | Unity `cpu` | U172 weight-drift check on 19 final checkpoints | none | under 1 min | 2 min 46 s of CPU work | 0 | 0 | 0 | COMPLETED, exit 0 |
| 2026-11-24 | Unity `gpu`, 1080 Ti | U173 to U184: wrong-text check on the six 70 and 140 bar 30-epoch full checkpoints (SPEC A8 addition 10) | 12 x GTX 1080 Ti, one per job | held by a Slurm dependency for 1 h 34 min to 3 h 12 min until the training job of the checkpoint had ended, then started within 32 s | about 1 min per job | about 4 min per job, about 23 min in two jobs on node gypsum-gpu117 | 0 | 1.66 in all (4 min 46 s to 24 min 15 s per job) | all COMPLETED, exit 0 |

## Totals (Slurm accounting, read 22:56 on 2026-11-24, when every job had ended)

| group | jobs | GPU-hours allocated |
|---|---|---|
| README protocol training, 10 epochs | 33 | 117.29 |
| the one cancelled training job | 1 | 0.50 |
| shuffled-split training, 10 epochs | 18 | 59.45 |
| README protocol training, 30 epochs, 35 bars | 6 | 62.89 |
| README protocol training, 30 epochs, 70 and 140 bars | 12 | 120.24 |
| 108 evaluation jobs and one smoke test | 109 | 16.05 |
| CPU jobs (two weight-drift checks, one split rebuild) | 3 | 0 |
| all Slurm jobs | 182 | 376.41 |

- Every GPU job used one GTX 1080 Ti, so GPU-hours equal the summed elapsed time of the GPU jobs. Queue wait is not in these figures.
- Peak GPU memory as the run logs report it: 3.6 to 3.7 GB in training, 4.5 GB in evaluation.
- Colab: no runtime, no units. Local GPU: not used. No paid service.
- Storage on Unity when the last job had ended: 337 GB in the camef workspace folder, of which 312 GB are run folders (two checkpoint files of 2.4 GB per training run).
