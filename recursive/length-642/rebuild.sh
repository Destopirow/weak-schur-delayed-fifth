#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if [[ $# != 1 ]]; then
   echo "Usage: bash rebuild.sh /path/to/canonical.cnf" >&2
   exit 2
fi
output=$(realpath -m "$1")
scratch=$(mktemp -d)
trap 'rm -r "$scratch"' EXIT
LC_ALL=C cat "$here/instance"/part-* | gzip -dc > "$scratch/instance.json"
echo "58e339b76c46a9fb340e8f081c2569460e4bca568c407b36245bcd4eec7891e0  $scratch/instance.json" | sha256sum -c
env -u PYTHONOPTIMIZE python3 -B "$here/audit_ledger.py" "$scratch/instance.json"
env -u PYTHONOPTIMIZE python3 -B "$here/reproduce_canopy.py" "$scratch/instance.json" "$output"
echo "8dcd60686397c0352546ed04aa6ace180e37d56f0351b3d9bbd4a57269bec669  $output" | sha256sum -c
env -u PYTHONOPTIMIZE python3 -B "$here/reconstruct.py" "$scratch/instance.json" "$scratch/independent.cnf"
env -u PYTHONOPTIMIZE python3 -B "$here/compare_cnf.py" "$output" "$scratch/independent.cnf"
