#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if [[ $# -ne 1 ]]; then
    echo 'Usage: bash recreate-proof.sh a-new-output-directory' >&2
    exit 2
fi
mkdir -p "$1"
where=$(cd "$1" && pwd)
test ! -e "$where/canopy.proof.gz"
test ! -e "$where/canopy.proof.part.gz"
bash "$here/rebuild.sh" "$where/canopy.cnf"
mkfifo "$where/proof.pipe"
trap 'rm -f "$where/proof.pipe"' EXIT
gzip -1 -c < "$where/proof.pipe" > "$where/canopy.proof.part.gz" &
packer=$!
if ! python3 -B "$here/tools/stream_proof.py" "$where/canopy.cnf" "$where/proof.pipe" 8000000; then
    kill "$packer" 2>/dev/null || true
    wait "$packer" 2>/dev/null || true
    echo "A solver verdict alone does not certify the formula." >&2
    exit 1
fi
wait "$packer"
gzip -t "$where/canopy.proof.part.gz"
mv "$where/canopy.proof.part.gz" "$where/canopy.proof.gz"
sha256sum "$where/canopy.proof.gz"
