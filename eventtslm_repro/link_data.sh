#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
data="$(cd "$1" && pwd)"
ln -sfn "$data/event" "$here/../CAMEF/data/event"
ln -sfn "$data/series" "$here/../CAMEF/data/series"
ls -la "$here/../CAMEF/data"
