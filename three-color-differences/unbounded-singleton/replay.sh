#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
scratch=$(mktemp -d)
cd "$scratch"
for f in onering twofree ninering_fast check_end; do
 "${CXX:-g++}" -std=c++17 -O3 -ftrapv "$here/src/$f.cc" -o "$f"
done
python3 -B "$here/src/check_equations.py"
python3 -B "$here/src/chain30.py" >chain.log
grep -E '^summary 29 5427 0 ' chain.log
gzip -dc "$here/pack-rays.gz" >pack-rays
test "$(wc -l <pack-rays)" = 1892
./onering <pack-rays >onering.out 2>onering.log
test ! -s onering.out
grep -E 'rows=1892 scales=156492 .* closed=139 bad=0 ' onering.log
./twofree >twofree.out 2>twofree.log
test ! -s twofree.out
grep -E '^586 [0-9]+ 4 0 ' twofree.log
./ninering_fast >residuals 2>nine.log
test "$(wc -l <residuals)" = 1037
cmp residuals <(gzip -dc "$here/residuals.gz")
test "$(./check_end <residuals 2>colour-progress.log)" = '1037 181723 252'
echo 'All four unbounded singleton cases verified.'
