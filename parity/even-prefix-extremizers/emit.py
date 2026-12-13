#!/usr/bin/env python3
"""Build the five-colour length-190 instance for 66 four-colour evens."""
import argparse
import gzip
from itertools import combinations
from pathlib import Path

def build(catalogue, output):
    with gzip.open(catalogue,"rt",encoding="ascii") as f:
        records=[w for w in f.read().splitlines() if w.strip()]
    assert len(records)==len(set(records))==29931 and all(len(w)==66 and set(w)==set("0123") for w in records)
    P=[set() for _ in range(66)]
    for w in records:
        for i,c in enumerate(w):
            P[i].add(int(c))
    N=190
    X={(i,c):5*(i-1)+c+1 for i in range(1,N+1) for c in range(5)}
    base=[]
    for i in range(1,N+1):
        base.append([X[i,c] for c in range(5)])
        base.extend([-X[i,c],-X[i,d]] for c,d in combinations(range(5),2))
        if i<=132 and i%2==0:
            base.extend([-X[i,c]] for c in range(5) if c not in P[i//2-1])
            base.extend([-X[i,c],*(X[j,c-1] for j in range(2,i,2))] for c in (1,2,3))
    for i in range(1,N+1):
        for j in range(i+1,N-i+1):
            base.extend([-X[i,c],-X[j,c],-X[i+j,c]] for c in range(5))
    base.append([-X[69,4],-X[67,4],X[136,4]]+[X[2*i-1,4] for i in range(36,96)])
    assert len(base)==47174
    output.write_text("p cnf 950 47174\n"+''.join(' '.join(map(str,C))+' 0\n' for C in base),encoding="ascii")

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('catalogue',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();build(a.catalogue,a.output)
