#!/usr/bin/env bash
set -euo pipefail
s=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
d=$(mktemp -d)
mkdir -p "$d/replay/out"
cp "$s"/{tens207.py,census_input.py,census.cc,verify.py} "$d/replay/"
cp "$s/../component.json" "$d/"
cd "$d/replay"
python3 -B tens207.py
python3 -B census_input.py > out/input.txt
"${CXX:-g++}" -std=c++17 -O3 -ftrapv census.cc -o out/census
for c in 0 1 2; do out/census "$c" <out/input.txt >"out/census-$c.tsv"; done
cmp out/census-0.tsv "$s/out/census.tsv"
cat out/census-{1,2}.tsv | cmp - out/census-0.tsv
python3 -B verify.py
echo "Replay output: $d"
