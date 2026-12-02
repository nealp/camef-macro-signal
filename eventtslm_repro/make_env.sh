#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
venv="$1"
req="${2:-$here/requirements.txt}"
export UV_LINK_MODE=copy
[ -x "$venv/bin/python" ] || uv venv --python 3.11.9 "$venv"
uv pip install --python "$venv/bin/python" --no-deps -r "$req"
"$venv/bin/python" - <<'EOF'
import sys, torch, transformers, momentfm, sklearn, pandas, numpy, scipy
print("python", sys.version.split()[0])
for m in (torch, transformers, sklearn, pandas, numpy, scipy):
    print(m.__name__, m.__version__)
print("cuda", torch.cuda.is_available(), torch.version.cuda)
EOF
uv pip freeze --python "$venv/bin/python" > "$venv/freeze.txt"
sha256sum "$venv/freeze.txt"
