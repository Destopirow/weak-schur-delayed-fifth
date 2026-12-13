#!/usr/bin/env python3
"""The row for each bit mask contains multiplicity and coefficients 1..alpha."""
from collections import Counter
from sys import argv
total=Counter({0:29931}) # all odds given the exclusive colour, one per even seed
words=set()
weight=0
with open(argv[1],encoding='ascii') as f:
    for line in f:
        word,m,*coef=line.split()
        assert len(word)==66 and set(word)<={'0','1'} and word not in words
        words.add(word); m=int(m); weight+=m
        assert m>0 and int(coef[0])==67 and int(coef[-1])>0
        for k,v in enumerate(coef,1):
            total[k]+=m*int(v)
assert len(words)==3029 and weight==4*29931
print('B-odds orbits')
for k,c in sorted(total.items()):
    print(k,c)
print('orbits',sum(total.values()))
print('labelled',120*sum(total.values()))
