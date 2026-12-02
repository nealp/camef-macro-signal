#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
work="$1"
pinned="$2"
export UV_CACHE_DIR="$work/cache/uv" UV_PYTHON_INSTALL_DIR="$work/tools/python" UV_TOOL_DIR="$work/tools/uvtools" UV_LINK_MODE=copy
mkdir -p "$work/assets" "$work/cache"

bash "$here/fetch_backbones.sh" "$pinned"

while IFS=$'\t' read -r id sum rel; do
    out="$work/assets/$rel"
    if [ ! -s "$out" ]; then
        mkdir -p "$(dirname "$out")"
        uvx gdown -q "$id" -O "$out.part"
        mv "$out.part" "$out"
    fi
    echo "$sum  $out" | sha256sum -c -
done < "$here/drive_assets.tsv"

if [ ! -s "$work/data/manifest.sha256" ]; then
    python3 "$here/extract_release.py" "$work/assets/dataset_zip/dataset.zip" "$work/data"
fi
sha256sum "$work/data/manifest.sha256" "$work/data/zip_order.json"

[ -x "$work/venv/bin/python" ] || bash "$here/make_env.sh" "$work/venv"
echo STAGED
