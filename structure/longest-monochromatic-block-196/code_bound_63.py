#!/usr/bin/env python3
"""Reconstruct the distance-code formula, and verify a sharp lower witness."""
from itertools import combinations
from pathlib import Path
import sys
p,m=63,65
source,out=map(Path,sys.argv[1:])
counts=[]
pal=[0]*p
for line in source.read_text().splitlines():
    n,b=line.split()
    assert len(b)==p
    counts.append(int(n))
    for i,v in enumerate(b):pal[i]|=int(v,16)
assert counts and all(0<x<16 for x in pal)
def x(i,c):return 4*(i-1)+c+1
F=[]
for i in range(1,p+m+1):
    F.append([x(i,c) for c in range(4)])
    F.extend([-x(i,a),-x(i,b)] for a,b in combinations(range(4),2))
    if i<=p:
        F.extend([-x(i,c)] for c in range(4) if not ((pal[i-1]>>c)&1))
        F.extend([-x(i,c),*(x(j,c-1) for j in range(1,i))] for c in range(1,4))
for i in range(1,p+1):
    for j in range(i+1,p+1-i):F.extend([-x(i,c),-x(j,c),-x(i+j,c)] for c in range(4))
for i,j in combinations(range(1,m+1),2):
    if j-i>p:continue
    F.extend([-x(j-i,c),-x(p+i,c),-x(p+j,c)] for c in range(4))
with out.open('w',encoding='ascii') as o:
    print('p cnf',4*(p+m),len(F),file=o)
    for C in F:print(*C,0,file=o)
