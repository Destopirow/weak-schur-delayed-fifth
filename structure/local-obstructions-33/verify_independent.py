#!/usr/bin/env python3
"""Independent exact replay of classes and minimal obstructions.

The first pass explores included/excluded points in an explicit additive
hypergraph. The second pass computes minimal legal transversals one edge at
a time; no bound on obstruction size is assumed.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys
if not __debug__:
    sys.exit("Do not use Python -O for the independent replay.")
here=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else here
B=(6,10,14,18,36,40,41,44,45,48,49,53,56,60,61,64,65,68,69,72,73,155,156,159,160,163,164,167,168,172,175,183,184,187,188)
bits=[1<<i for i in range(208)]
universe=(1<<208)-2
ban=[[0]*208 for _ in range(208)]
for x in range(1,208):
    for y in range(x+1,208-x):
        z=x+y
        ban[x][y]|=bits[z];ban[y][x]|=bits[z]
        ban[x][z]|=bits[y];ban[z][x]|=bits[y]
        ban[y][z]|=bits[x];ban[z][y]|=bits[x]

def picks(z):
    while z:
        lo=z&-z
        z^=lo
        yield lo.bit_length()-1

def classes():
    tested=0
    result=set()
    for absent in combinations(B,2):
        A=tuple(x for x in B if x not in absent)
        chosen=sum(bits[x] for x in A)
        blocked=0
        for x,y in combinations(A,2):
            blocked |= ban[x][y]
        assert blocked&chosen==0
        optional=universe&~(chosen|blocked)
        tested+=1<<optional.bit_count()
        tail=tuple(picks(optional))
        anchor_ban={}
        for x in tail:
            bad=0
            for a in A:bad|=ban[x][a]
            anchor_ban[x]=bad&optional

        def walk(free, add, included, bad):
            free &= ~bad
            if not free:
                if (included|bad)&optional==optional:
                    result.add(chosen|included)
                return
            head=free&-free
            x=head.bit_length()-1
            free^=head
            # Deliberately omit x. If no later pair blocks it, terminal
            # maximality rejects this branch.
            walk(free, add, included, bad)
            extra=anchor_ban[x]
            for y in add:extra|=ban[x][y]
            # x is legal at this node. Pair forbids may not eliminate a
            # previously included point; if so, reject immediately.
            if not (extra & (included|chosen)):
                walk(free, add+(x,), included|head, bad|extra)
        walk(optional, (), 0, 0)
    assert tested==8075776,(tested,len(result))
    return result

def read_classes():
    rows=(source/'all.in').read_text().splitlines()
    sizes,*groups=map(int,rows[0].split())
    assert not groups and sizes==len(rows)-1
    out=set()
    for row in rows[1:]:
        k,*w=map(int,row.split())
        assert len(w)==k and w==sorted(set(w))
        out.add(sum(bits[x] for x in w))
    assert len(out)==sizes
    return out

def minimal_masks(m):
    # Inclusion-minimize a family of integer masks.
    keep=[]
    for q in sorted(m,key=lambda z:(z.bit_count(),z)):
        if not any(s&q==s for s in keep):keep.append(q)
    return keep

def blockers(family):
    possible=0
    mandatory=universe
    for c in family:
        mandatory &= c
        possible |= c
    excluded=universe^possible
    active=possible&~mandatory
    edges=minimal_masks({active&~c for c in family})
    current=[0]
    widest=0
    for E in edges:
        nxt=set()
        for s in current:
            if E&s:
                nxt.add(s)
                continue
            bad=0
            for u,v in combinations(picks(s),2):bad|=ban[u][v]
            for x in picks(E&~bad):
                nxt.add(s|bits[x])
        current=minimal_masks(nxt)
        widest=max(widest,len(current))
    return set(current)|{bits[x] for x in picks(excluded)},len(edges),widest

def main():
    f=classes()
    assert f==read_classes()
    c=Counter(len(set(B)-set(picks(s))) for s in f)
    assert c=={0:1,1:16,2:119}
    print('Independent global maximal classes:',len(f),sorted(c.items()),flush=True)
    ans,nedges,wide=blockers(f)
    obs={sum(bits[x] for x in map(int,row.split())) for row in (source/'minimal-obstructions.txt').read_text().splitlines()}
    assert ans==obs
    print('Independent minimal transversals:',sorted(Counter(s.bit_count() for s in ans).items()),'reduced edges',nedges,'peak antichain',wide,flush=True)
    print('PASS: exact match for all classes and obstructions, no size cap.')

if __name__=='__main__':
    main()
