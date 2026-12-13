from collections import Counter
from itertools import combinations
from pathlib import Path
import json
base=Path(__file__).resolve().parent
D=json.loads((base.parent/'component.json').read_text())
w=[-1]+list(map(int,D['normal']))
profiles=json.loads(Path('out/tens207.json').read_text())
Q=list(range(36,73,4))
A=list(range(2,111,4))
B=list(range(11,56,4))+list(range(65,110,4))
assert len(profiles)==672
assert sorted(profiles)==sorted([[[0,a,b],[1,0,4],Q] if a<b else [[0,b,a],[1,4,0],Q] for a in A for b in B])
assert all(all(w[x+s]==c for s,c in zip(U,C) for x in X) for U,C,X in profiles)
w[52]=2;w[204]=3
assert all(w[int(x)]==c for x,c in D['frozen'].items())
assert not any(w[a]==w[b]==w[a+b] for a,b in combinations(range(1,208),2) if a+b<208)
assert all(w[x+a]==0 for x in Q for a in A) and all(w[x+b]==4 for x in Q for b in B)
assert not any(all(w[x+s]==c for s,c in zip(U,C) for x in X) for U,C,X in profiles)
T=[tuple(map(int,row.split())) for row in Path('out/census-0.tsv').read_text().splitlines()]
assert len(T)==2*29*25
assert sum(n for c,a,b,n in T)==7291238011864
assert sum(n for c,a,b,n in T if c==1 and a*b)==1194109030424
assert sum(a*b*n for c,a,b,n in T if c==1)==8400989529401
assert sum(n for c,a,b,n in T if c==1 and a*b==672)==106
print('672 profiles; 1,194,109,030,424 active words; 106 with all profiles; gate at 52 checked.')
