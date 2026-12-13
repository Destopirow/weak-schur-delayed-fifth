"""Check the ten-neighbour residual words by independent exact arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd,lcm
from sys import argv
from core import E,pins_packet,possible

edge_list=list(combinations(range(11),2))
inside=list(combinations(range(1,11),2))

def positions(words):
    C=dict(zip(edge_list,[0]*10+words))
    rows=[]
    for i,j,k in combinations(range(11),3):
        if C[i,j]!=C[j,k] or C[i,k]!=C[j,k]:continue
        r=[Q(0)]*10
        for x,v in [(i,1),(j,-2),(k,1)]:
            if x:r[x-1]+=v
        rows.append(r)
    d=0;pivots=[]
    for j in range(10):
        nz=next((i for i in range(d,len(rows)) if rows[i][j]),None)
        if nz is None:continue
        rows[d],rows[nz]=rows[nz],rows[d]
        r=rows[d][j];rows[d]=[x/r for x in rows[d]]
        for i in range(len(rows)):
            if i!=d and rows[i][j]:
                z=rows[i][j]
                rows[i]=[x-z*y for x,y in zip(rows[i],rows[d])]
        pivots.append(j);d+=1
    assert d==9
    free=next(i for i in range(10) if i not in pivots)
    y=[Q(0)]*10;y[free]=1
    for j,row in zip(pivots,rows):y[j]=-row[free]
    m=lcm(*(x.denominator for x in y))
    Y=[int(x*m) for x in y]
    g=gcd(*Y);s=1 if Y[0]>0 else -1
    Y=[0]+[int(x*s//g) for x in Y]
    assert sorted(set(Y))==Y
    for i,j,k in combinations(range(11),3):
        if C[i,j]==C[j,k]==C[i,k]:assert Y[i]+Y[k]==2*Y[j]
    values={}
    for i,j in edge_list:
        if values.setdefault(Y[j]-Y[i],C[i,j])!=C[i,j]:return None
    if any(values[x]==values[y]==values.get(x+y) for x,y in combinations(sorted(values),2)):
        return None
    return Y

def ratios(X,Y):
    R=set()
    for a,b in combinations(X,2):
        for k,q in [(2,a+b),(1,2*a-b),(1,2*b-a)]:
            if q>0:
                for v in Y:R.add(Q(k*v,q))
    for a,b in combinations(Y,2):
        for k,q in [(2,a+b),(1,2*a-b),(1,2*b-a)]:
            if q>0:
                for v in X:R.add(Q(q,k*v))
    return R

def finish(Y,t,b,k,w):
    xy=E[t];z=Y[1:]
    for r in sorted(ratios(xy,z)):
        p,q=r.numerator,r.denominator
        x=[p*a for a in xy];y=[q*a for a in z]
        if set(x)&set(y):continue
        mapping={0:b,k:0,3-k:3-b}
        pins=pins_packet(t,p)
        pins += [(q*(Y[j]-Y[i]),mapping[c]) for (i,j),c in zip(edge_list,[0]*10+w)]
        assert not possible([0,*x,*y],pins)

def run(path):
    stats=Counter()
    with open(path) as f:
        entries=[row.split() for row in f if row.startswith('candidate ')]
    assert len(entries)==2740
    for _,rank,_,s in entries:
        w=list(map(int,s))
        assert len(w)==45
        cols=dict(zip(inside,w))
        pairs=[p for p,c in cols.items() if c==0]
        for k in (1,2):
            hits=[(a,b) for a,b in combinations(pairs,2) if len(set(a+b))==4
                  and all(cols[tuple(sorted((x,y)))]==k for x in a for y in b)]
            if len(hits)>=2:
                stats['two rectangles']+=1
                continue
            assert int(rank)==9
            Y=positions(w)
            if Y is None:
                stats['sum conflict']+=1
                continue
            if tuple(Y[1:]) in E:
                stats['exception type']+=1
                continue
            assert tuple(Y[1:])==tuple(1<<i for i in range(10))
            if hits:
                a,b=sorted(Y[p[0]] for p in hits[0])
                assert a*31!=b*22
                stats['wrong rectangle ratio']+=1
                continue
            for t,b in product((0,1),(1,2)):
                finish(Y,t,b,k,w)
            stats['mixed progression ratios']+=1
    assert stats==dict(zip(('two rectangles','sum conflict','exception type','wrong rectangle ratio','mixed progression ratios'),(5457,9,4,8,2)))
    print(dict(stats))
if __name__=='__main__':run(argv[1])
