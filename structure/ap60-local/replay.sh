#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
DRAT="${DRAT:-drat-trim}"
export DRAT
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
g++ -O3 -std=c++17 -march=native -ftrapv box.cc -o "$work/box"
g++ -O3 -std=c++17 -march=native -ftrapv late.cc -o "$work/late"
g++ -O3 -std=c++17 -march=native -ftrapv late-literal.cc -o "$work/late-literal"
"$work/box" 58 16 18 4000000000 | cmp - W58.tbl
"$work/late" 69 60 1 1100000000 | grep 'result 0'
"$work/late-literal" 69 900000000 60 1 | grep 'result=0'
python3 -B verify58.py 61 A B C00 C01 C10 C11
python3 -B lower58.py
