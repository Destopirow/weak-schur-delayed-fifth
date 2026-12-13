#!/usr/bin/env python3
"""Generate the overlap CNF with an adaptive even prefix and odd erasures."""
from itertools import combinations
from pathlib import Path
import argparse

def write(n, h, path):
    m, l = (n+1)//2, n//2
    u=67
    assert 24 <= l <= m <= u
    I=range(1,u+1)
    X={(i,c):5*(i-1)+c+1 for i in I for c in range(5)}
    E={i:7*u+i for i in I}
    B={i:5*u+i for i in I}
    Z={i:6*u+i for i in I}
    palette={i:[X[i,c] for c in range(5)] for i in I}
    head,odd=[],[]
    for i in I:
        # E_i means the ith even is present. Keep at least l evens,
        # and only extend while candidate odd colour 1 is not yet seen.
        head.append([-E[i],*palette[i]])
        head.extend([-a,E[i]] for a in palette[i])
        head.extend([-a,-b] for a,b in combinations(palette[i],2))
        head.extend([-X[i,c],*(X[j,c-1] for j in range(1,i))] for c in (1,3,4))
        if i>1:
            head.append([-E[i],E[i-1]])
        if i==l:
            head.append([E[i]])
        if i>l:
            head.extend([-E[i],-X[j,1]] for j in range(1,i))
    for i,j in combinations(I,2):
        if i+j<=u:
            head.extend([-X[i,c],-X[j,c],-X[i+j,c]] for c in range(5))
        # Keep the first m odd positions, then keep one odd per even
        # beyond m. Absent evens have all their colour predicates false.
        for k in (j-i,i+j-1):
            if k>u:
                continue
            guard=[] if j<=m else [-E[j]]
            odd.append([*guard,-X[k,0],Z[i],Z[j],B[i],B[j]])
            odd.append([*guard,-X[k,1],Z[i],Z[j],-B[i],-B[j]])
    for c in (0,1):
        head.append([X[i,c] for i in I])
    for step in range(1,l//24+1):
        head.append([X[i*step,c] for i in range(1,25) for c in (0,1)])
    for step in range(1,l//9+1):
        head.extend([X[i*step,c] for i in range(1,10) for c in C] for C in combinations(range(5),3))
    odd.extend([-Z[i] for i in selection] for selection in combinations(I,h+1))
    with path.open('w',encoding='ascii') as f:
        print('p cnf', 8*u, len(head)+len(odd), file=f)
        for clause in head+odd:
            print(*clause, 0, file=f)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('N',type=int); p.add_argument('h',type=int); p.add_argument('path',type=Path)
    a=p.parse_args()
    write(a.N,a.h,a.path)
