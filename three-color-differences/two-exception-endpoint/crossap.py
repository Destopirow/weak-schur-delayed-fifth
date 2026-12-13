"""Use the crossing arithmetic-progression lemma for a shorter replay."""
from itertools import combinations
from math import gcd
from verify import E,C,F,numerical

def independent(S,P):
    return all(y-x not in P for x,y in combinations(S,2))

def capacities():
    for k,(Eset,A) in enumerate(zip(E,C)):
        sizes=[{i:[t for t in combinations(Eset,i) if independent(t,P)] for i in (3,4,5)} for P in (A,F)]
        assert sizes[0][4]==[(9,12,15,18)]
        assert sizes[1][4]==([] if k==0 else [(9,10,18,20)])
        assert not sizes[0][5] and not sizes[1][5]
        for i in (0,1):
            for subset in sizes[i][4]:
                assert not any(set(subset).isdisjoint(t) for t in sizes[1-i][3])
        print('block',k, 'four-point allowable subsets:',[s[4] for s in sizes],flush=True)

def ratios(i,j):
    symbolic=[(x,0) for x in E[i]]+[(0,x) for x in E[j]]
    R=set()
    for a,b,c in combinations(symbolic,3):
        if sum(x[0]>0 for x in (a,b,c)) in (0,3):
            continue
        for m,x,y in [(a,b,c),(b,a,c),(c,a,b)]:
            s=2*m[0]-x[0]-y[0];t=2*m[1]-x[1]-y[1]
            assert s or t
            if s*t<0:
                g=gcd(s,t)
                R.add((abs(t)//g,abs(s)//g))
    return symbolic,R

def run():
    capacities()
    for k,(a,b) in enumerate([(0,0),(0,1),(1,1)]):
        symbolic,R=ratios(a,b)
        tested=nodes=0
        for u,v in sorted(R):
            count=numerical(a,b,[(0,0)]+symbolic,(u,v))
            if count is not None:
                tested+=1;nodes+=count
        assert (len(R),tested)==((447,362),(464,383),(477,402))[k]
        print('case',a,b,'ratios',len(R),'nonoverlapping',tested,'nodes',nodes,flush=True)
if __name__=='__main__':run()
