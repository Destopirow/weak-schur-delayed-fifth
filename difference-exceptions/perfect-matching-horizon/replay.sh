#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
d=$(mktemp -d)
cd "$d"
gzip -dc "$here/matching125.txt.gz" >archived
gzip -dc "$here/horizon125.txt.gz" >horizons
"${CXX:-g++}" -O3 -std=c++17 "$here/nonextension.cc" -o counter
python3 "$here/check.py" archived horizons ./counter
if [[ ${1-} == --simple ]]; then
 "${CXX:-g++}" -O3 -std=c++17 "$here/geometry.cc" -o geometry
 "${CXX:-g++}" -O3 -std=c++17 "$here/binary.cc" -o binary
 ./geometry 125 | ./binary >regenerated
elif [[ ${1-} == --independent ]]; then
 "${CXX:-g++}" -O3 -std=c++17 "$here/atlas.cc" -o atlas
 ./atlas 125 >regenerated
else
 "${CXX:-g++}" -O3 -std=c++17 "$here/matching.cc" -o geometry
 ./geometry 125 >regenerated
fi
python3 - <<'PY'
def normalize(fname):
    ret = []
    for row in open(fname):
        a,b,*y = map(int,row.split())
        assert len(y)==10
        pairs=tuple(sorted(zip(y[::2],y[1::2])))
        ret.append((a,b,pairs))
    assert len(ret)==len(set(ret))==5884
    return sorted(ret)
assert normalize("regenerated") == normalize("archived")
print("All 5,884 regenerated matchings agree with the data.")
PY
