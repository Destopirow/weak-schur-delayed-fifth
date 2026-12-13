#!/usr/bin/env python3
"""Check all 65-even-prefix branches with fifth label at the 66th even."""
from itertools import combinations
from pathlib import Path
import argparse

def build(path, target):
    rows=[]
    for line in path.read_text().splitlines():
        count,w = line.split()
        rows.append((int(count),tuple(int(c,16) for c in w)))
    assert len(rows)==7 and sum(n for n,_ in rows)==574939 and all(len(w)==65 for _,w in rows)
    allowed=[set().union(*(set(c for c in range(4) if (w[i]>>c)&1) for _,w in rows)) for i in range(65)]
    X={(i,c):5*(i-1)+c+1 for i in range(1,192) for c in range(5)}
    clauses=[]
    for i in range(1,192):
        A=[X[i,c] for c in range(5)]
        clauses.append(A)
        clauses.extend([-a,-b] for a,b in combinations(A,2))
        if i<=130 and i%2==0:
            clauses.extend([-X[i,c]] for c in range(5) if c not in allowed[i//2-1])
            clauses.extend([-X[i,c],*(X[j,c-1] for j in range(2,i,2))] for c in range(1,4))
    for i in range(1,192):
        for j in range(i+1,192-i):
            clauses.extend([-X[i,c],-X[j,c],-X[i+j,c]] for c in range(5))
    for k,(_,g) in enumerate(rows):
        local=[[-X[2*i,c]] for i,z in enumerate(g,1) for c in range(4) if not (z>>c)&1]
        C=clauses+local+[[X[132,4]]]
        tag='even'
        if k<2:
            tag='evenlook'
            def lift(num):
                q,r=divmod(num-1,5)
                return 5*(2*(q+1)-1)+r+1
            with open(path.parent/'pairs'/f'{k}.pairs') as f:
                for line in f:
                    i,j=map(int,line.split())
                    assert lift(j)<=955
                    C.append([-lift(i),-lift(j)])
        (target/f'{tag}-191-65-{k}.cnf').write_text(f'p cnf 955 {len(C)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in C),encoding='ascii')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("groups",type=Path);p.add_argument("target",type=Path)
    a=p.parse_args();build(a.groups,a.target)
