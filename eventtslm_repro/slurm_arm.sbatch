#!/usr/bin/env bash
#SBATCH --job-name=camef
#SBATCH --nodes=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=48G
#SBATCH --gpus=1
#SBATCH --time=10:00:00
#SBATCH --output=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro/camef/logs/slurm-%x-%j.out
set -euo pipefail
ws=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro
bash "$ws/camef/code/$ARM/eventtslm_repro/run_arm.sh" "$MODE" "$ws/camef/code/$ARM" "$ws/camef" "$ws/shared/hf_pinned" "$LEN" "$ORDER" "$ws/camef/runs/$RUN" "${SEED:-}" "${INIT:-}"
