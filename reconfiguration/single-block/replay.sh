#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
sha256sum -c SHA256SUMS
run="$(mktemp -d)"
trap 'rm -rf "$run"' EXIT
mkdir -p "$run"/{out,logs}
for f in src data verify_consequences.py;do ln -s "$src"/"$f" "$run"/"$f";done
cp out/{component.json,onebit-4.in} "$run/out/"
cd "$run"
export PYTHONPATH=src
python3 -B src/onebit_inputs.py
cmp out/onebit-4.in "$src/out/onebit-4.in"
c++ -std=c++17 -O3 -march=native -ftrapv src/onebalanced.cc -o ./exhaustive
./exhaustive 207 11 2400000000 0 <out/onebit-4.in >core.log
grep -E '^N 207 mode 11 blocks 4 size 165 result 0 visits 656562289 pruned 21 cpu ' core.log
python3 -B verify_consequences.py
if [[ ${1:-} == '--tables' ]]; then
   python3 -B src/oneblock_count.py >count.log
   cmp count.log "$src/reference/oneblock-count"
   python3 -B src/oneblock_extra.py
   c++ -std=c++17 -O3 -march=native -ftrapv src/forceset.cc -o ./forceset
   for q in B D; do for n in 207 208; do
     ./forceset "$n" <out/forceset-"$q" >logs/forceset-"$q"-"$n"
     diff <(tail -n +2 logs/forceset-"$q"-"$n") <(tail -n +2 "$src"/reference/forceset-"$q"-"$n")
   done; done
   c++ -std=c++17 -O3 -march=native -ftrapv src/oneq.cc -o ./oneq
   ./oneq <out/oneblock-q.in >out/oneq.tsv
   cmp out/oneq.tsv "$src/out/oneq.tsv"
   python3 -B src/oneblock_extra.py tables
fi
echo SINGLE_BLOCK_OBSTRUCTION_VERIFIED
