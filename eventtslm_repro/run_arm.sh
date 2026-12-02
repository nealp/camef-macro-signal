#!/usr/bin/env bash
set -euo pipefail
mode="$1" code="$2" work="$3" pinned="$4" len="$5" order="$6" run="$7" seed="${8:-}" init="${9:-}"
py="$work/${VENV:-venv}/bin/python"
export HF_HOME="$work/cache/hf" TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1
models=(--bert-model "$pinned/roberta-base" --gpt-model "$pinned/gpt2" --moment-model "$pinned/MOMENT-1-large")
mkdir -p "$run"
cd "$code"
bash eventtslm_repro/link_data.sh "$work/data" > /dev/null
git_id="$(cat "$code/COMMIT" 2>/dev/null || git -C "$code" rev-parse HEAD)"
echo "RUN mode=$mode len=$len order=$order seed=$seed init=$init code=$git_id host=$(hostname) start=$(date -u +%FT%TZ)"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader || true

if [ "$mode" = smoke ]; then
    ckpt="$work/assets/checkpoints/CAMEF_SP500_Len$len/best_model.pth"
    "$py" eventtslm_repro/export_eval.py --listdir "$order" --checkpoint "$ckpt" --out "$run/smoke_train20" --seq-len "$len" --pred-len "$len" --split train --limit 20 "${models[@]}"
    "$py" eventtslm_repro/recompute.py "$run/smoke_train20"
    exit 0
fi

if [ "$mode" = perm ]; then
    ckpt="$work/assets/checkpoints/CAMEF_SP500_Len$len/best_model.pth"
    "$py" eventtslm_repro/export_eval.py --listdir "$order" --checkpoint "$ckpt" --out "$run/eval_test" --seq-len "$len" --pred-len "$len" --text-perm "$PERM" --perm-seed "$seed" "${models[@]}"
    "$py" eventtslm_repro/recompute.py "$run/eval_test"
    exit 0
fi

shuf=()
[ -n "${SHUFFLE:-}" ] && shuf=(--seed "$seed" --shuffle)

if [ "$mode" = train ]; then
    extra=()
    [ "$init" = stage1 ] && extra=(--moment-init "$work/assets/derived/moment_stage1.pt")
    "$py" eventtslm_repro/launch.py --seed "$seed" --listdir "$order" "${extra[@]}" train.py "${models[@]}" --event-dir data/event --series-dir data/series --series-id SP500 --seq-len "$len" --pred-len "$len" --batch-size 10 --epochs "${EPOCHS:-10}" --output-path "$run/model" ${SHUFFLE:+--shuffle}
    ckpt="$run/model/best_model.pth"
else
    ckpt="$work/assets/checkpoints/CAMEF_SP500_Len$len/best_model.pth"
    "$py" eventtslm_repro/launch.py --listdir "$order" test.py --checkpoint "$ckpt" "${models[@]}" --event-dir data/event --series-dir data/series --series-id SP500 --seq-len "$len" --pred-len "$len" --batch-size 10 --split test
fi
"$py" eventtslm_repro/export_eval.py --listdir "$order" --checkpoint "$ckpt" --out "$run/eval_test" --seq-len "$len" --pred-len "$len" "${models[@]}" "${shuf[@]}"
"$py" eventtslm_repro/recompute.py "$run/eval_test"
echo "END $(date -u +%FT%TZ)"
