"""Independent rational catalogue and disjoint-mark check for singleton cases."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import gcd
from verify import E

def intercept(a):
    return sum(1<<(a-j-1) for j in range(0,a,2))

def proof_equations(left,right,max_len):
    for ell in range(max_len+1):
        if ell%2:
            for a in range(ell//2+1,ell+1):
                b=ell-a
                c=intercept(a)-intercept(b)
                for tag,W in enumerate((left,right)):
                    for i,x in enumerate(W):
                        for j,y in enumerate(W):
                            if i==j:continue
                            k=(x<<a)-(y<<b)
                            if k>=c*W[-1]:
                                yield ((k,0) if tag==0 else (0,k))+(c,ell,(1<<(10*tag+i))+(1<<(10*tag+j)))
        elif right:
            for a in range(ell+1):
                b=ell-a
                for i,x in enumerate(left):
                    for j,y in enumerate(right):
                        yield (x<<a,y<<b,1+intercept(a)+intercept(b),ell,(1<<i)+(1<<(10+j)))

def maxfive(edges):
    e=tuple(set(edges))
    if len(e)<6:return True
    mask=0
    for x in e:mask|=x
    if mask.bit_count()<12:return True
    @lru_cache(None)
    def cover(idx,occupied,need):
        if not need:return True
        for a in range(idx,len(e)-need+1):
            if not occupied&e[a] and cover(a+1,occupied|e[a],need-1):
                return True
        return False
    return not cover(0,0,6)

def solve(i,j):
    left=E[i]
    right=E[j] if j>=0 else ()
    eq=list(proof_equations(left,right,18 if right else 7))
    if not right:
        S={(c//gcd(a,c),a//gcd(a,c)) for a,b,c,_,_ in eq}
        return len(eq),0,len(S)
    there=defaultdict(list)
    for a,b,c,_,p in eq:
        g=gcd(a,b,c)
        there[a//g,b//g,c//g].append(p)
    assert all(maxfive(e) for e in there.values())
    S=set()
    for e,f in product([e for e in eq if e[3]<=2],[f for f in eq if f[3]<=6]):
        a,b,c,_,p=e
        x,y,z,_,q=f
        if p&q:continue
        w=a*y-b*x
        if not w:continue
        u=c*y-b*z
        v=a*z-c*x
        if w<0:w,u,v=-w,-u,-v
        if u<=0 or v<=0 or u*left[-1]>w or v*right[-1]>w:continue
        g=gcd(u,v,w)
        S.add((u//g,v//g,w//g))
    return len(eq),len(there),len(S)

if __name__=='__main__':
    cfg=((0,-1,314),(1,-1,304),(0,0,167497),(0,1,157276),(1,1,147504))
    for i,j,expected in cfg:
        a,b,n=solve(i,j)
        assert n==expected
        print(i,j,a,b,n,flush=True)
