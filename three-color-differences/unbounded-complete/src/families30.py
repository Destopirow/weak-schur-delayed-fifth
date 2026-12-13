"""Exact affine residuals for translated packets."""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import combinations,permutations
from collections import Counter
from q9right import T,A,B
import sys
def mul(p,k):return tuple(k*t for t in p)
def add(p,q):return tuple(a+b for a,b in zip(p,q))
def sub(p,q):return tuple(a-b for a,b in zip(p,q))
def canon(v):
 h=gcd(*v)
 if not h:return v
 if next(x for x in v if x)<0:h=-h
 return tuple(x//h for x in v)
def eliminate(rows,m):
 M={}
 for v in rows:
  for i,w in sorted(M.items()):
   if v[i]:v=canon(sub(mul(v,w[i]),mul(w,v[i])))
  if any(v):
   i=next(i for i,x in enumerate(v) if x)
   assert i<m;M[i]=v
 free=[m]+[i for i in range(m) if i not in M]
 V=[tuple(F(i==j) for j in free) for i in range(m+1)]
 for i,w in sorted(M.items(),reverse=True):
  V[i]=tuple(-sum(w[j]*V[j][k] for j in range(i+1,m+1))/w[i] for k in range(len(free)))
 g=lcm(*(a.denominator for v in V for a in v))
 return [tuple(int(a*g) for a in v) for v in V]
def trim(E):
 div=gcd(*(a for v in E for a in v))
 return [tuple(a//div for a in v) for v in E]
def arm(z,O,k,b):
 for a in range(k+1):
  if a:z=sub(mul(z,2),O) if a%2 else mul(z,2)
  yield sub(O,z) if b else z
def spec(r,s,V):
 x,d,y,e,O=V;Z=mul(O,0)
 return [add(x,mul(d,i)) for i in T[r]]+[add(y,mul(e,i)) for i in T[s]]+[Z,Z]
def emit(r,s,V,md,cy,links):
 x,d,y,e,O=V;Z=mul(O,0);P=spec(r,s,V)
 X=P[:9];Y=P[9:18];W={Z,O}
 if not md:W.add(tuple(z//2 for z in O))
 if cy:W.update(tuple(a*z//3 for z in O) for a in (1,2))
 mask=0
 for i,j,a,b in links:
  u=list(arm(P[i],O,a,9<=i<=17 or i==19));v=list(arm(P[j],O,b,9<=j<=17 or j==19))
  assert u[-1]==v[-1]
  assert not mask&((1<<i)|(1<<j))
  mask|=(1<<i)|(1<<j);W.update(u);W.update(v)
 assert len(W)<=30
 if len(W)<30:return
 assert set(X)<=W and {sub(O,q) for q in Y}<=W
 if Z in X or Z in Y:return
 R=W-{Z}-set(X);pairs=[]
 while R:
  v=next(h for h in R if not all(k%2==0 for k in h) or tuple(k//2 for k in h) not in R)
  w=mul(v,2)
  assert w in R
  pairs.append((v,w));R.remove(v);R.remove(w)
 assert len(pairs)==10
 yield (r,s,V,sorted(W),X,Y,sorted(pairs))
def family(line):
 _,r,s,md,res,rank,*L=line.split()
 r,s,md,res,rank=map(int,(r,s,md,res,rank));assert len(L)%4==0 and res in (0,2)
 links=list(zip(*([iter(map(int,L))]*4)))
 V=[tuple(int(i==j) for j in range(5)) for i in range(5)]
 O=V[-1];P=spec(r,s,V);rows=[]
 for bit,index in [(1,8),(2,17)]:
  if md&bit:rows.append(sub(P[index],O))
 for i,j,a,b in links:
  p=list(arm(P[i],O,a,9<=i<=17 or i==19))[-1];q=list(arm(P[j],O,b,9<=j<=17 or j==19))[-1]
  rows.append(sub(p,q))
 V=eliminate(rows,4);assert len(V[0])==5-rank
 V=[mul(v,6) for v in V]
 yield from emit(r,s,V,md,res==2,links)
def poss(Fm):
 r,s,V,W,X,Y,pairs=Fm
 x,d,y,e,O=V
 if len(x)!=2:return True
 lo,hi=F(0),F(1)
 for a,b in [x,d,y,e]+[v for v in W if any(v)]+[sub(O,v) for v in W if v!=O]:
  if b>0:lo=max(lo,F(-a,b))
  elif b<0:hi=min(hi,F(-a,b))
  elif a<=0:return False
 return lo<hi
def fixed(Fm,U):
 r,s,V,W,X,Y,pairs=Fm
 x,d,y,e,O=V
 C={v:0 for v in X}
 for b,L in enumerate([A[r],B[r]],1):
  for z in L:
   if C.setdefault(mul(d,z),b)!=b:return None
 for i,T in enumerate(pairs):
  for v in T:
   b=1 if i in U else 2
   if C.setdefault(v,b)!=b:return None
 return C
def conflicts(C):
 for u,v in combinations(C,2):
  if C[u]==C[v]==C.get(add(u,v)):yield canon(sub(u,v))
def profile(Fm):
 n=0;m=0;roots=set()
 for U in combinations(range(10),5):
  C=fixed(Fm,U)
  if C is None:continue
  eq=set(conflicts(C))
  if not eq:n+=1
  elif len(eq)==1:
   z=next(iter(eq))
   if z[1]:roots.add(F(-z[0],z[1]))
  m+=1
 return m,n,len(roots)
if __name__=='__main__':
 n=Counter();stats=Counter()
 for ix,line in enumerate(open(sys.argv[1])):
  if not line.startswith('F '):continue
  n['F']+=1
  for Fm in family(line):
   n['geom']+=1
   if not poss(Fm):continue
   n['possible']+=1
   if len(Fm[2][0])!=2:print('higher',ix,line.strip(),flush=True);continue
   q=profile(Fm)
   stats[q]+=1
   if q[1] and stats[q]==1:print(ix,q,Fm[2],flush=True)
 print(n,stats.most_common(12))
