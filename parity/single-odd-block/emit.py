#!/usr/bin/env python3
"""Emit exact odd-block obstructions; 5-colour formula is the late case."""
import argparse
from itertools import combinations
from pathlib import Path

def formula(k,N):
    v={(x,c):k*(x-1)+c+1 for x in range(1,N+(N+1)//2+1) for c in range(k)}
    F=[]
    for x in range(1,N+1):
        row=[v[x,c] for c in range(k)]
        F.append(row)
        F.extend([-a,-b] for a,b in combinations(row,2))
        if k<5:
            if x==1:
                F.append([v[1,0]])
            if x>=3 and x%2==1:
                for c in range(k):
                    F.append([-v[x,c],v[x-2,c]]+([v[x-2,c-1]] if c else []))
                    F.append([-v[x-2,c],v[x,c]]+([v[x,c+1]] if c<k-1 else []))
        elif x%2==0:
            for c in range(1,k):
                F.append([-v[x,c],*(v[z,c-1] for z in range(2,x,2))])
    for i in range(1,N+1):
        for j in range(i+1,N-i+1):
            F.extend([-v[i,c],-v[j,c],-v[i+j,c]] for c in range(k))
    if k<5:
        return F
    assert (k,N)==(5,142)
    for c,p in enumerate([1,3,9,24,67]):
        F.append([v[2*i,c] for i in range(1,p+1)])
        for i in range(1,72):
            here=v[2*i-1,c]
            seen=v[N+i,c]
            F.append([-here,seen])
            if i==1:
                F.append([-seen,here])
            else:
                prev_seen=v[N+i-1,c]
                F.extend([[-prev_seen,seen],[-seen,prev_seen,here],[-prev_seen,-here,v[2*i-3,c]]])
            if i>p:
                F.append([-here,-v[2*(i-p)-1,c]])
    F.extend([-v[2*i,4]] for i in range(1,34))
    F.extend([-v[2*i-1,4]] for i in range(1,18))
    F.append([v[2*i-1,4] for i in range(18,27)])
    F.extend([v[2*i-1,4]] for i in range(26,52))
    F.extend([-v[2*i,4]] for i in range(52,72))
    return F

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('k',type=int);a.add_argument('n',type=int);a.add_argument('path',type=Path)
    b=a.parse_args()
    F=formula(b.k,b.n)
    b.path.write_text("p cnf %s %s\n"%(max(abs(x) for c in F for x in c),len(F))+
        ''.join(' '.join(map(str,c))+' 0\n' for c in F),encoding='ascii')
