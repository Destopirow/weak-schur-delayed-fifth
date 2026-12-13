"""Independent sanity check of the marked table through a bounded diameter."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys

@lru_cache(None)
def words(D):
    m=len(D)
    pos={x:j for j,x in enumerate(D)}
    rows=[[] for _ in D]
    for i,j in combinations(range(m),2):
        if D[i]+D[j] in pos:
            rows[pos[D[i]+D[j]]].append((i,j))
    def recurse(j,P):
        if j==m:
            yield P
            return
        for bit in ([0] if j==0 else [0,1]):
            if all(P[a]!=bit or P[b]!=bit for a,b in rows[j]):
                yield from recurse(j+1, (*P,bit))
    return list(recurse(0,()))

def main(cap):
    actual=set(); count=0
    for tail in combinations(range(1,cap+1),9):
        if gcd(*tail)!=1:
            continue
        X=(0,*tail)
        count+=1
        idx=defaultdict(list)
        for i,j in combinations(range(10),2):
            idx[X[j]-X[i]].append((i,j))
        omit=[(t,) for t,v in idx.items() if len(v)==2]
        omit+=list(combinations([t for t,v in idx.items() if len(v)==1],2))
        for O in omit:
            D=tuple(sorted(i for i in idx if i not in O))
            for w in words(D):
                fresh=tuple(d for d,c in zip(D,w) if c==0)
                if X[1] in D and X[1] not in fresh:
                    fresh=tuple(d for d,c in zip(D,w) if c==1)
                actual.add((X,tuple(sorted(e for t in O for e in idx[t])),fresh))
    expected={(tuple(X),tuple(map(tuple,E)),tuple(Z)) for X,E,Z in json.loads(Path('10-tables.json').read_text())}
    expected={r for r in expected if r[0][-1]<=cap}
    assert actual==expected,(actual-expected,expected-actual)
    print('bounded direct enumeration',cap,'with',count,'shapes passed:',len(actual),'marked palettes')
if __name__=='__main__': main(int(sys.argv[1]))
