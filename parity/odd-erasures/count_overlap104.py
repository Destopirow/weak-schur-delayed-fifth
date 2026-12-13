#!/usr/bin/env python3
"""Independently enumerate the colour orbits of the restricted 104 template."""
from functools import lru_cache
from itertools import combinations

# 0,1 are the two retained odd colours. The other labels are normalized
# by their first appearance in the first 23 halved even positions.
def short_words(w=()):
    k=len(w)+1
    if k==24:
        yield w
        return
    for c in sorted(set(w)|{min(set(range(2,6))-set(w))}):
        if c==5:
            continue
        if any(w[i-1]==w[k-i-1]==c for i in range(1,(k+1)//2)):
            continue
        yield from short_words(w+(c,))

L=52
TRI=[(i,j,i+j) for i,j in combinations(range(1,53),2) if i+j<=52]
ODD={i:int(i<=26 or i>=51) for i in range(2,53)}
PRE=[31]*53
for i,j in combinations(ODD,2):
    if ODD[i]==ODD[j]:
        for d in (j-i,i+j-1):
            if d<=52:
                PRE[d]&=~(1<<ODD[i])
for i in range(1,24):
    PRE[i]&=~1
for i in range(1,53):
    if i!=51:
        PRE[i]&=~2
PRE[24]&=1
PRE[51]&=2
MIDDLE=tuple(range(29,49))
RIM=(25,26,27,28,49,50,52)
assert PRE[24]==1 and PRE[51]==2
assert set(MIDDLE)|set(RIM)|set(range(1,25))|{51}==set(range(1,53))

def count(w):
    d=PRE[:]
    for i,c in enumerate(w,1):
        d[i]&=1<<c
    assert all(d[1:])
    def propagate(s):
        unstable=True
        while unstable:
            unstable=False
            for i,j,k in TRI:
                for a,b,c in ((i,j,k),(i,k,j),(j,k,i)):
                    m=s[a]
                    if m and m==s[b] and m.bit_count()==1 and m&s[c]:
                        s[c]^=m
                        if not s[c]:
                            return False
                        unstable=True
        return True
    # Build binary weak constraints among middle variables. There are no
    # all-middle triples since 29+30>52. Their differences are <=19.
    assert all(sum(i in MIDDLE for i in tri)<=2 for tri in TRI)
    occ=[[] for _ in MIDDLE]
    for p,q in combinations(range(len(MIDDLE)),2):
        if MIDDLE[p]+MIDDLE[q]<=52:
            raise AssertionError("Unexpected middle sum")
        occ[p].append((q,1<<w[MIDDLE[q]-MIDDLE[p]-1]))
    @lru_cache(None)
    def finish(rows):
        if not rows:
            return 1
        p=len(MIDDLE)-len(rows)
        answer=0
        for c in range(5):
            bit=1<<c
            if not rows[0]&bit:
                continue
            future=list(rows[1:])
            for q,b in occ[p]:
                if b==bit:
                    future[q-p-1]&=~b
            if all(future):
                answer+=finish(tuple(future))
        return answer
    def extend(s,k):
        if not propagate(s):
            return 0
        if k==len(RIM):
            return finish(tuple(s[i] for i in MIDDLE))
        i=RIM[k]; total=0
        for c in range(5):
            bit=1<<c
            if s[i]&bit:
                t=s[:]; t[i]=bit
                total+=extend(t,k+1)
        return total
    return extend(d,0)

if __name__=='__main__':
    words=list(short_words()); assert len(words)==3
    counts=[count(w) for w in words]
    for w,n in zip(words,counts):
        print(''.join(str(c-2) for c in w),n,flush=True)
    assert counts==[74106619,25508612,95922240],counts
    n=sum(counts)
    print('ERASED_ORBITS',n,'ERASED_LABELLED',120*n,
          'FULL_ORBITS',3*n,'FULL_LABELLED',360*n)
