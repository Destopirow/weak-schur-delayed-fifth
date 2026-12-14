#!/usr/bin/env python3
"""Pure Python, no solver, no node cap: relax each placement to one colour."""
from itertools import combinations
import argparse

def pack(values):
    return sum(1<<x for x in set(values))

def readmask(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit

def windows(n,h):
    # These on-axis windows start beyond all their possible lags.
    for start in range(62,n//h-59):
        yield pack(h*i for i in range(start,start+61))
    for r in range(1,h//2+1):
        seq=[abs(x) for x in range(-n,n+1) if x%h==r and (2*r!=h or x>0)]
        assert len(seq)==len(set(seq)) and all(x and x%h for x in seq)
        for k in range(len(seq)-60):
            yield pack(seq[k:k+61])

def bounded_placements(limit=650):
    for d in range(1,(limit-1)//63+1):
        for a in range(1,limit-63*d+1):
            yield a,d,max(197,a+63*d)

def necessary(n,d,a):
    fixed=tuple(range(a,a+63*d+1,d))
    A=pack(fixed)
    mask=(1<<(n+1))-2
    for x,y in combinations(fixed,2):
        if A>>(x+y)&1:
            return False,0
        mask &= ~(1<<(x+y))
        if y!=2*x:
            mask &= ~(1<<(y-x))
    avail=mask&~A
    assert not A&~mask
    raw=[]
    for h in range(1,n//67+1):
        bound=62 if n>=197*h else 67
        raw.append(pack(range(h,(bound+1)*h,h)))
    for h in range(1,n//62+1):
        if pack(range(h,63*h,h))&mask:
            continue
        raw.extend(windows(n,h))
    C=sorted({p&avail for p in raw if not p&A},key=lambda v:(v.bit_count(),v))
    if C and C[0]==0:return False,0
    reduced=[]
    for p in C:
        if not any(p&q==q for q in reduced):
            reduced.append(p)
    nodes=0
    def search(a,slots,need):
        nonlocal nodes
        nodes+=1
        if not need:return True
        m=min(need,key=lambda t:(t.bit_count(),t))
        if not m:return False
        examined=0
        for p in readmask(m):
            P=1<<p
            to_remove=0
            for x in readmask(a):
                to_remove|=1<<(x+p)
                # When the positive difference equals a summand it is
                # not a weak triple. It is already selected in that case.
                to_remove|=1<<abs(x-p)
            option=slots&~(to_remove|examined|P)
            pending=[u&option for u in need if not u&P]
            if search(a|P,option,pending):return True
            examined|=P
        return False
    return search(A,avail,reduced),nodes

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--report',default=None)
    a=p.parse_args()
    found=[];N=0;work=0
    for start,step,n in bounded_placements():
        good,count=necessary(n,step,start);work+=count;N+=1
        if good:found.append((step,start))
    print('PLACEMENTS',N,'SEARCH_NODES',work,'REMAINING',found)
    assert N==3035 and found==[(3,8),(3,10),(3,11),(4,6),(4,10),(4,14)]
    if a.report:
        from pathlib import Path
        Path(a.report).write_text(f'{N} {work} {found}\n',encoding='ascii')
