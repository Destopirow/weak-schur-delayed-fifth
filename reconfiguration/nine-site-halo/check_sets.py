"""Verify geometry, explicit pair-cover witnesses, and five pairs blocking 208."""
from pathlib import Path
import json
from itertools import combinations, permutations
d=Path(__file__).resolve().parent
F={int(i):t for i,t in json.loads((d/'component.json').read_text())['frozen'].items()}
G=[{i for i,t in F.items() if t==s} for s in (0,2,3,4)]
B={i for i,t in F.items() if t==1}
D=B|{2,52,57,171,176,179,180}
W=set(range(1,208))-D
def pair_covered(A):
    return {z for u,v in combinations(sorted(A),2) for z in (u+v,v-u) if v!=2*u or z==u+v}
X=W.intersection(*(pair_covered(B-{x}) for x in B))
assert len(B)==35 and len(D)==42 and len(W)==165 and len(X)==156
assert W-X=={37,76,77,80,151,152,191,192,206}
lines=[list(map(int,l.split())) for l in (d/'instance.txt').read_text().splitlines()]
assert [len(x)-1 for x in lines[:1]+lines[2:]]==[x[0] for x in lines[:1]+lines[2:]]
assert lines[1]==[4]
assert set(lines[0][1:])==W|{208}
assert [set(l[1:]) for l in lines[2:6]]==G
assert len(lines)==7 and set(lines[-1][1:])==W-X
assert all(g & X for g in G)
assert all(F[u]==F[v] and u+v==208 and u!=v for u,v in [(1,207),(36,172),(17,191),(12,196),(39,169)])
assert len({F[u] for u in (1,36,17,12,39)})==5
exceptions=[(x,y) for x,y in combinations(sorted(B),2) if not (X<=pair_covered(B-{x,y}))]
assert len(exceptions)==39
assert '\n'.join(f'{x}\t{y}' for x,y in exceptions)+'\n'==(d/'possible-two-exceptions.tsv').read_text()
for n,k,pool,known in [(35,20,B,21),(42,19,D,1)]:
    covers=[tuple(map(int,l.split())) for l in (d/f'min-{n}.tsv').read_text().splitlines()]
    assert len(covers)==len(set(covers))==known
    assert all(len(C)==len(set(C))==k and set(C)<=pool and X<=pair_covered(set(C)) for C in covers)
print('Verified 156-site X, all groups meet X, five pairs block 208, 39 exceptional pairs, and direct cover witnesses.')
