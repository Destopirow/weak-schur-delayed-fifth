"""Independent exact numerical check of the doubling-pair candidates.

The AP mask conditions use the published apword module; all arithmetic
parameter endpoints and the final full weak-sum CSP are checked here.
"""
from fractions import Fraction as Q
from itertools import combinations,product
from math import lcm
import os
import sys
from core import E,pins_packet,possible
sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else os.path.dirname(__file__)+"/src")
import apword

def test(t,b,u,v=None):
    w=(u,) if v is None else (u,v)
    den=lcm(*(r.denominator for r in w))
    Y=[int(r*den*k) for r in w for k in (1,2)]
    X=[x*den for x in E[t]]
    pins=pins_packet(t,den)+[(y,b) for y in Y]
    if v is not None and len(set(Y))==4:
        pins.extend((abs(y-z),0) for y,z in product(Y[:2],Y[2:]))
    return possible([0,*X,*Y],pins)

def special(X):
    z={Q(x,3) for x in X}|{Q(2*x,3) for x in X}
    for x,y in combinations(X,2):
        a=(Q(x+y,2),Q(2*x-y),Q(2*y-x))
        z.update(a);z.update(t/2 for t in a)
    return {u for u in z if u>0 and u not in X and 2*u not in X}

def lines(X):
    from math import gcd
    G={}
    for i,j,o in [(1,1,0),(1,2,1),(2,1,2),(2,2,3)]:
        for r,x in enumerate(X):
            for a,b,c in [(i,j,2*x),(2*i,-j,x),(-i,2*j,x)]:
                g=gcd(a,b,c)
                key=(a//g,b//g,c//g)
                row=G.setdefault(key,[0,0,0,0])
                row[o]|=1<<r
    return G

def actual_roots(t,b,ell):
    a,h,c=ell
    S=[(0,h*x) for x in (0,*E[t])]+[(h,0),(2*h,0),(-a,c),(-2*a,2*c)]
    D={(0,0)}
    for x,y in combinations(S,2):
        p=x[0]-y[0];q=x[1]-y[1]
        D.update(((p,q),(-p,-q)))
    primefree=3*max(abs(p) for p,q in D)+1
    u=10+Q(1,primefree)
    v=(c-a*u)/h
    assert v>0 and not test(t,b,u,v)
    for (i,j),(k,l) in combinations(D,2):
        if i==k:continue
        u=Q(l-j,i-k);v=(c-a*u)/h
        if u>0 and v>0:yield u,v

def run():
    for t,b in product((0,1),(1,2)):
        X=E[t]
        base=apword.data(X,b)
        assert not apword.hit(base,base)
        S={u for u in special(X) if test(t,b,u)}
        for u in S:assert not apword.hit(apword.data(X,b,u),base)
        G=lines(X)
        assert G==apword.area(X)
        pairs=set()
        def put(u,v):
            if min(u,v)>0 and u!=v:
                pairs.add(tuple(sorted((u,v))))
        for u,v in combinations(S,2):put(u,v)
        exceptional=[]
        for row,mask in G.items():
            a,h,c=row
            for x in S:
                put(x,(c-a*x)/h);put((c-h*x)/a,x)
            if apword.hit(base,base,mask):
                exceptional.append(row)
                for u,v in actual_roots(t,b,row):put(u,v)
        assert set(exceptional)==({(1,1,18),(2,-1,9),(-1,2,9)} if (t,b)==(0,1) else set())
        for (a,b0,c),(x,y,z) in combinations(G,2):
            w=a*y-b0*x
            if w:put(Q(c*y-b0*z,w),Q(a*z-c*x,w))
        witnesses=[(u,v) for u,v in sorted(pairs) if test(t,b,u,v)]
        target=[(Q(11),Q(31,2))] if (t,b)==(1,1) else []
        assert witnesses==target
        assert len(pairs)=={(0,1):3582,(0,2):3075,(1,1):3499,(1,2):3270}[t,b]
        print(t,b,len(pairs),[(str(u),str(v)) for u,v in witnesses],flush=True)
if __name__=='__main__':run()
