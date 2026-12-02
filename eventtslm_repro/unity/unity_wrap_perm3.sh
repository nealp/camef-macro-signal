set -uo pipefail
root=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro
ws=$root/camef
pin=$root/shared/hf_pinned
cd "$ws"
while read -r name src len seed scheme dep; do
    [ -z "$name" ] && continue
    if [ -e "runs/$name" ]; then
        echo "SKIP $name exists"
        continue
    fi
    if ! squeue -h -j "$dep" -o "%j" 2>/dev/null | grep -qx "$src"; then
        echo "SKIP $name job $dep is not the queued run $src"
        continue
    fi
    ckpt="$ws/runs/$src/model/best_model.pth"
    cmd="cd $ws/code/full4 && export HF_HOME=$ws/cache/hf TOKENIZERS_PARALLELISM=false PYTHONUNBUFFERED=1 && echo RUN mode=permown len=$len order=zip seed=$seed init= src=$src code=\$(cat COMMIT) host=\$(hostname) start=\$(date -u +%FT%TZ) && grep -q '^END ' $ws/logs/slurm-$src-$dep.out && $ws/venv/bin/python eventtslm_repro/export_eval.py --listdir zip --checkpoint $ckpt --out $ws/runs/$name/eval_test --seq-len $len --pred-len $len --text-perm $scheme --perm-seed $seed --bert-model $pin/roberta-base --gpt-model $pin/gpt2 --moment-model $pin/MOMENT-1-large && $ws/venv/bin/python eventtslm_repro/recompute.py $ws/runs/$name/eval_test > /dev/null && echo END \$(date -u +%FT%TZ)"
    id=$(sbatch --parsable -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --gpus=1 --cpus-per-task=2 --mem=16G --time=01:30:00 --dependency=afterok:$dep --kill-on-invalid-dep=yes --job-name="$name" --output="$ws/logs/slurm-%x-%j.out" --wrap "$cmd")
    echo "SUBMITTED $id $name after $dep $(date -u +%FT%TZ)"
done
