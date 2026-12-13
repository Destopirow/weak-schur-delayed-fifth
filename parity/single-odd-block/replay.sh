#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
verify() {
  python3 -B emit.py "$1" "$2" "$tmp/test.cnf"
  gzip -dc "proof/$3.rup.gz" | "${DRAT_TRIM:-drat-trim}" "$tmp/test.cnf" -w -I -U >"$tmp/proof.log"
  tr -d '\r' <"$tmp/proof.log" | grep '^s VERIFIED'
}
verify 3 20 oddrun3.20
verify 4 51 oddrun4.51
verify 5 142 run5-142
python3 -B - <<'PY'
from itertools import combinations,groupby
from pathlib import Path
for k,n in [(3,19),(4,50),(5,142)]:
    w=Path(f'witness-{n}.txt').read_text().strip()
    assert len(w)==n and set(w)==set("01234"[:k])
    C=[c for c,_ in groupby(w[::2])]
    assert len(C)==len(set(C))
    assert all(not(w[x-1]==w[y-1]==w[x+y-1]) for x,y in combinations(range(1,n+1),2) if x+y<=n)
PY
python3 -B count.py ../two-odd-colours/even-66-catalogue.txt.gz
echo ODD_BLOCKS_VERIFIED
