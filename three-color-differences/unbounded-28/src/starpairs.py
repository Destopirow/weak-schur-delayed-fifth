"""Contact-equation filter for five independent dyads.
Bucket e is an unordered pair of dyads of the same base packet.
"""
from packet5 import *
from fractions import Fraction
def init():
 X=[tuple(2*(1+i%2) if i//2==j else 0 for j in range(5)) for i in range(10)]
 T=list(open('out/ten-types'))[0].split()[1]
 e=dict(zip(combinations(range(10),2),map(int,T)))
 # Every edge between two distinct pairs is the same fresh colour.
 edge={k:e[2*k[0],2*k[1]] for k in combinations(range(5),2)}
 assert all(e[2*i+a,2*j+b]==edge[i,j] for i,j in edge for a,b in product([0,1],repeat=2))
 perms=[p for p in __import__('itertools').permutations(range(5)) if len({edge[i,j]==edge[tuple(sorted((p[i],p[j])))] for i,j in edge})==1]
 assert len({tuple(sorted((p[0],p[1]))) for p in perms})==10
 assert len(perms)==20
 # For each binary assignment choose one witness pair. May choose the
 # first two, or prefer adjacency to reduce cross-pair complexity.
 pairs=set()
 for w in product([1,2],repeat=5):
  F=[(i,j) for i,j in edge if edge[i,j]==w[i]==w[j]]
  assert len(F)>=2
  E=next(((a,b) for a,b in combinations(F,2) if not set(a).isdisjoint(b)),None)
  if E is None:E=F[0],F[1]
  pairs.add(E)
 assert len(pairs)==15
 print(len(pairs),pairs)
 # For each pair of dyads, there are 12 possible AP completions using
 # one vertex from each. Equate the vertex produced at both buckets,
 # preserving any shared vertex.
 by=defaultdict(set)
 G=defaultdict(set)
 for a,b in pairs:
  S=sorted(set(a+b))
  for C in product([0,1],repeat=len(S)):
   D={j:X[2*j+k] for j,k in zip(S,C)}
   for u,v in product(ap(D[a[0]],D[a[1]]),ap(D[b[0]],D[b[1]])):
    t=norm(sub(u,v))
    if not t:continue
    by[a].add((u,t));by[b].add((v,t))
    G[t].add((u,a,b))
 return by,G
def rref(R):
 B=[]
 for row in R:
  R0=list(row)
  for j,t in B:
   if not R0[j]:continue
   a=R0[j]
   R0=[x-a*y for x,y in zip(R0,t)]
  if not any(R0):continue
  j=next(i for i,x in enumerate(R0) if x);a=R0[j]
  R0=tuple(Fraction(x,a) for x in R0)
  B=[(i,tuple(x-a[j]*y for x,y in zip(a,R0))) if a[j] else (i,a) for i,a in B]
  B.append((j,R0));B.sort()
 return tuple(a for i,a in B)
if __name__=='__main__':
 B,G=init()
 print('all',len(G),Counter(len(W) for W in G.values()))
 print('bucket',[(b,len(z)) for b,z in B.items()])
 A=B[0,1]
 P=defaultdict(set)
 for z,t in A:P[t].add(z)
 print('first',len(P),Counter((sum(x!=0 for x in t),len(z)) for t,z in P.items()))
 print('roots outside',Counter(t[4] for t in P))
 with open('out/stars.txt','w') as f:
  print(len(G),file=f)
  edges=list(combinations(range(5),2))
  for t,C in sorted(G.items()):
   print(*t,len(C),file=f)
   for z,a,b in sorted(C):print(*z,edges.index(a),edges.index(b),file=f)
