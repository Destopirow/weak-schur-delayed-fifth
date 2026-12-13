"""A standard-library, certificate-free upper proof when chi(1)!=chi(2).
This checks only the first 24 and last 12 symbols, not the whole word."""
from itertools import combinations
from functools import lru_cache
N=129                      # symbolic final site
L=12
V=set(range(1,25))|set(range(N-11,N+1))
A=0
C=set(range(5))
def add(P,h,c):
    k=min(0,h)
    return tuple(sorted((x-k,t) for x,t in P+((h,c),)))
@lru_cache(None)
def potential(P,h):
    events=[]
    for x in range(1,N+1-P[-1][0]):
        row=tuple((x+i,c) for i,c in P)
        if not 1<=x+h<=N:
            events.append(row)
        else:
            for i,c in P:
                if min(x+i,x+h)==abs(h-i):
                    events.append(row+((x+h,c),))
    return events
@lru_cache(None)
def rows(P):
    w=P[-1][0]
    out=[]
    for h in range(w-L,L+1):
        guard=[(abs(h-i),c) for i,c in P]
        if 0 in dict(guard) or len(dict(guard))<len(P):continue
        out.append((h,guard))
    return out
def check(branch):
    D={x:set(C) for x in V}
    for x,c in [(1,0),(2,1),(N,0)]:D[x]={c}
    for x,b in branch:D[x]=D[x]&{0} if b else D[x]-{0}
    lo={};hi={((0,A),):1};called=set()
    patterns=[((0,A),)]
    for Q in patterns:
        if len(Q)==3:continue
        for h,g in rows(Q):
            for c in C-{c for _,c in Q}:
                P=add(Q,h,c)
                if P not in called:called.add(P);patterns.append(P)
    tally=0
    while True:
        tally+=1
        start=sum(map(len,D.values()))-sum(lo.values())+sum(k-130 for k in hi.values())
        for x in range(1,25):
            for c in range(1,5):
                if all(c-1 not in D[y] for y in range(1,x)):D[x].discard(c)
        for x,y in combinations(sorted(V),2):
            z=x+y
            if z not in V:continue
            for a,b,d in [(x,y,z),(x,z,y),(y,z,x)]:
                if len(D[a])==1 and D[a]==D[b]:D[d]-=D[a]
        if any(not s for s in D.values()):return tally
        for P in reversed(patterns):
            U=hi.get(P,130);fresh=C-{c for _,c in P}
            for h,G in rows(P):
                if any(c not in D[x] for x,c in G):continue
                unknown=[(x,c) for x,c in G if len(D[x])>1]
                if len(unknown)>1 or unknown and U==130:continue
                children=[add(P,h,c) for c in fresh] if len(P)<3 else []
                E=[e for e in potential(P,h) if all(t in D[j] for j,t in e)]
                k=2-len(E)+sum(lo.get(Q,0) for Q in children)
                if unknown:
                    if k>U:
                        x,c=unknown[0];D[x].discard(c)
                    continue
                if k>U:return tally
                if k>lo.get(P,0):lo[P]=k
                if k==U:
                    for e in E:
                        for x,c in e:D[x]&={c}
                for Q in children:
                    u=U-k+lo.get(Q,0)
                    if u<hi.get(Q,130):hi[Q]=u
        if any(not s for s in D.values()):return tally
        if any(lo.get(P,0)>u for P,u in hi.items()):return tally
        end=sum(map(len,D.values()))-sum(lo.values())+sum(k-130 for k in hi.values())
        if end==start:return None
if __name__=='__main__':
    for b in (False,True):
        n=check([(5,b)])
        if n is None:raise RuntimeError('open branch')
        print('chi(5)==A',b,'contradiction by round',n)
