#!/usr/bin/env python3
"""Build a bipartite-palette relaxation shared by starts 6 and 10."""
from itertools import combinations
from pathlib import Path
import sys
m,output=map(Path,sys.argv[1:])
marginal=[set() for _ in range(64)]
for line in m.read_text(encoding='ascii').splitlines():
    _,H=line.split(); assert len(H)==64
    for i,h in enumerate(H):
        marginal[i].update(c for c in range(4) if int(h,16)&(1<<c))
first=lambda i,c: 4*(i-1)+c+1
omega=lambda j,c: 256+5*j+c+1
tr=[]; n=64
for i in range(1,n+1):
    A=[first(i,c) for c in range(4)]
    tr.append(A)
    tr.extend([-a,-b] for a,b in combinations(A,2))
    tr.extend([-first(i,c)] for c in range(4) if c not in marginal[i-1])
    tr.extend([-first(i,c),*(first(j,c-1) for j in range(1,i))] for c in (1,2,3))
for x,y in combinations(range(1,n+1),2):
    if x+y<=n:tr.extend([-first(x,c),-first(y,c),-first(x+y,c)] for c in range(4))
signed=[z for z in range(-262,263) if z%4==1]
odd=[abs(x) for x in signed]
assert len(odd)==131 and sorted(odd)==list(range(1,262,2))
for j,p in enumerate(odd):
    A=[omega(j,c) for c in range(5)]
    tr.append(A);tr.extend([-a,-b] for a,b in combinations(A,2))
fixed6=set(range(6,263,4));fixed10=set(range(10,267,4))
H=fixed6&fixed10
assert H==set(range(10,263,4))
for a,b in combinations(range(len(odd)),2):
    lag=(signed[b]-signed[a])//4
    assert lag==b-a
    if lag<=n:
        assert ((odd[a]+odd[b]) if signed[a]*signed[b]<0 else abs(odd[a]-odd[b]))==4*lag
        assert odd[a]!=odd[b]
        tr.extend([-first(lag,c),-omega(a,c),-omega(b,c)] for c in range(4))
    if {odd[a]+odd[b],abs(odd[a]-odd[b])}&H:
        tr.append([-omega(a,4),-omega(b,4)])
assert len(tr)==37521 and max(abs(x) for C in tr for x in C)==911
with output.open('w',encoding='ascii') as f:
    print('p cnf 911 37521',file=f)
    for C in tr:print(*C,0,file=f)
