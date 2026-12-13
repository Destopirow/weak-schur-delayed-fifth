#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
d=$(mktemp -d)
mkdir -p "$d/src" "$d/out" "$d/logs"
cp "$here"/src/* "$d/src/"
cd "$d"
for n in atlas_stage families planes; do
 "${CXX:-g++}" -O3 -std=c++17 -ftrapv src/$n.cc -o out/$n
done
if [ "${1-}" = --full ]; then
 python3 -B src/atlas_words.py 6 >out/six.words
 test "$(wc -l <out/six.words)" = 2074
 awk '{print > ("out/cores-" NR%3)}' out/six.words
 printf '%s\n' 0 1 2 |
  xargs -P 3 -I@ sh -c 'out/atlas_stage 6 <"out/cores-$1" >"out/raw-$1" 2>"logs/cores-$1.log"' sh @
 test "$(cat out/raw-{0,1,2} | wc -l)" = 1205074
 cat out/raw-{0,1,2} | out/families >out/families6
 cmp out/families6 <(gzip -dc "$here/out/families6.gz")
else
 gzip -dc "$here/out/families6.gz" >out/families6
fi
test "$(wc -l <out/families6)" = 38056
for N in 208 300; do
 out/planes "$N" 1000000 <out/families6 >"out/planes6.$N"
 cmp "out/planes6.$N" <(gzip -dc "$here/out/planes6.$N.gz")
done
echo "Geometry replay: $d"
