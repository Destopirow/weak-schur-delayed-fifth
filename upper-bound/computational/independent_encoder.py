"""Re-encode a list of boundary tests with an independent SAT encoder.
The mathematical requirements are in the accompanying manuscript.
"""
import argparse
from itertools import combinations
import json
from pathlib import Path
from pysat.formula import IDPool
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
CS=range(5)
def build(doc):
    n,l=doc['N'],doc['L']
    assert 1<=l and 4*l<n<=650
    places=tuple(range(1,2*l+1))+tuple(range(n-l+1,n+1))
    pool=IDPool()
    v={(x,c):pool.id(('point',x,c)) for x in places for c in CS}
    F=[[v[1,0]]]
    for x in places:
        F.append([v[x,c] for c in CS])
        F.extend([-v[x,c],-v[x,d]] for c,d in combinations(CS,2))
        if x<=2*l:
            for c in range(1,5):F.append([-v[x,c]]+[v[y,c-1] for y in range(1,x)])
    for x,y in combinations(places,2):
        if (x+y,0) in v:
            F.extend([-v[x,c],-v[y,c],-v[x+y,c]] for c in CS)
    def atleast(terms,q,guard=()):
        G=[-x for x in set(guard)]
        if q<=0:return
        if len(terms)<q:
            F.append(G);return
        F.extend(G+cl for cl in CardEnc.atleast(terms,bound=q,vpool=pool,encoding=EncType.seqcounter).clauses)
    budget=650-n
    D={c:[pool.id(('deficit',c,i)) for i in range(budget)] for c in CS}
    if budget:
        F.extend(CardEnc.atmost([x for a in D.values() for x in a],bound=budget,vpool=pool,encoding=EncType.seqcounter).clauses)
    if doc.get('shape') is not None:
        shape=doc['shape']
        assert len(shape)==5 and all(0<=d<=budget for d in shape) and sum(shape)==budget
        F.extend([x if i<shape[c] else -x] for c in CS for i,x in enumerate(D[c]))
    holes={}
    for d in range(1,l+1):
        for c in CS:
            for right in (0,1):
                p=range(1,d+1) if not right else range(n-d+1,n+1)
                base=[v[x,c] for x in p]+[v[2*d,c]]+D[c]
                H=[]
                for r in CS:
                    if r!=c:
                        blocks=[pool.id(('hole',d,c,right,r,i)) for i in range(2)]
                        holes[d,c,right,r]=blocks
                        H.extend(-f for f in blocks)
                atleast(base+H,len(H)+2,[v[d,c]])
    pairs={}
    def pair(d,u,r,x):
        key=d,u,r,x
        if key not in pairs:
            t=pool.id(('pair',*key))
            a,b=v[x,u],v[x+d,r]
            F.extend([[-t,a],[-t,b],[t,-a,-b]])
            pairs[key]=t
        return pairs[key]
    for d,c,right,r,h in doc['tests']:
        assert 1<=d<=l and c in CS and r in CS and c!=r and right in (0,1)
        assert h not in (0,d) and abs(h)<=l and abs(h-d)<=l
        u,w=(c,r) if right else (r,c)
        E=set(range(1,1-h))|set(range(n+1-h,n+1-d))
        E.update((h if h>0 else -2*h,h-2*d if h>d else d-2*h))
        terms=holes[d,c,right,r]+[pair(d,u,w,x) for x in sorted(E) if 1<=x<=n-d]
        atleast(terms,2,[v[d,c],v[abs(h),u],v[abs(h-d),w]])
    return F,pool.top

def main():
    p=argparse.ArgumentParser()
    p.add_argument('manifest',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--solver',default='g42');a=p.parse_args()
    j=json.loads(a.manifest.read_text())
    F,nv=build(j)
    print(j['N'],j['L'],len(j['tests']),len(F),nv,flush=True)
    with Solver(name=a.solver,bootstrap_with=F,with_proof=True) as s:
        x=s.solve()
        print(x,s.accum_stats(),flush=True);assert not x
        with a.out.with_suffix('.cnf').open('w') as h:
            print('p cnf',nv,len(F),file=h)
            for c in F:print(*c,0,file=h)
        with a.out.with_suffix('.drat').open('w') as h:
            for line in s.get_proof():print(line,file=h)
if __name__=='__main__':main()
