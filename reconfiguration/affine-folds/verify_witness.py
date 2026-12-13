"""Verify the prescribed palettes, parameter count and 201 witness."""
from hashlib import sha256
from math import gcd
from pathlib import Path
import json

raw = Path("component.json").read_bytes()
assert sha256(raw).hexdigest() == "18de44148c02c562b44599e9e386dd8b07a95b5fb409b0d4f38a2e9aa0a017aa"
p = json.loads(raw)
assert len(p["frozen"]) == 145
D = {int(k): {v} for k, v in p["frozen"].items()}
assert not D.keys() & set(map(int,p["movable"]))
D.update({int(k): set(v) for k, v in p["movable"].items()})
assert set(D) == set(range(1,208))
assert all(d and d <= set(range(5)) for d in D.values())
assert [sum(1<<c for c in D[j]) for j in range(1,208)] == list(map(int, Path("palettes.txt").read_text().split()))

def check(M,u,v,n,file,exceptions):
    assert gcd(M,u) == 1 and 0 < 2*u < M
    word = [-1, *map(int,Path(file).read_text().strip())]
    assert len(word) == n+1
    bad=[]
    for i in range(1,n+1):
        r = (u*i+v)%M
        available = D.get(r,set()) | D.get(M-r,set()) if r else set(range(5))
        if word[i] not in available:bad.append(i)
        assert all(not word[i]==word[j]==word[i-j] for j in range(1,(i+1)//2)), i
    assert bad==exceptions
    if n==202:assert word[202]==4
check(220,109,0,201,"witness-201.txt",[])
check(220,109,0,202,"witness-one-exception-202.txt",[202])
check(263,1,55,134,"witness-pure-shift-134.txt",[])
assert sum(M*sum(gcd(M,u)==1 for u in range(1,(M+1)//2))-1
           for M in range(208,416)) == 6365971
print("All three witnesses, input palettes, and 6,365,971 cases verified")
