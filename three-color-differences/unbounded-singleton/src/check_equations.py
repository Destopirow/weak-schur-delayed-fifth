"""Independently rule out four disjoint packet pairs on one path equation."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations
from math import gcd

shapes=[tuple(range(9)),(0,6,8,10,11,12,14,16,22)]

def intercept(a):
    # First map is 2x-1, followed by 2x and so forth.
    t=0
    for i in range(a):
        t=2*t+(i%2==0)
    assert t==2**(a+1)//3
    return t

def full_match(edges):
    N=[0]*9
    for i,j in edges:
        N[i]|=1<<j;N[j]|=1<<i
    @lru_cache(None)
    def calc(mask):
        if not mask:
            return 0
        low=mask&-mask
        rest=mask^low
        w=calc(rest)
        adj=N[low.bit_length()-1]&rest
        while adj:
            b=adj&-adj
            adj^=b
            w=max(w,1+calc(rest^b))
        return w
    return calc(511)

for t,points in enumerate(shapes):
    groups=defaultdict(set)
    row_count=0
    for a in range(1,24):
        for b in range(a):
            if not (a+b)%2 or a+b>23:continue
            for i,j in permutations(range(9),2):
                c=(1<<a)-(1<<b)
                d=points[i]*(1<<a)-points[j]*(1<<b)
                e=intercept(a)-intercept(b)
                div=gcd(c,d,e)
                groups[(c//div,d//div,e//div)].add((i,j))
                row_count+=1
    maximum=max(map(full_match,groups.values()))
    expected=(4986,5054)[t]
    assert row_count==5616 and len(groups)==expected and maximum<4
    print(t,row_count,len(groups),maximum)
