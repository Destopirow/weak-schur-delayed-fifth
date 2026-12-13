"""When the selected contact equations on every bucket have rank <=1,
those equations use a matching of pairs of buckets."""
from starpairs import *
from itertools import permutations
B,G=init()
T=list(open('out/ten-types'))[0].split()[1]
e=dict(zip(combinations(range(10),2),map(int,T)))
edge={k:e[2*k[0],2*k[1]] for k in combinations(range(5),2)}
perms=[p for p in permutations(range(5)) if len({edge[i,j]==edge[tuple(sorted((p[i],p[j])))] for i,j in edge})==1]
def pe(e,p):return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in e))
def pr(t,p):return norm(tuple(t[i] for i in p))
def canonical(a,b):
 return min(tuple(sorted([pr(a,p),pr(b,p)])) for p in perms)
H=defaultdict(dict)
for t,K in G.items():
 if sum(x!=0 for x in t)==2:
  assert sorted(abs(x) for x in t if x) in [[1,1],[1,2]]
  continue
 assert len({(a,b) for u,a,b in K})==1
 a,b=next(iter(K))[1:]
 H[a,b][t]=len(K)
assert len(H)==15
for p in perms:
 assert {pe(e,p) for e in H}==set(H)
 assert all(any(pr(t,p) in V for V in H.values()) for t in G if sum(x!=0 for x in t)>2)
print('weights',Counter(x for V in H.values() for x in V.values()),flush=True)
assert max(max(V.values()) for V in H.values())==4
cover=set()
for e,f in combinations(H,2):
 if set(e).intersection(f):continue
 for a,x in H[e].items():
  if x>=2:
   for b,y in H[f].items():
    if y>=2:cover.add(canonical(a,b))
print('double',len(cover),flush=True)
m=0
for L in combinations(H,5):
 if len(set(sum(L,())))<10:continue
 m+=1
 for e in L:
  for a,x in H[e].items():
   if x<4:continue
   loc=min(({canonical(a,b) for b in H[f]} for f in L if f!=e),key=lambda v:len(v-cover))
   cover.update(loc)
print('perfect',m,'total',len(cover),flush=True)
with open('out/starmatch.lst','w') as f:
 for a,b in sorted(cover):print('S',2,*a,*b,file=f)
