import gzip
"""Independent emitter for recursive shifted-deficit certificates."""
import argparse,json
from pathlib import Path
from itertools import combinations
from functools import lru_cache
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
CS=range(5)
B=(2,4,10,32,130,652)
def build(doc):
    n,l=doc['N'],doc['L']
    assert 1<=l and 4*l<n<=650
    points=tuple(range(1,2*l+1))+tuple(range(n-l+1,n+1))
    pool=IDPool()
    xvar={(x,c):pool.id(('x',x,c)) for x in points for c in CS}
    clauses=[]
    for x in points:
        clauses.append([xvar[x,c] for c in CS])
        clauses.extend([-xvar[x,c],-xvar[x,r]] for c,r in combinations(CS,2))
        if x<=2*l:
            clauses.extend([-xvar[x,c]]+[xvar[y,c-1] for y in range(1,x)] for c in range(1,5))
    for i,j in combinations(points,2):
        if (i+j,0) in xvar:
            clauses.extend([-xvar[i,c],-xvar[j,c],-xvar[i+j,c]] for c in CS)
    budget=650-n
    tokens={c:[pool.id(('delta',c,z)) for z in range(budget)] for c in CS}
    if budget:
        clauses.extend(CardEnc.atmost([x for z in tokens.values() for x in z],bound=budget,vpool=pool,encoding=EncType.seqcounter).clauses)
    for group in tokens.values():
        clauses.extend([a,-b] for a,b in zip(group,group[1:]))
    def atleast(lits,num,guard):
        off=sorted(set(-v for v in guard))
        if num<=0:return
        if len(lits)<num:clauses.append(off);return
        cnf=CardEnc.atleast(lits,bound=num,vpool=pool,encoding=EncType.seqcounter)
        clauses.extend(off+c for c in cnf.clauses)
    @lru_cache(None)
    def hole(P,j):
        assert 1<=j<=130
        if len(P)==1:
            return tokens[P[0][1]][j-1] if j<=budget else None
        a=pool.id(('hole',P,j))
        if j>1:clauses.append([-a,hole(P,j-1)])
        return a
    @lru_cache(None)
    def occurrence(Q):
        q=[xvar[z] for z in Q]
        if len(q)==1:return q[0]
        u=pool.id(('occurs',Q))
        clauses.extend([-u,v] for v in q)
        clauses.append(q and [u]+[-v for v in q])
        return u
    @lru_cache(None)
    def event_table(P,h):
        # Independently scan the entire feasible domain; no reliance on
        # the discovery program's formula for x at equal addends.
        found={}
        width=P[-1][0]
        for x in range(1,n-width+1):
            placement=tuple((x+i,c) for i,c in P)
            y=x+h
            if not (1<=y<=n):
                Q=placement
                assert Q not in found or found[Q]==x
                found[Q]=x
                continue
            for i,c in P:
                if min(x+i,y)==abs(h-i):
                    Q=tuple(sorted(placement+((y,c),)))
                    assert Q not in found or found[Q]==x
                    found[Q]=x
        return tuple(sorted(found))
    def pattern(d,c,right,r):
        return ((0,c),(d,r)) if right else ((0,r),(d,c))
    def guards(P,h):
        assert 1<=len(P)<=5 and P==tuple(sorted(P)) and P[0][0]==0
        assert len(set(i for i,c in P))==len(set(c for i,c in P))==len(P)
        assert all(c in CS for i,c in P) and all(1<=abs(h-i)<=l for i,c in P)
        return [xvar[abs(h-i),c] for i,c in P]
    for d in range(1,l+1):
        for c in CS:
            for right in (0,1):
                boundary=range(n-d+1,n+1) if right else range(1,d+1)
                beta=[xvar[2*d,c]]+[xvar[x,c] for x in boundary]
                negatives=[-hole(pattern(d,c,right,r),j) for r in CS if r!=c for j in (1,2)]
                atleast(beta+tokens[c]+negatives,2+len(negatives),[xvar[d,c]])
    for d,c,right,r,h in doc['pairs']:
        assert 1<=d<=l and right in (0,1) and r!=c
        P=pattern(d,c,right,r)
        qs=[occurrence(Q) for Q in event_table(P,h)]
        atleast([hole(P,1),hole(P,2)]+qs,2,guards(P,h)+[xvar[d,c]])
    for p,h,omit,include in doc['tests']:
        P=tuple(tuple(a) for a in p)
        g=guards(P,h); E=event_table(P,h)
        assert len(set(omit))==len(omit) and all(0<=j<len(E) for j in omit)
        allowed=set(CS)-{c for _,c in P}
        assert len(set(c for c,j in include))==len(include) and all(c in allowed and j>0 for c,j in include)
        line=[-u for u in g]+[occurrence(Q) for j,Q in enumerate(E) if j not in omit]
        shift=min(0,h)
        for c,j in include:
            next_P=tuple(sorted(tuple((i-shift,z) for i,z in P)+((h-shift,c),)))
            line.append(-hole(next_P,j))
        k=2-len(omit)+sum(j for c,j in include)
        if k<=0:
            continue
        # If the desired threshold exceeds the largest possible deficit,
        # the antecedent simply cannot hold for a true solution.
        if k<=B[5-len(P)]:
            q=hole(P,k)
            if q is not None:line.append(q)
        clauses.append(line)
    return clauses,pool.top

def main():
    p=argparse.ArgumentParser()
    p.add_argument('manifest',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--solver',default='g42')
    p.add_argument('--budget',type=int,default=3500000)
    a=p.parse_args()
    doc=json.loads(gzip.decompress(a.manifest.read_bytes()) if str(a.manifest).endswith('.gz') else a.manifest.read_bytes());F,n=build(doc)
    print(doc['N'],doc['L'],len(doc['pairs']),len(doc['tests']),n,len(F),flush=True)
    with Solver(name=a.solver,bootstrap_with=F,with_proof=True) as s:
        s.conf_budget(a.budget);ans=s.solve_limited()
        print(ans,s.accum_stats(),flush=True)
        if ans is not False: return
        with a.out.with_suffix('.cnf').open('w') as h:
            print('p cnf',n,len(F),file=h)
            for q in F:print(*q,0,file=h)
        with a.out.with_suffix('.drat').open('w') as h:
            for row in s.get_proof():print(row,file=h)
if __name__=='__main__':main()
