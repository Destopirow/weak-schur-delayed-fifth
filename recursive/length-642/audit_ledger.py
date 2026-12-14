#!/usr/bin/env python3
"""Audit the 642 cut ledger without importing the search or emitter."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse, hashlib, json, random
caps={1:130,2:32,3:10,4:4,5:2}
N,L=642,41
LOOK=set(range(1,2*L+1))|set(range(N-L+1,N+1))
C=set(range(5))

@lru_cache(maxsize=8192)
def events_solved(P,h):
    end=N-P[-1][0]
    def facts(x):return tuple((x+i,t) for i,t in P)
    out={facts(x) for x in range(1,min(end,-h)+1)}
    out.update(facts(x) for x in range(max(1,N+1-h),end+1))
    for i,t in P:
        # x+h=2*(x+i) or x+i=2*(x+h).
        for x in (h-2*i,i-2*h):
            if 1<=x<=end and 1<=x+h<=N:
                out.add(tuple(sorted(facts(x)+((x+h,t),))))
    return tuple(sorted(out))

def events_bruteforce(P,h):
    E=set()
    for x in range(1,N+1-P[-1][0]):
        base=tuple((x+i,t) for i,t in P)
        if not 1<=x+h<=N:
            E.add(base)
        else:
            for i,t in P:
                a,b=sorted((x+i,x+h))
                if a+a==b:
                    E.add(tuple(sorted(base+((x+h,t),))))
    return tuple(sorted(E))

def check(P,h,ignored,children,hit):
    assert 1<=len(P)<=5 and P[0][0]==0 and tuple(sorted(P))==P
    seen={i for i,_ in P};old={t for _,t in P}
    assert len(seen)==len(old)==len(P) and old<=C and h not in seen
    assert all(t in C and abs(i-h) in LOOK for i,t in P)
    assert len(children)==len({c for c,_ in children})
    assert all(c in C-old and 1<=m<=caps[len(P)+1] for c,m in children)
    e=events_solved(P,h)
    assert len(set(ignored))==len(ignored) and set(ignored)<=set(range(len(e)))
    k=2-len(ignored)+sum(m for _,m in children)
    assert 1<=k<=caps[len(P)]
    if hit is None:
        assert all(abs(i-h)<=L for i,t in P)
        if len(P)>1:
            assert all(x in LOOK and c in C for j,E in enumerate(e) if j not in ignored for x,c in E)
        return e,k
    w=set(map(tuple,hit));assert all(x in LOOK and t in C for x,t in w)
    assert all(w.intersection(f) for j,f in enumerate(e) if j not in ignored)
    return e,k

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument("ledger",type=Path);a=p.parse_args()
    contents=a.ledger.read_bytes()
    d=json.loads(contents)
    assert(d['N'],d['L'])==(N,L)
    hist=Counter(); pairs=Counter(); samples=random.Random(220642)
    for k,c,right,e,h in d['pairs']:
        assert 1<=k<=L and right in (0,1) and c in C and e in C-{c}
        assert h not in (0,k) and k-L<=h<=L
        P=((0,c),(k,e)) if right else ((0,e),(k,c))
        E=events_solved(P,h)
        if h<0: assert tuple((i-h,t) for i,t in P) in E
        assert all(x in LOOK and t in C for F in E for x,t in F)
        pairs[h<0]+=1
    for num,(P,h,i,ch,w) in enumerate(d['tests']):
        P=tuple(map(tuple,P))
        E,k=check(P,h,i,ch,w)
        if samples.randrange(1000)==0:assert E==events_bruteforce(P,h)
        hist[len(P),w is not None,any(abs(x-h)>L for x,t in P)]+=1
    print('LEDGER_SHA256',hashlib.sha256(contents).hexdigest())
    print('PAIR_TESTS',sum(pairs.values()),pairs)
    print('CUTS',sum(hist.values()),sorted(hist.items()))
    print('EVENTS_CACHE',events_solved.cache_info())
    assert sum(hist.values())==329460
    print('INDEPENDENT_CANOPY_LEDGER_AUDIT_PASSED')
