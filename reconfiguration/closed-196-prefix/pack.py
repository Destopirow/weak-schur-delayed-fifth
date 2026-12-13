#!/usr/bin/env python3
"""Build the six counting problems directly from the proven exact palettes."""
import json
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import sys
p,out=map(Path,sys.argv[1:])
D=[set()]+[set(map(int,s)) for s in p.read_text().splitlines()]
assert len(D)==197 and sum(len(z)==1 for z in D)==125
T=[(a,b,a+b) for a,b in combinations(range(1,197),2) if a+b<=196]
working=[z.copy() for z in D];layers=[]
while any(len(z)>1 for z in working):
    candidates={i:z.copy() for i,z in enumerate(working) if len(z)>1}
    for t in T:
        for i in t:
            if i in candidates:
                j,k=[r for r in t if r!=i]
                candidates[i]-=working[j]&working[k]
    step={i:min(z) for i,z in candidates.items() if z}
    assert step
    for i,c in step.items():working[i]={c}
    layers.append(step)
assert [len(s) for s in layers]==[66,2,2,1]
normal=[-1]+[next(iter(z)) for z in working[1:]]
special=[50,56,53,196,193]
main=layers[0]
assert set(special)==set().union(*map(set,layers[1:]))
states=[(i,c) for i in sorted(main) for c in sorted(D[i]) if c!=normal[i]]
assert len(states)==115
pos={v:1<<k for k,v in enumerate(states)}
same={pos[u]|pos[v] for u,v in combinations(states,2) if u[0]==v[0]}
cases=[]
for S in product(*(sorted(D[i]) for i in special)):
    adjusted=D.copy()
    for i,c in zip(special,S):adjusted[i]={c}
    banned=same.copy()
    for T0 in T:
        for c in set.intersection(*(adjusted[i] for i in T0)):
            assert all(normal[i]!=c for i in T0 if i in main)
            banned.add(sum(pos[i,c] for i in T0 if i in main))
    if 0 in banned:continue
    dead=sum(b for b in banned if b.bit_count()==1)
    def delete_superset(b):
        return b.bit_count()==3 and any((b-(1<<k)) in banned for k in range(115) if (1<<k)&b)
    H=sorted(b for b in banned if not b&dead and not delete_superset(b))
    active=((1<<len(states))-1)^dead
    cases.append((''.join(map(str,S)),active,H))
    print(S,active.bit_count(),dict(Counter(b.bit_count() for b in H)))
seq=['00110','02110','02100','02101','02001','12001']
assert sorted(x for x,_,_ in cases)==sorted(seq)
assert all(sum(c!=d for c,d in zip(x,y))==abs(i-j) for i,x in enumerate(seq) for j,y in enumerate(seq))
meta=dict(D=[sorted(z) for z in D],normal=normal,S=special,X=states,cases=cases)
out.mkdir(parents=True,exist_ok=True)
(out/'middlepoly.json').write_text(json.dumps(meta)+'\n')
with (out/'middlepoly.hg').open('w') as o:
    print(len(states),len(cases),file=o)
    for i,c in states:print(i,c,normal[i],file=o)
    for name,mask,E in cases:
        print(name,len(E),mask>>64,mask&((1<<64)-1),file=o)
        for b in E:print(b>>64,b&((1<<64)-1),file=o)
