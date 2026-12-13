#!/usr/bin/env python3
"""Rebuild selector CNFs and exhaustively check coverage of all odd words."""
from collections import Counter
from itertools import combinations,groupby
from pathlib import Path
import argparse

def v(i,c):return 5*(i-1)+c+1

def mask(word,L):
    bad=[0]*L
    by=[[i for i,c in enumerate(word,1) if c==str(k)] for k in range(5)]
    for c,G in enumerate(by):
        b=1<<c
        for i,j in combinations(G,2):
            bad[j-i-1]|=b
            z=i+j-1
            if z<=L:
                bad[z-1]|=b
    return sum(b<<(5*i) for i,b in enumerate(bad))

def strong(w):
    return all(len({w[i-1],w[j-1],w[i+j-1]})>1
               for i,j in combinations(range(1,len(w)+1),2) if i+j<=len(w))

def write(N,cc,gg,candidates,output):
    L=N//2
    cores=[int(s,16) for s in cc.read_text().splitlines()]
    assert len(cores)==len(set(cores))=={134:0,135:0,152:32,153:17,158:238,159:205,164:723,165:589,170:2307,171:1644}[N]
    assert all(0<m<1<<(5*L) for m in cores)
    accepted={}
    for line in gg.read_text().splitlines():
        identifier,E,*odds=line.split()
        identifier=int(identifier,16)
        assert len(E)==L and set(E)==set("01234")
        assert sorted("01234",key=E.index)==list("01234")
        assert identifier not in accepted and odds
        for O in odds:
            w=''.join(a+b for a,b in zip(O,E))+O[L:]
            assert len(O)==N-L and mask(O,L)==identifier
            assert strong(w)
        accepted[identifier]=set(odds)
    allO=set();surv=[]
    for line in candidates.read_text().splitlines():
        O,w=line.split()
        assert len(O)==N-L and len(w)==L and O not in allO
        assert sum(1 for _ in groupby(O))<={134:3,135:3,152:4,153:4,158:5,159:5,164:6,165:6,170:7,171:7}[N]
        allO.add(O)
        m=mask(O,L)
        assert m==sum((31-int(z,32))<<(5*i) for i,z in enumerate(w))
        if m in accepted:
            assert O in accepted[m];accepted[m].remove(O);surv.append(O)
        else:
            assert any(m&t==t for t in cores)
    assert not any(accepted.values())
    assert len(allO)=={134:2,135:0,152:142,153:109,158:18110,159:15586,164:80015,165:66462,170:154492,171:117300}[N]
    shapes=[]
    if N==134:
        shapes=["4"*34+"2"*9+"3"*24,"4"*34+"3"*24+"2"*9]
    if N in (152,158,164,170):
        tail=["2"*9,"3"*24,"2"*9]
        for places in combinations(range(4),{152:0,158:1,164:2,170:3}[N]):
            R=[]
            for j in range(4):
                if j in places:
                    R.append("111")
                if j<3:
                    R.append(tail[j])
            shapes.append("4"*34+"".join(R))
    assert set(surv)==set(shapes)
    print('COMPLETE_PROJECTION',N,len(allO),len(surv),flush=True)
    if not cores:
        return
    F=[]
    for x in range(1,L+1):
        F.append([v(x,c) for c in range(5)])
        F.extend([-v(x,c),-v(x,d)] for c,d in combinations(range(5),2))
        for c in (1,2,3,4):
            F.append([-v(x,c),*(v(i,c-1) for i in range(1,x))])
        for i in range(1,(x+1)//2):
            F.extend([-v(i,c),-v(x-i,c),-v(x,c)] for c in range(5))
    for c,k in enumerate([1,3,9,24,67]):
        F.append([v(i,c) for i in range(1,k+1)])
    for i,m in enumerate(cores,5*L+1):
        for z in range(1,5*L+1):
            if m>>(z-1)&1:
                F.append([-i,-z])
    F.append(list(range(5*L+1,5*L+1+len(cores))))
    with output.open('w',encoding='ascii') as f:
        print('p cnf',5*L+len(cores),len(F),file=f)
        for C in F:print(*C,0,file=f)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('N',type=int)
    for name in ('cores','witnesses','candidates','output'):
        a.add_argument(name,type=Path)
    p=a.parse_args();write(p.N,p.cores,p.witnesses,p.candidates,p.output)
