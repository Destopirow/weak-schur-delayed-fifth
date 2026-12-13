#!/usr/bin/env python3
"""Rebuild selector CNFs and exhaustively check coverage of all odd words."""
from collections import Counter
from itertools import combinations,groupby
from pathlib import Path
import argparse

def v(i,c):return 5*(i-1)+c+1

def mask(word,L):
    bad=[0]*L
    for i,j in combinations(range(1,len(word)+1),2):
        if word[i-1]==word[j-1]:
            b=1<<int(word[i-1])
            for k in (j-i,i+j-1):
                if k<=L:
                    bad[k-1]|=b
    return sum(b<<(5*i) for i,b in enumerate(bad))

def strong(w):
    return all(len({w[i-1],w[j-1],w[i+j-1]})>1
               for i,j in combinations(range(1,len(w)+1),2) if i+j<=len(w))

def write(N,cc,gg,candidates,output):
    L=N//2
    cores=[int(s,16) for s in cc.read_text().splitlines()]
    assert len(cores)==len(set(cores))=={158:238,159:205}[N]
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
            assert sum(1 for _ in groupby(O))<=5 and strong(w)
        accepted[identifier]=set(odds)
    allO=set();surv=[]
    for line in candidates.read_text().splitlines():
        O,w=line.split()
        assert len(O)==N-L and len(w)==L and O not in allO
        allO.add(O)
        m=mask(O,L)
        assert m==sum((31-int(z,32))<<(5*i) for i,z in enumerate(w))
        if m in accepted:
            assert O in accepted[m];accepted[m].remove(O);surv.append(O)
        else:
            assert any(m&t==t for t in cores)
    assert not any(accepted.values())
    assert len(allO)=={158:18110,159:15586}[N]
    shapes=[]
    if N==158:
        tail=["2"*9,"3"*24,"2"*9]
        for t in range(4):
            shapes.append("4"*34+''.join(tail[:t])+"1"*3+''.join(tail[t:]))
    assert set(surv)==set(shapes)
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
    print('COMPLETE_PROJECTION',N,len(allO),len(surv),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('N',type=int)
    for name in ('cores','witnesses','candidates','output'):
        a.add_argument(name,type=Path)
    p=a.parse_args();write(p.N,p.cores,p.witnesses,p.candidates,p.output)
