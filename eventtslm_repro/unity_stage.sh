#!/usr/bin/env bash
set -uo pipefail
ws=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro
lock="$ws/shared/locks/hf_pinned"
export PATH="$ws/camef/tools/bin:$PATH"
cd "$ws/camef"
bash stage/eventtslm_repro/stage_remote.sh "$ws/camef" "$ws/shared/hf_pinned"
echo "exit=$? $(date -u +%FT%TZ)"
rm -f "$lock/owner.txt"
rmdir "$lock"
