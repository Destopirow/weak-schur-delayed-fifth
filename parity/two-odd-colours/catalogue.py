#!/usr/bin/env python3
"""Validate the four-colour catalogue and aggregate the even-colour masks."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from sys import argv
f=Path(argv[1])
W=f.read_text(encoding='ascii').splitlines()
assert len(W)==len(set(W))==29931 # Blanchard–Harary–Reis (2006), Section 6
T=tuple((a-1,b-1,a+b-1) for a,b in combinations(range(1,67),2) if a+b<=66)
tot=Counter()
for w in W:
    assert len(w)==66 and ''.join(dict.fromkeys(w))=='0123'
    assert not any(w[a]==w[b]==w[c] for a,b,c in T)
    for c in '0123':
        tot[''.join('1' if v==c else '0' for v in w)]+=1
assert len(tot)==3029 and sum(tot.values())==4*29931
for w,k in sorted(tot.items()):
    print(w,k)
