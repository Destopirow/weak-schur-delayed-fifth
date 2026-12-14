#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
sha256sum -c SHA256SUMS
run="$(mktemp -d)"
trap 'rm -rf "$run"' EXIT
c++ -std=c++17 -O3 -march=native -ftrapv onegap.cc -o "$run/census"
"$run/census" 4 101 0 68000000000 107 >"$run/result"
grep -E '^k=4 n=101 branch=0 complete=1 visits=39606492758 ' "$run/result"
diff <(grep -E '^count|^witness' reference/census.log) <(grep -E '^count|^witness' "$run/result")
python3 -B check_consequences.py "$run/result"
echo ANY_ONE_HOLE_CENSUS_VERIFIED
