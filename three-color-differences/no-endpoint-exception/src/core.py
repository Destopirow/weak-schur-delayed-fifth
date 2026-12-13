"""Independent direct weak-sum CSP for fixed integer sites and palettes."""
from itertools import combinations

E=(tuple(range(9,19)),(9,10,12,13,14,15,16,17,18,20))
C=((1,2,4,8),(1,2,4,8,11))
F=(3,5,6,7)

def pins_packet(t,p):
    X=E[t]
    D={y-x for x,y in combinations(X,2)}
    old=set(X)|(D-set(C[t])-set(F))
    return [(p*x,c) for c,P in enumerate([old,C[t],F]) for x in P]

def possible(sites,pins):
    S=sorted(set(sites))
    if len(S)!=len(sites):return False
    D=sorted({y-x for x,y in combinations(S,2)})
    J={d:i for i,d in enumerate(D)}
    M=[7]*len(D)
    for v,c in pins:
        i=J[v]
        M[i]&=1<<c
        if not M[i]:return False
    A=[[] for d in D]
    for x,y in combinations(D,2):
        k=J.get(x+y)
        if k is not None:
            i,j=J[x],J[y]
            A[i].append((j,k));A[j].append((i,k));A[k].append((i,j))
    def solve(dom,todo):
        pos=0
        while pos<len(todo):
            i=todo[pos];pos+=1
            bit=dom[i]
            for j,k in A[i]:
                if dom[j]==bit and dom[k]&bit:
                    dom[k]&=~bit
                    if not dom[k]:return False
                    if dom[k].bit_count()==1:todo.append(k)
                elif dom[k]==bit and dom[j]&bit:
                    dom[j]&=~bit
                    if not dom[j]:return False
                    if dom[j].bit_count()==1:todo.append(j)
        x=min((i for i,e in enumerate(dom) if e.bit_count()>1),
              key=lambda i:(dom[i].bit_count(),-len(A[i]),i),default=None)
        if x is None:return True
        for bit in (1,2,4):
            if dom[x]&bit:
                d=dom[:]
                d[x]=bit
                if solve(d,[x]):return True
        return False
    return solve(M,[i for i,v in enumerate(M) if v.bit_count()==1])
