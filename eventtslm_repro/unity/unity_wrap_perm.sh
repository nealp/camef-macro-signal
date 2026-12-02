set -uo pipefail
root=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro
ws=$root/camef
pin=$root/shared/hf_pinned
cd "$ws"
while read -r name len seed scheme; do
    [ -z "$name" ] && continue
    if [ -e "runs/$name" ]; then
        echo "SKIP $name exists"
        continue
    fi
    ckpt="$ws/runs/t${len}_full_zip_s${seed}_stage1_shuf/model/best_model.pth"
    if [ ! -f "$ckpt" ] || ! grep -q '^END ' "$ws"/logs/slurm-t${len}_full_zip_s${seed}_stage1_shuf-*.out; then
        echo "SKIP $name source run not finished"
        continue
    fi
    cmd="cd $ws/code/full4 && export HF_HOME=$ws/cache/hf TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1 && echo RUN mode=permshuf len=$len order=zip seed=$seed init= code=\$(cat COMMIT) host=\$(hostname) start=\$(date -u +%FT%TZ) && $ws/venv/bin/python eventtslm_repro/export_eval.py --listdir zip --checkpoint $ckpt --out $ws/runs/$name/eval_test --seq-len $len --pred-len $len --seed $seed --shuffle --text-perm $scheme --perm-seed $seed --bert-model $pin/roberta-base --gpt-model $pin/gpt2 --moment-model $pin/MOMENT-1-large && $ws/venv/bin/python eventtslm_repro/recompute.py $ws/runs/$name/eval_test > /dev/null && echo END \$(date -u +%FT%TZ)"
    id=$(sbatch --parsable -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --gpus=1 --cpus-per-task=2 --mem=16G --time=01:30:00 --job-name="$name" --output="$ws/logs/slurm-%x-%j.out" --wrap "$cmd")
    echo "SUBMITTED $id $name $(date -u +%FT%TZ)"
done
