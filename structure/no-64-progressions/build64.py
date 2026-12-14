#!/usr/bin/env python3
"""Independent four-case AP64 formula reconstructions, using prefix supports."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import argparse

def rows(p,src):
    L=[]
    for line in (src/f'group{p}').read_text(encoding='ascii').splitlines():
        count,word=line.split()
        assert int(count)>0 and len(word)==p
        L.append(tuple(int(h,16) for h in word))
    assert L
    return L

def masks(p,src):
    L=rows(p,src);M=[0]*p
    for row in L:
        for i,u in enumerate(row):
            M[i]|=u
    return M

def pair_clauses(p,src):
    # Build set of supporting group IDs for each pair; pairs missing in
    # every possible group cannot occur in the actual normalized prefix.
    support=set()
    slots=set()
    for j,row in enumerate(rows(p,src)):
        A=sorted(5*i+c+1 for i,m in enumerate(row) for c in range(4) if m&(1<<c))
        slots.update(A)
        banned=set()
        for l in (src/f'pairs{p}'/f'{j}.pairs').read_text().splitlines():
            x,y=map(int,l.split())
            if y<=5*p:banned.add((x,y))
        support.update((a,b) for a,b in combinations(A,2) if (a-1)//5!=(b-1)//5 and (a,b) not in banned)
    def transform(x):
        j,c=divmod(x-1,5);return 4*j+c+1
    return [[-transform(a),-transform(b)] for a,b in combinations(sorted(slots),2)
            if (a-1)//5!=(b-1)//5 and (a,b) not in support]

def label(F,ids):
    F.append(list(ids));F.extend([-x,-y] for x,y in combinations(ids,2))

def coded(p,l,src):
    assert p==62 and l==61
    go=lambda i,c:4*(i-1)+c+1
    F=[];M=masks(p,src)
    for i in range(1,p+l+1):
        label(F,[go(i,c) for c in range(4)])
        if i<=p:
            F.extend([-go(i,c)] for c in range(4) if M[i-1]&(1<<c)==0)
            F.extend([-go(i,c),*(go(j,c-1) for j in range(1,i))] for c in (1,2,3))
    for i,j in combinations(range(1,p+1),2):
        if i+j<=p:
            F.extend([-go(i,c),-go(j,c),-go(i+j,c)] for c in range(4))
    for i,j in combinations(range(1,l+1),2):
        if j-i<=p:
            F.extend([-go(j-i,c),-go(p+i,c),-go(p+j,c)] for c in range(4))
    return 4*(p+l),F+pair_clauses(p,src)

def three(a,src):
    N=a+189;p=N//3
    assert a in (8,10,11) and p in (65,66)
    # Independently certify the arithmetic underlying the old-multiples
    # units. If an extra multiple 3q were c, all opposite residues would
    # avoid c: use short differences and sums of two distinct AP sites.
    A=set(range(a,N+1,3));S={x+y for x,y in combinations(sorted(A),2)}
    assert len(A)==64 and all(x%3==a%3!=0 for x in A)
    for q in range(64,p+1):
        opposite={x for x in range(1,N+1) if x%3==(-a)%3}
        diff={3*q-x for x in A if 0<x<3*q and x!=3*q-x}
        assert opposite<=S|diff and len(opposite)>=61
    go=lambda i,c:5*(i-1)+c+1
    M=masks(p,src);F=[]
    for i in range(1,N+1):
        label(F,[go(i,c) for c in range(5)])
        if i%3==0:
            F.extend([-go(i,c)] for c in range(5) if M[i//3-1]&(1<<c)==0)
            F.extend([-go(i,c),*(go(j,c-1) for j in range(3,i,3))] for c in (1,2,3))
        if i in A:
            F.append([go(i,4)])
    for i,j in combinations(range(1,N+1),2):
        if i+j<=N:F.extend([-go(i,c),-go(j,c),-go(i+j,c)] for c in range(5))
    return 5*N,F

def fourth(src):
    p=63;N=258
    W=lambda i,c:4*(i-1)+c+1
    V=lambda j,c:253+5*j+c
    H=set.intersection(*(set(range(a,a+253,4)) for a in (6,10,14)))
    seq=[x for x in range(-N,N+1) if x%4==1]
    P=[abs(x) for x in seq]
    assert len(P)==129 and sorted(P)==list(range(1,N,2))
    assert H==set(range(14,259,4))
    M=masks(p,src);F=[]
    for i in range(1,p+1):
        label(F,[W(i,c) for c in range(4)])
        F.extend([-W(i,c)] for c in range(4) if M[i-1]&(1<<c)==0)
        F.extend([-W(i,c),*(W(j,c-1) for j in range(1,i))] for c in (1,2,3))
    for i,j in combinations(range(1,p+1),2):
        if i+j<=p:F.extend([-W(i,c),-W(j,c),-W(i+j,c)] for c in range(4))
    for i in range(len(P)):label(F,[V(i,c) for c in range(5)])
    for i,j in combinations(range(len(P)),2):
        k=(seq[j]-seq[i])//4
        if k<=p:F.extend([-W(k,c),-V(i,c),-V(j,c)] for c in range(4))
        if {P[i]+P[j],abs(P[i]-P[j])}&H:F.append([-V(i,4),-V(j,4)])
    F+=pair_clauses(p,src)
    assert len(F)==42962
    return 897,F

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("tag",choices=("code62-61","ap64pairs","ap64three-8","ap64three-10","ap64three-11"))
    ap.add_argument("supports",type=Path)
    ap.add_argument("output",type=Path)
    a=ap.parse_args()
    if a.tag=="code62-61":n,F=coded(62,61,a.supports)
    elif a.tag=="ap64pairs":n,F=fourth(a.supports)
    else:n,F=three(int(a.tag.rsplit('-',1)[1]),a.supports)
    assert n==max(abs(x) for clause in F for x in clause)
    with a.output.open("w",encoding="ascii") as f:
        print('p cnf',n,len(F),file=f)
        for C in F:print(*C,0,file=f)
