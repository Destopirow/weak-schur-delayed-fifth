#!/bin/sh
# Requires POSIX sh, GNU C++17, Python 3, gzip, and DRAT-trim on PATH or DRAT.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
DRAT="${DRAT:-drat-trim}"
export DRAT
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
g++ -O3 -std=c++17 -march=native -ftrapv catalog.cc -o "$work/catalog"
g++ -O3 -std=c++17 -march=native -ftrapv box.cc -o "$work/box"
g++ -O3 -std=c++17 -march=native -ftrapv late.cc -o "$work/late"
g++ -O3 -std=c++17 -march=native -ftrapv late-literal.cc -o "$work/literal"
"$work/catalog" 65 16 | cmp - group65
"$work/box" 60 16 18 4000000000 | cmp - W60.tbl
"$work/box" 61 16 18 4000000000 | cmp - W61.tbl
"$work/late" 73 60 2 1350000000 | grep 'result 0'
"$work/literal" 73 900000000 60 2 | grep 'result=0'
python3 -B verifyAP61.py
