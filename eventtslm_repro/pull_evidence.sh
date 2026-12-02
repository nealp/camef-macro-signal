#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ws=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro/camef
dest="$here/../_local/evidence"
mkdir -p "$dest"
ssh -o BatchMode=yes unity "cd $ws && python3 stage/collect.py $ws > runs/summary.txt"
rsync -a --prune-empty-dirs --include='*/' --include='eval_test/**' --include='smoke_train20/**' --include='model/log.txt' --include='summary.json' --include='summary.txt' --include='shuffled_splits.json' --exclude='*' "unity:$ws/runs/" "$dest/runs/"
rsync -a "unity:$ws/logs/" "$dest/logs/"
cat "$dest/runs/summary.txt"
