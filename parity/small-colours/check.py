#!/usr/bin/env python3
"""Rebuild the two optional-prefix formulas, and exhaust the small censuses."""
from itertools import combinations
from pathlib import Path
from sys import argv

def encode(k):
    top, bottom = {3:(18,15), 4:(48,38)}[k]
    def x(i,c): return (i-1)*k+c+1
    def h(i): return k*top+i
    rows=[]
    for i in range(1,top+1):
        if i==bottom: rows.append((h(i),))
        if i!=1: rows.append((-h(i),h(i-1)))
        labels=range(2 if i%2 else k)
        rows.append((-h(i),*(x(i,c) for c in labels)))
        rows.extend((-x(i,c),h(i)) for c in range(k))
        rows.extend((-x(i,c),-x(i,d)) for c,d in combinations(range(k),2))
        rows.extend((-x(i,c),) for c in sorted(set(range(k))-set(labels)))
        rows.extend((-x(i,c),*(x(j,c-1) for j in range(2,i,2))) for c in range(3,k))
    triples=sorted((a,z-a,z) for z in range(3,top+1) for a in range(1,(z+1)//2))
    for a,b,z in triples:
        for c in range(2 if z%2 or a%2 or b%2 else k):
            rows.append((-x(a,c),-x(b,c),-x(z,c)))
    rows.append((x(1,0),))
    for c in (0,1):
        rows.append(tuple(x(j,c) for j in range(2,top+1,2)))
    if k==4:
        guard=[h(39)]
        guard.extend(-x(i,int(i>=21)) for i in range(1,39,2))
        guard.extend([-x(18,1),-x(38,0)])
        guard.extend(x(i,0) for i in range(2,38,2))
        guard.extend(x(i,1) for i in range(2,18,2))
        rows.append(tuple(guard))
    assert len(rows)=={3:316,4:2044}[k]
    return top*(k+1),rows

def words(n, choices):
    def visit(w):
        s=len(w)+1
        if s>n:
            yield w;return
        restricted={w[a-1] for a in range(1,(s+1)//2) if w[a-1]==w[s-a-1]}
        for c in choices(s,w):
            if c not in restricted:
                yield from visit(w+(c,))
    return visit(())

def ov3():
    z=words(14,lambda i,w: [0] if i==1 else range(2 if i%2 else 3))
    result=tuple(w for w in z if {0,1}<=set(w[1::2]))
    assert all(set(w[::2])=={0,1} for w in result)
    return result

def ov4():
    def choices(i,w):
        if i==9: return [2]
        if i<9: return range(min(2,max(w,default=-1)+2))
        return range(3)
    return sum(1 for w in words(18,choices))

def odd_limited(k,n):
    counts=[0]*(n+2)
    for h in words(n,lambda i,w: range(min(k-1,max(w,default=-1)+2))):
        assert len(set(h))==k-1
        counts[0]+=1
        for c in range(k-1):
            neighbours=[0]*(n+1)
            for b in range(1,n+1):
                if h[b-1]!=c: continue
                for i in range(n+1-b):neighbours[i]|=1<<(i+b)
                for i in range((b-1)//2+1):
                    j=b-1-i
                    if i<j: neighbours[i]|=1<<j
            def visit(S,degree):
                while S:
                    bit=S&-S; S^=bit; i=bit.bit_length()-1
                    counts[degree+1]+=1
                    visit(S&~neighbours[i],degree+1)
            visit((1<<(n+1))-1,0)
    return counts

if __name__=='__main__':
    for k in (3,4):
        vs,F=encode(k)
        f=Path(argv[1])/f'oddsmall{k}.cnf'
        with f.open('w',encoding='ascii',newline='\n') as s:
            print('p cnf',vs,len(F),file=s)
            for c in F: print(*c,0,file=s)
    a=ov3()
    print('shared 3',len(a))
    for w in a:
        print(''.join(map(str,w)))
    print('shared 4',ov4())
    for k,n in [(3,8),(4,23)]:
        p=odd_limited(k,n)
        print('only parity',k,2*n+1,'orbits',sum(p),'coefficients',*p)
