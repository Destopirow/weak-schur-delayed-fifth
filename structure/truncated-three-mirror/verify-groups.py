"""Optional exact replay against the five pinned public catalogues."""
from functools import reduce
import gzip, hashlib, operator
from pathlib import Path

BLOBS = {62:"8d7a36c92c9df6c78da3b605a9c3865ec0860de4",63:"8622118d9260e473274b30fe7913f78a224653d3",64:"93493572736a33f974b79eb0e18434bbf9e0d38f",65:"cd2d738e855d6cc5e718b9ffddc5970c04c4e57e"}
R={}
for m in range(62,66):
    b=Path(f"group{m}" if m<65 else "groups65.txt").read_bytes()
    assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==BLOBS[m]
    R[m]=[(int(c),tuple(int(d,16) for d in s)) for c,s in
          (l.split() for l in b.decode("ascii").splitlines())]
    assert all(len(z)==m for c,z in R[m])

def count(a,m):
    total=0
    for n,z in R[m]:
        S=z[a-1:2*a]
        common=reduce(operator.and_,S,15)
        if common:
            assert common in {1,2,4,8} and all(x==common for x in S)
            total+=n
    return total

raw=Path("even-66-catalogue.txt.gz").read_bytes()
assert hashlib.sha256(raw).hexdigest()=="b654f21ab8c3ddb0ff58099f7746c39ef7b8a511e3498566e73eb3d1f528adf7"
W=gzip.decompress(raw).decode("ascii").splitlines()
assert len(set(W))==len(W)==29931 and all(len(w)==66 and w[:2]=="00" for w in W)
assert not any(len(set(w[8:18]))==1 for w in W)

for a,m,answer in ((2,62,24),(3,63,78),(8,63,32),(9,65,10057)):
    assert count(a,m)==answer
    if m<65: assert count(a,m+1)==0
    print(a,m,answer)
assert all(count(a,62)==0 for a in range(4,8))
Z=[z for _,z in R[64] if all((1<<int(c)) & z[i] for i,c in enumerate("00101110"))]
assert len(Z)==10
assert all(z[:10]==tuple(1<<int(c) for c in "0010111022") for z in Z)
print("W64 projection group count:",len(Z))
