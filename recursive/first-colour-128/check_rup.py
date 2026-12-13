#!/usr/bin/env python3
"""Independent builder and six-step RUP check for the first-colour cap."""
import json,itertools,sys
from pathlib import Path

L=12
N=650
W=tuple(range(1,25))+tuple(range(639,651))
CS=range(5)

def events(n,P,h):
    w=max(x for x,c in P)
    S=set()
    # The only bad starts are outside the allowed h-window, or the cases
    # with equal summands forced by a repeated old colour.
    for x in range(1,n-w+1):
        if not 1<=x+h<=n:
            S.add(tuple((x+i,c) for i,c in P))
    for i,c in P:
        x=abs(h-i)-min(h,i)
        if 1<=x<=n-w and 1<=x+h<=n:
            S.add(tuple(sorted([(x+j,d) for j,d in P]+[(x+h,c)])))
    return sorted(S)

def shape_ok(P,h):
    assert P==tuple(sorted(P)) and P[0][0]==0
    assert len(P)==len({i for i,_ in P})==len({c for _,c in P})
    assert all(c in CS for _,c in P)
    assert h not in {i for i,_ in P}
    assert max(max(i for i,_ in P),h)-min(0,h)<=L

def embed(x,t):
    return x if x<=24 else t-(650-x)

def make(rows):
    ids={};E={};F=[]
    def var(key):
        if key not in ids:
            ids[key]=len(ids)+1
        return ids[key]
    def v(i,c):
        assert i in W and c in CS
        return var(('colour',i,c))
    for x in W:
        A=[v(x,c) for c in CS]
        F.append(A)
        F.extend([-a,-b] for a,b in itertools.combinations(A,2))
        if x<=24:
            F.extend([-v(x,c),*(v(y,c-1) for y in range(1,x))] for c in range(1,5))
        for y in W:
            if x<y and x+y in W:
                F.extend([-v(x,c),-v(y,c),-v(x+y,c)] for c in CS)
    D=var(('root',1))
    F.extend([[D],[v(650,0)],[v(2,1)]])
    H={}
    def threshold(P,d):
        assert 1<=d<=130
        if len(P)==1:
            assert P==((0,0),)
            return D if d==1 else None
        if (P,d) not in H:
            z=H[P,d]=var(('threshold',P,d))
            if d>1:
                F.append([-z,threshold(P,d-1)])
        return H[P,d]
    for P,h,ignored,children in rows:
        P=tuple(map(tuple,P))
        shape_ok(P,h)
        discovered=events(N,P,h)
        # Check both tails explicitly; the affine form of every position
        # lies uniformly in one window for all lengths >=129.
        for t in (129,130,143,191,651,1000):
            abstract=[tuple((embed(x,t),c) for x,c in Q) for Q in discovered]
            assert abstract==events(t,P,h)
            assert all(tuple(sorted(Q))==Q for Q in abstract)
        assert len(ignored)==len(set(ignored))
        assert all(0<=j<len(discovered) for j in ignored)
        negatives=[-v(abs(h-i),c) for i,c in P]
        for j,Q in enumerate(discovered):
            if j in ignored:
                continue
            if len(Q)==1:
                negatives.append(v(*Q[0]))
            else:
                if Q not in E:
                    z=E[Q]=var(('event',Q))
                    F.extend([-z,v(i,c)] for i,c in Q)
                negatives.append(E[Q])
        assert len(children)==len({c for c,_ in children})
        assert not {t for _,t in P}&{c for c,_ in children}
        for c,k in children:
            X=tuple(sorted((i-min(0,h),b) for i,b in P+((h,c),)))
            negatives.append(-threshold(X,k))
        need=threshold(P,2-len(ignored)+sum(m for _,m in children))
        if need:
            negatives.append(need)
        F.append(negatives)
    return len(ids),F

def rup(F,A):
    truth={-a for a in A}
    if any(-a in truth for a in truth):
        return True
    while True:
        changed=False
        for C in F:
            if any(a in truth for a in C):
                continue
            pending=[a for a in C if -a not in truth]
            if not pending:
                return True
            if len(pending)==1:
                truth.add(pending[0])
                changed=True
        if not changed:
            return False

if __name__=='__main__':
    j,c,d=map(Path,sys.argv[1:])
    spec=json.loads(j.read_text())
    assert spec['L']==12 and spec['d']==1
    n,F=make(spec['tests'])
    assert (n,len(F))==(1697,5630)
    d.write_text(f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,C))+' 0\n' for C in F))
    for i,row in enumerate(c.read_text().splitlines(),1):
        R=list(map(int,row.split()))
        assert R[-1]==0 and all(a and abs(a)<=n for a in R[:-1])
        assert rup(F,R[:-1]),(i,R)
        F.append(R[:-1])
    assert i==6 and F[-1]==[]
    print('Six-step RUP verified against independently regenerated clauses')
