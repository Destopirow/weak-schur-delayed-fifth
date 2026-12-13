#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
parent=$(dirname "$here")
scratch=$(mktemp -d)
gzip -dc "$here/residuals.gz" >"$scratch/residuals"
python3 -B "$here/check_catalogue.py"
python3 -B "$here/verify.py" "$scratch/residuals"
if [[ ${1-} == --full ]]; then
 "${CXX:-g++}" -std=c++17 -ftrapv -O3 -I "$parent/src" "$here/esingle.cc" -o "$scratch/esingle"
 "$scratch/esingle" >"$scratch/generated" 2>"$scratch/log"
 cmp "$scratch/generated" "$scratch/residuals"
 awk '{print $1,$2,$3,$4,$5}' "$scratch/log" | diff - "$here/case-counts.txt"
 echo 'All geometric and final checks agree.'
fi
