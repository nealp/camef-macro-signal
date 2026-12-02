set -uo pipefail
root=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro
ws=$root/camef
pin=$root/shared/hf_pinned
cd "$ws"
while read -r name len split extra; do
    [ -z "$name" ] && continue
    if [ -e "runs/$name" ]; then
        echo "SKIP $name exists"
        continue
    fi
    cmd="cd $ws/code/full4 && export HF_HOME=$ws/cache/hf TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1 && echo RUN mode=split len=$len order=zip seed= init= code=\$(cat COMMIT) host=\$(hostname) start=\$(date -u +%FT%TZ) && $ws/venv/bin/python eventtslm_repro/export_eval.py --listdir zip --checkpoint $ws/assets/checkpoints/CAMEF_SP500_Len$len/best_model.pth --out $ws/runs/$name/eval_test --seq-len $len --pred-len $len --split $split $extra --bert-model $pin/roberta-base --gpt-model $pin/gpt2 --moment-model $pin/MOMENT-1-large && $ws/venv/bin/python eventtslm_repro/recompute.py $ws/runs/$name/eval_test > /dev/null && echo END \$(date -u +%FT%TZ)"
    id=$(sbatch --parsable -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --gpus=1 --cpus-per-task=2 --mem=16G --time=01:30:00 --job-name="$name" --output="$ws/logs/slurm-%x-%j.out" --wrap "$cmd")
    echo "SUBMITTED $id $name $(date -u +%FT%TZ)"
done
