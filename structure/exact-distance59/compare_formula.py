#!/usr/bin/env python3
"""Independently reconstruct all input clauses from W59 supports."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
if not __debug__: sys.exit('Assertions must remain enabled.')
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
table=path/'W59.tbl'
n,m=59,int(sys.argv[2]) if len(sys.argv)>2 else 61
V=[[4*i+c+1 for c in range(4)]for i in range(n+m)]
groups=[]
for line in table.read_text().splitlines():
    op,x,y,*rest=line.split()
    if op=='G':
        assert len(rest)==1
        k,w=int(x),int(y)
        s=tuple(int(i,16) for i in rest[0])
        assert len(s)==n and all(0<a<16 for a in s)
        fixed=[q.bit_length()-1 for q in s[:16]]
        assert all(d.bit_count()==1 for d in s[:16])
        assert k==sum(c*4**(15-z) for z,c in enumerate(fixed))
        groups.append((k,w,s,set()))
    else:
        assert op=='P' and not rest and groups
        u,v=int(x),int(y)
        assert 1<=u<v<=4*n and (u-1)//4<(v-1)//4
        assert (u,v) not in groups[-1][3]
        groups[-1][3].add((u,v))
assert len({g[0] for g in groups})==len(groups)==307
assert sum(g[1] for g in groups)==773410999
S=set();J=set()
for _,_,s,forbidden in groups:
    R=[{v for c,v in enumerate(row) if mask & (1<<c)}for row,mask in zip(V,s)]
    Rf=set().union(*R)
    S|=Rf
    assert all(x in Rf and y in Rf for x,y in forbidden)
    J|={(x,y) for i,j in combinations(range(n),2) for x in R[i] for y in R[j] if (x,y) not in forbidden}
emit=Counter()
def add(*row):
    emit[tuple(sorted(row))]+=1
for i,row in enumerate(V):
    add(*row)
    for x,y in combinations(row,2): add(-x,-y)
    if i<n:
        for c in range(1,4):
            add(-row[c],*(a[c-1] for a in V[:i]))
singles=0
for x in range(1,4*n+1):
    if x not in S:
        add(-x);singles+=1
pairs=0
for x,y in combinations(sorted(S),2):
    if (x-1)//4 != (y-1)//4 and (x,y) not in J:
        add(-x,-y);pairs+=1
for i in range(1,n+1):
    for j in range(i+1,n+1-i):
        for c in range(4):
            add(-V[i-1][c],-V[j-1][c],-V[i+j-1][c])
for i in range(n,n+m):
    for j in range(i+1,min(n+m,i+n+1)):
        for c in range(4):
            add(-V[i][c],-V[j][c],-V[j-i-1][c])
with (path/f's59-{m}-0.cnf').open() as f:
    assert f.readline().split()==['p','cnf',str(4*(n+m)),str(sum(emit.values()))]
    ref=Counter()
    for line in f:
        t=list(map(int,line.split()))
        assert t[-1]==0 and 0 not in t[:-1]
        ref[tuple(sorted(t[:-1]))]+=1
assert singles==10 and pairs==917
assert emit==ref,(sum(emit.values()),sum(ref.values()),(emit-ref).most_common(8),(ref-emit).most_common(8))
print('PASS:',sum(emit.values()),'clauses independently reconstructed, including 10 unsupported singles and 917 unsupported pairs.')
