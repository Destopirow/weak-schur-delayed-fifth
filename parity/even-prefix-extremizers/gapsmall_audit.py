#!/usr/bin/env python3
"""Exhaust the k<=3 distance-code cases and verify their parity witnesses."""
from itertools import combinations

def enumerate_words(k,n):
    w=[]
    def dfs(masks):
        i=len(w)+1
        if i>n:
            yield tuple(w)
            return
        last=min(k-1,1+max(w,default=-1))
        for c in range(last+1):
            if masks[c]>>i&1:
                continue
            insert=sum(1<<(j+i) for j,x in enumerate(w,1) if x==c and j+i<=n)
            M=masks.copy();M[c]|=insert
            w.append(c);yield from dfs(M);w.pop()
    yield from dfs([0]*k)

def codes(k,W,n):
    T=[set() for _ in range(n)]
    w=[]
    def dfs():
        j=len(w)
        if j==n:
            yield tuple(w)
            return
        # Pair constraints against all previously chosen sites.
        avoid=0
        for i in range(j):
            if W[j-i-1]==w[i]:
                avoid|=1<<w[i]
        for c in range(k):
            if not (avoid>>c&1):
                w.append(c);yield from dfs();w.pop()
    assert n-1<=len(W)
    yield from dfs()

def witness(k,W,V):
    t=len(W);r=(t+2)//2
    n=r+len(V);assert t<=n<=2*t+1
    E=W+(k,)*(n-t)
    O=(k,)*r+V
    T=tuple(v for i in range(n) for v in (O[i],E[i]))
    assert all(not(T[i-1]==T[j-1]==T[i+j-1]) for i,j in combinations(range(1,2*n+1),2) if i+j<=2*n)
    return 2*n

if __name__=='__main__':
    for k,t,m,need in ((1,2,1,(1,1,1,1)),(2,8,4,(1,1,3,3)),(3,23,17,(3,3,40,100))):
        W=list(enumerate_words(k,t))
        assert all(len(set(w))==k for w in W)
        assert all(next(codes(k,w,m+1),None) is None for w in W)
        pairs=[(w,v) for w in W for v in codes(k,w,m)]
        have=(len(W),len({w for w,v in pairs}),len({v for w,v in pairs}),len(pairs))
        assert have==need
        print(k,t,m,*have,"PARITY_WITNESS",witness(k,*pairs[0]))
