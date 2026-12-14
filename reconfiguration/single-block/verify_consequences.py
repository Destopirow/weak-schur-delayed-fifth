from pathlib import Path
from collections import defaultdict
from itertools import combinations
import json
base=Path(__file__).resolve().parent
D=json.loads((base/'out/component.json').read_text())
f={int(n):c for n,c in D['frozen'].items()}
F={c:sorted(n for n,t in f.items() if c==t) for c in range(5)}
Q={2,52,57,171,176,179,180}
B=set(F[1]);K={6,10,14,18,36,40,41,44,48,53,60,65,69,73,155,156,167,172,183,187,188}
W=set(range(1,208))-B-Q
U=W|{208}
def triples(A,n):
 return [tuple(sorted((i,j,i+j))) for i,j in combinations(sorted(A),2) if i+j<=n and i+j in A]
def completions(A,n):
 return {z for a,b in combinations(sorted(A),2) for z in (a+b,b-a) if z<=n and z not in (a,b)}
assert len(B)==35 and len(Q)==7 and not B&Q and K<B and len(W)==165
assert not triples(B|Q,207)
assert U<=completions(K,208)
for a,b in [(1,207),(36,172),(17,191),(12,196),(39,169)]:
 assert a+b==208 and f[a]==f[b]
assert len({f[a] for a in [1,36,17,12,39]})==5
group=[F[t] for t in (0,2,3,4)]
feasible=[list(g) for g in group]
assert all(set(g)<=W for g in feasible)
T=triples(W,207)
def masks(U,tr,base):
 # Plain tuple semantics; enumerate every witness pair of a colour twice
 # to fix or reject any domains, without using bit-shift propagation.
 adj=defaultdict(set)
 for e in tr:
  for a,b,z in ((e[0],e[1],e[2]),(e[0],e[2],e[1]),(e[1],e[2],e[0])):
   adj[a,b].add(z)
 M={i:set(c) for i,c in base.items()}
 while True:
  changed=False
  forced=defaultdict(list)
  for a,d in M.items():
   if not d:return
   if len(d)==1:forced[next(iter(d))].append(a)
  for c,L in forced.items():
   for a,b in combinations(sorted(L),2):
    for z in adj[a,b]:
     if c in M[z]:
      M[z].remove(c);changed=True
      if not M[z]:return
  if not changed:return M
active=set(range(1,208))
allT=triples(active,207)
m={i:{f[i]} if i in f and i not in B else set(range(5)) for i in active}
p=masks(active,allT,m)
remaining={i:sorted(p[i]-{1}) for i in B if p[i]!={1}}
assert remaining=={40:[4],48:[4],160:[0],184:[4],188:[4]},remaining
for i,cs in remaining.items():
 for c in cs:
  q={k:set(t) for k,t in p.items()};q[i]={c};assert masks(active,allT,q) is None
print('DIRECT_TRIPLES_COMPONENT_IMPLICATION',len(T),len(allT),sorted(remaining.items()))
