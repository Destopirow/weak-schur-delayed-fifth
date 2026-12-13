"""Exact count using nogood reduction and disconnected components."""
from collections import Counter
from functools import lru_cache
from math import prod
from pathlib import Path

pal = [0, *map(int,Path("palettes.txt").read_text().split())]
assert len(pal) == 208

def make(n):
    D={}
    for i in range(1,n+1):
        r=i*109%220
        if i>201 or r==0:
            D[i]=31
        else:
            D[i]=(pal[r] if r<208 else 0)|(pal[220-r] if 220-r<208 else 0)
    edges=set()
    for a in range(1,n):
        for b in range(a+1,n-a+1):
            v=D[a]&D[b]&D[a+b]
            for c in (1,2,4,8,16):
                if v&c:edges.add((c,(a,b,a+b)))
    return D,edges

def simplify(D,E):
    while True:
        done=True
        revised=set()
        for c,vars in E:
            if any(not D[i]&c for i in vars):
                continue
            v=tuple(i for i in vars if D[i]!=c)
            if not v:return None
            if len(v)==1:
                D[v[0]] ^= c
                done=False
            else:
                revised.add((c,v))
        E=revised
        if done:return D,E

@lru_cache(None)
def count(domain,nogoods):
    q=simplify(dict(domain),set(nogoods))
    if q is None:return 0
    D,E=q
    prod_free=1
    M={}
    for e in E:
        for i in e[1]:M.setdefault(i,[]).append(e)
    for i,mask in D.items():
        if i not in M:prod_free*=mask.bit_count()
    if not M:return prod_free
    active=set(M)
    pieces=[]
    while active:
        q=[active.pop()]
        C=set()
        for i in q:
            for edge in M[i]:
                C.add(edge)
                for j in edge[1]:
                    if j in active:
                        active.remove(j)
                        q.append(j)
        pieces.append((tuple(sorted((i,D[i]) for i in q)),tuple(sorted(C))))
    if len(pieces)>1:
        return prod_free*prod(count(d,e) for d,e in pieces)
    d,e=pieces[0]
    i=min(M,key=lambda k:(D[k].bit_count(),-len(M[k]),k))
    v=0
    for c in (1,2,4,8,16):
        if D[i]&c:
            DD=tuple((k,c if i==k else m) for k,m in d)
            v+=count(DD,e)
    return prod_free*v

for n,expected in [(203,0),(202,2318855872),(201,443625727968)]:
    D,E=make(n)
    q=simplify(D.copy(),E)
    if n==203:assert q is None,"203 should fail under propagation alone"
    result=count(tuple(sorted(D.items())),tuple(sorted(E)))
    assert result==expected,(n,result)
    if n==202:
        values={}
        for c in range(5):
            V=D.copy();V[n]=1<<c
            values[c]=count(tuple(sorted(V.items())),tuple(sorted(E)))
        assert values=={0:0,1:0,2:0,3:0,4:expected},values
    print(n,result,count.cache_info(),flush=True)
