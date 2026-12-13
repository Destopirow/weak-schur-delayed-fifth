#!/usr/bin/env python3
"""Audit all extremal even endings and the 24 admissible odd block orders."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import gzip
import sys

with gzip.open(Path(sys.argv[1]), "rt", encoding="ascii") as f:
    catalog=[s.strip() for s in f if s.strip()]
assert len(catalog) == len(set(catalog)) == 29931
ends=Counter()
for w in catalog:
    assert len(w)==66
    assert [w.index(str(c))+1 for c in range(4)] == [1,3,9,24]
    # Bit vector S_c has bit n for each known halved even position n.
    # For the tail, seeds contribute a precomputed forbidden mask at
    # each n. When adding a tail index j, cross sums with another tail
    # cannot fit, and cross sums with the seed are updated directly.
    S=[0]*5
    for i,c in enumerate(map(int,w),1):
        S[c]|=1<<i
    # Distinctness: remove contributions where n=2i when computing
    # colour restrictions for any new even index n.
    ban=[]
    for n in range(67,72):
        mask=0
        for i in range(n-66,(n+1)//2):
            c=int(w[i-1])
            if w[n-i-1]==w[i-1]:
                mask|=1<<c
        ban.append(mask)
    def visit(s,limits):
        if len(s)==5:
            ends[s]+=1
            return
        i=len(s)
        n=67+i
        for c in range(5):
            if limits[i]>>c&1:
                continue
            nx=limits[:]
            for j in range(i+1,5):
                if S[c]>>(67+j-n)&1:
                    nx[j]|=1<<c
            visit(s+str(c),nx)
    visit("",ban)
assert ends==Counter({'44444':29931,'44044':19944,'44404':11247,'44440':5116,'40444':4878}),ends
colors=(1,3,9,24)
for order in permutations(range(4)):
    odd95=[4]*34
    for c in order:
        odd95 += [c]*colors[c]
    for tail in ends:
        even={67+i:int(c) for i,c in enumerate(tail)}
        # The earlier even sites cannot cause a 4-coloured conflict:
        # 4 is absent; both of the two lengths in every later block
        # are either below first appearance or sum beyond index 66.
        for i,j in combinations(range(1,72),2):
            c=odd95[i-1]
            if odd95[j-1]!=c:
                continue
            delta=j-i
            s=i+j-1
            assert delta<[1,3,9,24,67][c]
            if s<=66:
                assert c==4
            assert even.get(s)!=c
print(sorted(ends.items()))
print('EVEN_WORDS',sum(ends.values()),'ORBITS',sum(ends.values())*24,'LABELLED',sum(ends.values())*24*120)
