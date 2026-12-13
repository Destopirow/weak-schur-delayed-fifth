#!/usr/bin/env python3
"""Independently count the length-194 and length-195 AP extremizers."""
from collections import Counter
from pathlib import Path
from itertools import combinations
import sys
p,q=map(Path,sys.argv[1:])
prefix=p.read_text().splitlines()
code=q.read_text().splitlines()
assert len(prefix)==len(set(prefix))==29931
assert len(code)==len(set(code))==9084
U=(1<<len(prefix))-1
A=[[0]*4 for _ in range(67)]
for j,w in enumerate(prefix):
    assert len(w)==66 and ''.join(dict.fromkeys(w))=='0123'
    for i,c in enumerate(w,1):
        A[i][int(c)]|=1<<j
ok={}
for z in (68,69):
    L=[U]*4
    for i,j in combinations(range(1,67),2):
        if i+j!=z:continue
        for c in range(4):
            L[c]&=~(A[i][c]&A[j][c])
    assert all(not L[c] for c in range(1,4))
    ok[z]=L[0]
S=[ok[68],ok[69]]
mask_counts=[(U&~(S[0]|S[1])).bit_count(),(S[0]&~S[1]).bit_count(),(S[1]&~S[0]).bit_count(),(S[0]&S[1]).bit_count()]
assert mask_counts==[6854,3133,18199,1745]
N=[0,0];support=[0,0];upper=[0,0];witness=[None,None]
for v in code:
    assert len(v)==60
    F=U
    for c in range(4):
        B=[i for i,z in enumerate(v) if int(z)==c]
        for d in {j-i for i,j in combinations(B,2)}:
            F&=~A[d][c]
    for i,a in enumerate((F,F&ok[68])):
        if a:
            N[i]+=a.bit_count()
            support[i]|=a
            upper[i]+=1
            if witness[i] is None:
                x=prefix[(a&-a).bit_length()-1]+('40'+'4'*67 if i else '4'*68)+v
                assert len(x)==194+i and all(not(x[a-1]==x[b-1]==x[a+b-1]) for a,b in combinations(range(1,len(x)+1),2) if a+b<=len(x))
                witness[i]=x
assert N==[32714496,7770444]
assert list(map(int.bit_count,support))==[19704,4878]
assert upper==[4584,4584]
print('PERMUTATION_ORBITS',*N,'LABELLED',*(120*n for n in N))
print('MARGINAL_CANDIDATES_AT_68_AND_69',mask_counts)
for i,w in enumerate(witness):print(194+i,w)
