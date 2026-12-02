set -uo pipefail
ws=/scratch3/workspace/pwittawatola_umass_edu-eventtslm-repro/camef
cd "$ws"
sub() {
    local name="$1" arm="$2" mode="$3" len="$4" order="$5" seed="$6" init="$7" limit="$8" perm="$9" epochs="${10}" shuffle="${11}"
    [ "$shuffle" = 1 ] || shuffle=""
    if [ -e "runs/$name" ]; then
        echo "SKIP $name exists"
        return
    fi
    local id
    id=$(sbatch --parsable -p gpu --constraint=1080ti --exclude=gypsum-gpu124 --cpus-per-task=2 --mem=16G --time="$limit" --job-name="$name" --export=ALL,ARM="$arm",MODE="$mode",LEN="$len",ORDER="$order",SEED="$seed",INIT="$init",VENV=venv,PERM="$perm",EPOCHS="$epochs",SHUFFLE="$shuffle",RUN="$name" "code/$arm/eventtslm_repro/slurm_arm.sbatch")
    echo "SUBMITTED $id $name $(date -u +%FT%TZ)"
}
while read -r line; do
    [ -z "$line" ] && continue
    sub $line
done
