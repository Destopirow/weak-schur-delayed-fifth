#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
d=$(mktemp -d)
mkdir "$d"/{src,out,logs}
cp "$here"/src/* "$d/src/"
cd "$d"
"${CXX:-g++}" -O3 -std=c++17 -ftrapv src/atlas_stage.cc -o out/atlas_stage
python3 -B src/atlas_words.py 7 >out/atlas7.words
test "$(wc -l <out/atlas7.words)" = 6758
out/atlas_stage 7 <out/atlas7.words >out/stage7.raw 2>logs/stage7.sum
test "$(wc -l <out/stage7.raw)" = 501
python3 -B src/purge7.py prepare 643
cmp out/catalog7-643.json "$here/out/catalog7-643.json"
echo 'Identical 1,410-case catalogue regenerated.'
echo "Logs and raw planar records: $d"
