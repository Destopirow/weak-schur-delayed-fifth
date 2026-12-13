#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
work=$(mktemp -d)
mkdir -p "$work/src" "$work/out"
cp "$here"/src/*.py "$work/src/"
for file in planes6.208 planes6.300; do
 gzip -dc "$here/out/$file.gz" >"$work/out/$file"
done
cp "$here"/proofs/proven6-300-*.core.gz "$work/out/"
cd "$work"
if [ "${1-}" = prefix ]; then
 python3 -B src/cert6.py prefix
else
 python3 -B src/cert6.py
fi
echo "Replay scratch: $work"
