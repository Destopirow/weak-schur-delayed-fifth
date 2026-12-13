#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
d=$(mktemp -d)
cd "$d"
for f in earliest binary count; do
 "${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra "$here/$f.cc" -o "./$f"
done
./earliest 80 > shapes
test "$(wc -l <shapes)" = 718
./binary <shapes > candidates
cmp candidates "$here/candidates.txt"
./count <candidates | tee exact
printf '77 4 9 0\n80 7 33 301861160\n' | diff - <(cut -d' ' -f1-4 exact)
python3 - "$here/witness.txt" <<'PY'
from pathlib import Path
from sys import argv
X = [7,11,13,16,17,22,26,32,41,47]
c = [-1] + list(map(int, Path(argv[1]).read_text().strip()))
assert len(c) == 81 and set(c[1:]) == set(range(5))
assert all(c[x] != c[y] or c[x] != c[x+y] for x in range(1,81) for y in range(x+1,81-x))
assert all(c[x+s] == col for x in X for s,col in zip([0,7,33],[2,3,4]))
assert c[1] == 0
found = [(x,y) for i,x in enumerate(X) for y in X[i+1:] if c[y-x] >= 2]
assert found == [(7,47),(11,22),(13,26),(16,32),(17,41)]
print("All sums, translates, and matching edges verified.")
PY
