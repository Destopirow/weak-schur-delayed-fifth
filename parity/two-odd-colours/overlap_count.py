#!/usr/bin/env python3
"""Independent chronological census of the 98-position overlap template."""
from functools import cache
from itertools import combinations

def legal3(length):
    def visit(w):
        if len(w)==length:
            yield w;return
        z=len(w)+1
        constrained={w[a-1] for a in range(1,(z+1)//2) if w[a-1]==w[z-a-1]}
        for c in range(3):
            if c in constrained or c>max(w,default=-1)+1:
                continue
            yield from visit(w+(c,))
    return visit(())

def count(pref):
    fixed={i:c for i,c in enumerate(pref,1)}
    fixed[24]=3
    forbidden=[0]*3
    later=[[0]*24 for _ in range(3)]
    # Start from all distinct positive pairs in the complete even subword.
    for x,y in combinations(range(1,49),2):
        z=x+y
        if z>48: continue
        if x<=24 and y<=24:
            if fixed[x]!=fixed[y]: continue
            if z<=24:
                assert fixed[z]!=fixed[x]
            elif fixed[x]<3:
                forbidden[fixed[x]] |= 1<<(z-25)
            else:
                raise AssertionError("two distinct fixed positions with the new label")
        elif x<=24:
            if fixed[x]<3: later[fixed[x]][y-25] |= 1<<(z-25)
            else:
                raise AssertionError("position 24 plus tail cannot reach within 48")
        else:
            raise AssertionError("two tail positions cannot sum within 48")

    @cache
    def visit(i,a,b,c):
        if i==24:return (1,)
        shifted=tuple(x>>1 for x in (a,b,c))
        counts=list(visit(i+1,*shifted)) # label 3 leaves every later option unchanged
        for label,x in enumerate((a,b,c)):
            if x&1: continue
            more=list(shifted)
            more[label] |= later[label][i]>>(i+1)
            got=visit(i+1,*more)
            counts.extend([0]*max(0,len(got)+1-len(counts)))
            for k,v in enumerate(got,1):counts[k]+=v
        return tuple(counts)
    return visit(0,*forbidden)

if __name__=='__main__':
    total=0
    for w in legal3(23):
        p=count(w)
        print(''.join(map(str,w)),sum(p),*p)
        total+=sum(p)
    print('orbits',total)
    print('labelled',120*total)
