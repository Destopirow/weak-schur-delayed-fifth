#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
root="$PWD"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
: "${DRAT_TRIM:=drat-trim}"
python3 -B - <<'PY'
from itertools import combinations
from pathlib import Path
w=Path('witness-190.txt').read_text().strip()
assert len(w)==190 and set(w)==set('01234')
assert len(set(w[1:132:2]))==4
assert all(not(w[i-1]==w[j-1]==w[i+j-1]) for i,j in combinations(range(1,191),2) if i+j<=190)
print('WITNESS_190_VERIFIED')
PY
g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all supports.cc -o "$tmp/supports"
mkdir "$tmp/pairs"
"$tmp/supports" 65 4 16 "$tmp/pairs" >"$tmp/groups65.txt"
cmp "$tmp/groups65.txt" data/groups65.txt
for j in 0 1; do cmp "$tmp/pairs/$j.pairs" "data/pairs/$j.pairs"; done
python3 -B even191.py ../two-odd-colours/even-66-catalogue.txt.gz "$tmp/evencap-66-191.cnf"
python3 -B emit65.py "$tmp/groups65.txt" "$tmp"
(cd "$tmp"; sha256sum -c "$root/FORMULAS-SHA256SUMS")
sha256sum -c PROOFS-SHA256SUMS
for f in "$tmp"/*.cnf; do
  name="$(basename "$f" .cnf)"
  printf '%s: ' "$name"
  gzip -dc "out/$name.core.gz" | "$DRAT_TRIM" "$f" -I -w -U >"$tmp/drat.log"
  tr -d '\r' <"$tmp/drat.log" | grep '^s VERIFIED'
done
echo EVEN_DELAY_PROOFS_VERIFIED
