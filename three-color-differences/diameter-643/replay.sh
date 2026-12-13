#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
run=$(mktemp -d "${TMPDIR:-/tmp}/weak-diff-643.XXXXXX")
printf "Replay directory: %s\n" "$run"
mkdir -p "$run"/{src,out,logs}
cp "$here"/src/* "$run/src/"
cp "$here"/out/pack-rays "$run/out/"
cp "$here"/SHA256SUMS "$run/"
cd -- "$run"
if [ "${1-}" != --use-archived-rays ]; then
  "${CXX:-g++}" -O3 -std=c++17 -ftrapv src/nearten.cc -o out/nearten
  out/nearten > logs/nearten
  python3 -B src/nearpack.py > logs/nearpack
  python3 -B src/makerays.py
  grep '  out/pack-rays$' SHA256SUMS | sha256sum -c -
fi
"${CXX:-g++}" -O3 -std=c++17 -ftrapv src/q30full.cc -o out/q30cover
for k in -1 0 10 11 20 21 22; do
  out/q30cover 29 643 "$k" emit > "logs/force2-$k" 2> "logs/force2-$k.sum"
done
python3 -B src/q30summary.py
