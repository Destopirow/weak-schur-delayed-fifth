"""Reconstruct the rational finite reduction and a second SAT encoding."""
from fractions import Fraction as F
from itertools import combinations,permutations
from collections import defaultdict
from collections import deque
from pathlib import Path
import argparse
E = [
    (tuple(range(9,19)),(1,2,4,8),(3,5,6,7)),
    ((9,10,12,13,14,15,16,17,18,20),(1,2,4,8,11),(3,5,6,7)),
]
SETS=[z[0] for z in E]
def mul(t,f):return t[0]*f,t[1]*f
def flip(t):return 1-t[0],-t[1]
def value(t,q):return t[0]*q+t[1]
def encounter(v,w):
    a,b=(v[k]-w[k] for k in range(2))
    if not a:
        return 'all' if not b else None
    return -b/a
def qsets(S):
    # Each expression is in units of d, an affine function of M/d.
    x={k:(F(0),F(k)) for k in S}
    y={k:[(F(1,2),F(k,2)),(F(-1),F(2*k))] for k in S}
    z={k:[mul(v,F(1,2)) for v in y[k]]+[mul(v,F(2)) for v in y[k]] for k in S}
    distinct=[(F(0),F(0)),(F(1,2),F(0)),(F(1),F(0))]
    distinct+=list(x.values())+[v for k in S for v in y[k]+z[k]]
    assert len(distinct)==len(set(distinct))
    R={q for v,w in combinations(distinct,2) if (q:=encounter(v,w)) is not None and q>=max(S)}
    for k,l in combinations(S,2):
        cross=[(flip(x[k]),flip(x[l]))]+[(v,w) for v in y[k] for w in y[l]]
        for v,w in cross:
            for A in SETS:
                for a,b in permutations(A,2):
                    q=encounter(mul(v,F(1,a)),mul(w,F(1,b)))
                    assert q!='all'
                    if q is not None and q>=max(S) and 0<value(v,q)*max(A)<=q*a:
                        R.add(q)
    for k in S:
        root=flip(x[k])
        for A in SETS:
            for a in A:
                sticky=set()
                hits=defaultdict(set)
                for l in S:
                    if l==k:continue
                    for b in A:
                        if a==b:continue
                        for w0 in z[l]:
                            q=encounter(mul(root,F(1,a)),mul(flip(w0),F(1,b)))
                            if q=='all':
                                sticky.add(l)
                            elif q is not None and q>=max(S) and 0<(q-k)*max(A)<=q*a:
                                hits[q].add(l)
                assert len(sticky)<7
                R.update(q for q,t in hits.items() if len(t|sticky)>=7)
    return R
def close(R):
    seed={F(0),F(1),F(1,2),F(1,3),F(2,3)}
    for S,A in zip(SETS,R):
        for q in A:
            for k in S:
                p=k/q
                if p>F(1,2):seed|={p,1-p}
    todo=deque(seed)
    while todo:
        y=todo.popleft()
        cases=[2*y] if F(1,4)<y<F(1,2) else [2*y-1] if F(1,2)<y<F(3,4) else []
        for x in cases:
            if x not in seed:
                seed.add(x);todo.append(x)
    assert seed=={1-y for y in seed}
    return seed
def finite():
    R=[qsets(s) for s in SETS]
    assert list(map(len,R))==[1381,1302]
    while True:
        P=close(R)
        S=[{q for q in A if set(k/q for k in s)<=P} for s,A in zip(SETS,R)]
        print('sizes',len(P),list(map(len,R)),flush=True)
        if S==R:
            return sorted(P),[sorted(s) for s in R]
        R=S
def cnf(P,R):
    from pysat.formula import IDPool
    from pysat.card import CardEnc,EncType
    ids=IDPool()
    f=[]
    p={z:ids.id(('point',z)) for z in P}
    V=set(P)-{0}
    for groups,which in zip(E,R):
        for q in which:
            for group in groups: V.update(k/q for k in group)
    colors={d:{c:ids.id(('color',d,c)) for c in range(3)} for d in sorted(V)}
    def one(x):
        f.append(x)
        f.extend([-a,-b] for a,b in combinations(x,2))
    f.extend([[p[0]],[p[1]]])
    for labs in colors.values():one(list(labs.values()))
    for side in (0,1):
        for c in range(3):
            def position(x):return p[1-x if side else x]
            cover={z:[] for z in P if z}
            modes=[]
            matches=[]
            usage=defaultdict(list)
            if (side,c)!=(0,0):
                match=ids.id(('match',side,c));modes.append(match)
                for d in P[1:]:
                    if 2*d not in p:continue
                    v=ids.id(('pair',side,c,d))
                    f.append([-v,match]);matches.append(v)
                    for z in (d,2*d):
                        f.extend([[-v,position(z)],[-v,colors[z][c]]])
                        usage[z].append(v);cover[z].append(v)
                for u in usage.values():
                    f.extend([-a,-b] for a,b in combinations(u,2))
                target=CardEnc.equals(matches,5,vpool=ids,encoding=EncType.seqcounter)
                f.extend([-match]+z for z in target.clauses)
            for j,(groups,which) in enumerate(zip(E,R)):
                for q in which:
                    for swap in (0,1):
                        if (side,c)==(0,0) and (swap or 2*max(groups[0])<=q):continue
                        v=ids.id(('exception',side,c,j,q,swap));modes.append(v)
                        remaining=[a for a in range(3) if a!=c]
                        lab=(c,remaining[swap],remaining[1-swap])
                        for color,values in zip(lab,groups):
                            for k in values:
                                d=k/q
                                f.append([-v,colors[d][color]])
                                if color==c:
                                    cover[d].append(v);f.append([-v,position(d)])
            one(modes)
            for d,J in cover.items():f.append([-position(d),-colors[d][c]]+J)
    return f,ids.top
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    from pysat.solvers import Solver
    P,R=finite()
    assert len(P)==549 and list(map(len,R))==[23,15]
    f,n=cnf(P,R)
    with a.out.with_suffix('.cnf').open('w') as w:
        print('p cnf',n,len(f),file=w)
        for c in f:print(*c,0,file=w)
    with Solver(name='g42',bootstrap_with=f,with_proof=True) as s:
        ans=s.solve()
        print('independent endpoint CNF',n,len(f),ans,s.accum_stats(),flush=True)
        assert ans is False
        a.out.with_suffix('.drat').write_text('\n'.join(s.get_proof())+'\n')
if __name__=='__main__':
    main()
