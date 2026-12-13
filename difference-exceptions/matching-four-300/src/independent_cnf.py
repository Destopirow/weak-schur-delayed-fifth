"""Independent clause order for the reproducible matching-four bound."""
from records6 import tables
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

def groups(W):
    assert len(W)==14502
    return [(0,433)]+[(j,min(1000,len(W)-j)) for j in range(433,len(W),1000)]
def cnf(W):
    n=max(m for m,*_ in W)
    def v(x,c):return 5*(x-1)+1+c
    def gate(x):return 5*n+x
    selectors=list(range(6*n+1,6*n+1+len(W)))
    yield list(reversed(selectors))
    for t,(m,T,S,raw) in zip(selectors,W):
        assert T[0]==0 and T==tuple(sorted(set(T))) and len(T)==10
        assert len(S) in (1,2,3) and S[0]>0 and S==tuple(sorted(set(S)))
        assert gcd(*T,*S)==1 and m==T[-1]+S[-1]<=300
        D=dict(raw)
        assert set(D)=={b-a for a,b in combinations(T,2)}|{x+s for x in T for s in S}
        assert all(D[x+s]==i+2 for i,s in enumerate(S) for x in T)
        yield [gate(m),-t]
        for x,c in sorted(D.items(),reverse=True):
            assert 1<=x<=m and -1<=c<5
            if c==-1:
                for col in (4,3,2):yield [-v(x,col),-t]
            else:yield [v(x,c),-t]
    for a,b in combinations(range(1,n+1),2):
        if a+b<=n:
            for c in range(4,-1,-1):yield [-v(a+b,c),-v(b,c),-v(a,c)]
    for x in range(n,0,-1):
        if x>=2:yield [gate(x-1),-gate(x)]
        yield [v(x,c) for c in range(4,-1,-1)]+[-gate(x)]
        for a,b in combinations(range(5),2):yield [-v(x,b),-v(x,a)]
def main(start,path):
    W=sorted(tables('out/planes6.300'))
    span=dict(groups(W))[start]
    w=W[start:start+span];F=list(cnf(w))
    with Path(path).open('w') as f:
        print('p cnf',6*max(m for m,*_ in w)+span,len(F),file=f)
        for cl in F:print(*cl,0,file=f)
if __name__=='__main__':main(int(sys.argv[1]),sys.argv[2])
