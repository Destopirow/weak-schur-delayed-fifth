"""Count full interval completions of the first matched geometries.
No SAT dependencies; positions 1-based, labels 0..4."""
from pathlib import Path
from itertools import combinations
from math import prod
from functools import lru_cache
import sys
def calc(row):
 a,b,*Y=row;X=tuple(sorted(Y));S=(0,a,b);n=b+X[-1]
 assert len(set(X))==10 and all(y-2*x in S for x,y in zip(Y[::2],Y[1::2]))
 P={x+s:c for c,s in enumerate(S,2) for x in X}
 assert len(P)==30 and max(P)==n
 U={y-x for x,y in combinations(X,2)}-P.keys()
 D=[0]+[31]*n
 for x,c in P.items():D[x]=1<<c
 for x in U:D[x]=3
 D[min(U)]=1
 E=[(i,j,i+j) for i in range(1,n) for j in range(i+1,n+1-i)]
 witness=[];nodes=0
 def rec(D):
  nonlocal nodes
  nodes+=1
  while True:
   degree=[0]*(n+1);changed=False
   for e in E:
    i,j,k=e;bad=D[i]&D[j]&D[k]
    if not bad:continue
    V=[x for x in e if D[x].bit_count()>1]
    if not V:return 0
    if len(V)==1:
     D[V[0]]^=bad;assert D[V[0]];changed=True
    else:
     for x in V:degree[x]+=4-len(V)
   if not changed:break
  if not max(degree):
   if not witness:
    w=[-1]+[(d&-d).bit_length()-1 for d in D[1:]]
    assert all(not w[i]==w[j]==w[k] for i,j,k in E)
    assert all(w[x+s]==c for c,s in enumerate(S,2) for x in X)
    witness.append(''.join(map(str,w[1:])))
   return prod(d.bit_count() for d in D[1:])
  x=max(range(1,n+1),key=lambda j:(degree[j]>0,-D[j].bit_count(),degree[j]))
  assert degree[x]>0
  z=0
  for c in range(5):
   if D[x]>>c&1:
    q=D[:];q[x]=1<<c;z+=rec(q)
  return z
 value=rec(D)
 print(n,a,b,X,value,nodes,witness,flush=True)
 return value
if __name__=='__main__':
 rows=sorted([list(map(int,s.split())) for s in open(sys.argv[1])],key=lambda r:r[1]+max(r[2:]))
 for row in rows:calc(row)
