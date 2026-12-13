"""Two exceptional pairs: glue weak two-colour difference tables on seven points."""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json
from eight_independent import normalize

def diffs(xs):
    return {b-a for a,b in combinations(xs,2)}
def valid(colour,a,b):
    return colour[a]!=colour[b] or colour.get(a+b)!=colour[a]
def extend(colour, fresh):
    if not set(colour)<=fresh: return
    missing=sorted(fresh-set(colour))
    pairs=list(combinations(sorted(fresh),2))
    for bits in product([0,1],repeat=len(missing)):
        q=colour | dict(zip(missing,bits))
        if all(valid(q,a,b) for a,b in pairs):
            yield tuple(d for d in sorted(q) if q[d]==0)

def embed(A,B):
    # positive slope carrying B onto A, or None
    if normalize(A) != normalize(B): return None
    slope=F(A[-1]-A[0],B[-1]-B[0])
    return slope,A[0]-slope*B[0]

def main():
    eight=[(tuple(a),set(z)) for a,z in json.loads(Path('8-tables.json').read_text())]
    nine=[(tuple(a),set(z)) for a,z in json.loads(Path('9-tables.json').read_text())]
    complement=defaultdict(list)
    for X in sorted({a for a,z in eight}):
        for i,b in enumerate(X):
            Y=X[:i]+X[i+1:]
            complement[normalize(Y)].append((Y,b))
    def new_points(A, removed):
        L=tuple(x for x in A if x not in removed)
        hits=set()
        for R,b in complement[normalize(L)]:
            gain,shift=embed(L,R)
            y=gain*b+shift
            if y not in A:
                hits.add(y)
        return hits
    def canonical(A,z,E,into):
        # Matched eight-/nine-point reference fixes the palette of a subset.
        X=tuple(sorted(A))
        E=frozenset(tuple(sorted(edge)) for edge in E)
        old={b-a for a,b in E};fresh={b-a for a,b in combinations(X,2) if (a,b) not in E}
        if fresh&old: return
        assert diffs(into) <= fresh
        q={d:int(d not in z) for d in diffs(into)}
        base=normalize(X)
        g=F(base[-1],X[-1]-X[0])
        for z2 in extend(q,fresh):
            reference = X[1]-X[0]
            if reference in old:
                reference = min(fresh)
            z3 = z2 if reference in z2 else tuple(sorted(fresh-set(z2)))
            row=tuple(sorted(tuple(X.index(y) for y in e) for e in E))
            yield (base,row,tuple(int(g*d) for d in z3))
    ans=defaultdict(set); shapes=defaultdict(set); scanned=Counter()
    for A,z in nine:
        for p,q in combinations(A,2):
            for y in new_points(A,{p,q}):
                scanned['incident']+=1
                E=((p,y),(q,y))
                ans['incident'].update(canonical((*A,y),z,E,A))
    for A,z in eight:
        extend_at={p:new_points(A,{p}) for p in A}
        for p,q in combinations(A,2):
            for y,w in product(extend_at[p],extend_at[q]):
                if y==w: continue
                scanned['disjoint']+=1
                E=((p,y),(q,w))
                ans['disjoint'].update(canonical((*A,y,w),z,E,A))
    for a,cases in ans.items():
        print(a,'splices',scanned[a],'position patterns',len({x for x,e,z in cases}),
              'sets with marked exceptional edges',len({(x,e) for x,e,z in cases}), 'with fresh palettes',len(cases))
        for row in sorted(cases):
            print(row)
    all_cases = sorted(set.union(*ans.values()))
    assert len(ans['incident']) == 10 and len(ans['disjoint']) == 4
    assert len({x for x,e,z in all_cases}) == 14
    anchored = []
    for X,E,Z in all_cases:
        shifts = {X[j]-2*X[i] for i,j in E}
        if min(shifts) <= 0:
            continue
        fresh = {X[j]-X[i] for i,j in combinations(range(10),2) if (i,j) not in E}
        old = [{x+h for x in X} for h in shifts]
        if any(A&B for A,B in combinations([fresh,*old],2)):
            continue
        if any(a+b in A for A in old for a,b in combinations(A,2)):
            continue
        anchored.append((X,E,Z,tuple(sorted(shifts))))
    expected = ((0,1,3,4,5,6,7,8,9,11),((0,8),(1,9)),(1,2,4,8,11),(9,))
    assert anchored == [expected], anchored
    print('three-anchor survivor',*anchored)
    Path('10-tables.json').write_text(json.dumps(all_cases)+"\n")

if __name__=='__main__': main()
