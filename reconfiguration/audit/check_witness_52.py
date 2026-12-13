"""Read the pinned witness and verify a legal length-52 shortest path."""
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
d=json.loads((root/'distance-52-witness.json').read_text())
F={int(i):c for i,c in json.loads((root/'component.json').read_text())['frozen'].items()}
trips=[(a,b,a+b) for a in range(1,208) for b in range(a+1,208-a)]
def check(w):
    assert len(w)==208 and all(c in range(5) for c in w[1:])
    assert all(w[i]==c for i,c in F.items())
    assert not any(w[a]==w[b]==w[c] for a,b,c in trips)
a=[-1]+list(map(int,d['left']))
b=[-1]+list(map(int,d['right']))
check(a);check(b)
assert sum(x!=y for x,y in zip(a,b))==52
assert len(d['single_site_path'])==52
for i in d['single_site_path']:
    assert a[i]!=b[i]
    a[i]=b[i];check(a)
assert a==b
print('VERIFIED distance 52: Hamming lower bound and a 52-move path.')
