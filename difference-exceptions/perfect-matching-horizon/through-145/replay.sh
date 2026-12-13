#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
parent=$(dirname "$here")
d=$(mktemp -d)
for i in 0 1; do
 for key in matching horizon; do
  gzip -dc "$here/${key}145-$i.gz" >"$d/${key}145-$i"
 done
done
gzip -dc "$parent/matching125.txt.gz" >"$d/baseline125"
"${CXX:-g++}" -O3 -std=c++17 -ftrapv "$parent/nonextension.cc" -o "$d/verify"
python3 "$here/check145.py" "$d" "$d/verify" "$d/baseline125"
if [[ ${1-} == --full ]]; then
 "${CXX:-g++}" -O3 -std=c++17 -ftrapv "$parent/matching.cc" -o "$d/geometry"
 "$d/geometry" 145 0 2 >"$d/generated-0" 2>"$d/progress-0" &
 pid=$!
 "$d/geometry" 145 1 2 >"$d/generated-1" 2>"$d/progress-1"
 wait "$pid"
 for i in 0 1; do cmp "$d/generated-$i" "$d/matching145-$i"; done
 echo 'The whole 145-position geometry catalogue agrees byte for byte.'
fi
