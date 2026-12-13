#!/usr/bin/env python3
"""Generate CNF forbidding two-colour odd prefixes after at most one deletion."""
import argparse
import itertools
from pathlib import Path

def clauses(N, U):
    M = (N + 1) // 2
    assert N // 2 >= U >= 24
    X = {(i,c): 5*(i-1)+c+1 for i in range(1,U+1) for c in range(5)}
    # One-hot colours and an order of first appearance independently in {0,1}
    # and {2,3,4}. At U >= 67 all five colours necessarily appear.
    for i in range(1,U+1):
        yield tuple(X[i,c] for c in range(5))
        for x,y in itertools.combinations((X[i,c] for c in range(5)),2):
            yield (-x,-y)
        for c in (1,3,4):
            yield (-X[i,c], *(X[j,c-1] for j in range(1,i)))
    # Distinct summands on the even subsequence divided by 2.
    for i in range(1,U+1):
        for j in range(i+1,U-i+1):
            for c in range(5):
                yield (-X[i,c],-X[j,c],-X[i+j,c])
    # The short subprogression occupancy clauses follow from WS(4)=66,
    # WS(3)=23, WS(2)=8.
    for c in (0,1):
        yield tuple(X[i,c] for i in range(1,min(U,67)+1))
    for d in range(1,U//24+1):
        yield tuple(X[d*i,c] for i in range(1,25) for c in (0,1))
    for d in range(1,U//9+1):
        for colors in itertools.combinations(range(5),3):
            yield tuple(X[d*i,c] for i in range(1,10) for c in colors)
    # b is the colour of odd 2i-1, z indicates the point to ignore.
    for i,j in itertools.combinations(range(1,M+1),2):
        bi,bj=5*U+i,5*U+j
        zi,zj=5*U+M+i,5*U+M+j
        yield (-zi,-zj)
        for d in (j-i,i+j-1):
            if d <= U:
                yield (-X[d,0],zi,zj,bi,bj)
                yield (-X[d,1],zi,zj,-bi,-bj)

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("N",type=int)
    p.add_argument("U",type=int)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    f=list(clauses(a.N,a.U))
    a.output.write_text(f'p cnf {5*a.U+2*((a.N+1)//2)} {len(f)}\n'+''.join(' '.join(map(str,cl))+' 0\n' for cl in f),encoding='ascii')
