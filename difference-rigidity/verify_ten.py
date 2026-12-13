"""Independently decode necessary graph survivors using point coordinates."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
from collections import Counter
from sys import argv
N=10
L=list(combinations(range(1,N+1),2))
T=list(combinations(range(N+1),3))
def eq(i,j,k):
 r=[F(0) for _ in range(N)]
 for x,a in [(i,1),(j,-2),(k,1)]:
  if x:r[x-1]+=a
 return r
def audit(s):
 assert len(s)==len(L)
 E=dict(zip(L,map(int,s)))
 E.update({(0,j):0 for j in range(1,N+1)})
 R={}
 for i,j,k in T:
  if not E[i,j]==E[i,k]==E[j,k]:continue
  v=eq(i,j,k)
  for p,q in sorted(R.items()):
   v=[a-v[p]*b for a,b in zip(v,q)]
  if any(v):
   p=next(i for i,a in enumerate(v) if a)
   R[p]=[a/v[p] for a in v]
 if len(R)!=N-1:
  return 'non-rank-nine '+str(len(R)),None
 w=[F(0)]*N
 free=next(i for i in range(N) if i not in R)
 w[free]=1
 for p in sorted(R,reverse=True):
  w[p]=-sum(R[p][i]*w[i] for i in range(p+1,N))
 a=(0,*w)
 if not all(x<y for x,y in zip(a,a[1:])):
  return 'impossible point order',None
 m=lcm(*(x.denominator for x in a))
 a=tuple(int(x*m) for x in a)
 g=gcd(*a);a=tuple(x//g for x in a)
 d={}
 for (i,j),v in E.items():
  k=a[j]-a[i]
  if k in d and d[k]!=v:return 'distance label contradiction',(a,k)
  d[k]=v
 for i,j in combinations(sorted(d),2):
  if d[i]==d[j]==d.get(i+j):
   return 'distinct-summand conflict',(a,(i,j,i+j),d[i])
 return 'actual',a
for filename in argv[1:]:
 t=Counter();actual=set()
 for line in Path(filename).read_text().splitlines():
  if not line.startswith('candidate '):continue
  z=line.split()[-1]
  status,p=audit(z);t[status]+=1
  print(status,p)
  if status=='actual':actual.add(p)
 print(filename, t, sorted(actual))

# Separately check the claimed classification against the complete log.
expected={(0,*range(9,19)), (0,9,10,*range(12,19),20)}
for filename in argv[1:]:
 lines=Path(filename).read_text().splitlines()
 end=[s.split() for s in lines if s.startswith('end ')]
 assert len(end)==1 and end[0][1:3]==['7971','9'], 'not the full revised enumeration'
 rows=[audit(s.split()[-1]) for s in lines if s.startswith('candidate ')]
 assert len(rows)==9 and {x for k,x in rows if k=='actual'}==expected
 assert Counter(k for k,_ in rows)==Counter({'actual':2,'distinct-summand conflict':7})
