"""Unbounded paired cover exclusion, with one residual singleton at
each endpoint and no exceptional packets. Uses only R(3,3,3)<=17.
The graph of the two partial doubling matchings is two paths (allow
isolated vertices) and possibly the unique double edge (1/3,2/3)."""
from itertools import combinations
from math import gcd
from collections import Counter
from time import monotonic
from fractions import Fraction
import sys
def chain(z,n,side):
 for i in range(n):
  z=(z[0]+side,z[1]) # normalized just below
  z=(z[0]/2,z[1]/2)
  yield z
  side=1-side
def forms():
 Q=Fraction;Z=(Q(0),Q(0));O=(Q(1),Q(0));T=(Q(0),Q(1));C=(Q(1,2),Q(0))
 for cyc in [0,1]:
  E=[(Q(i,3),Q(0)) for i in (1,2)] if cyc else []
  yield ('one',cyc),[Z,O]+E+list(chain(O,28-len(E),0))
  m=26-len(E)
  for a in range(m//2,m+1):
   yield ('both',cyc,a,m-a),[Z,O,C,T]+E+list(chain(T,a,0))+list(chain(T,m-a,1))
def reduce(X):
 from math import lcm
 g=lcm(*(z.denominator for p in X for z in p))
 return [(int(a*g),int(b*g)) for a,b in X]
def progressions(X):
 L={x:i for i,x in enumerate(X)};assert len(L)==len(X)
 for i,j in combinations(range(len(X)),2):
  a,b=X[i],X[j]
  z=2*a-b
  if z in L:yield i,j,L[z]
  z=2*b-a
  if z in L:yield j,i,L[z]
def independent(A):
 H=set(range(30))
 while A and len(H)>=17:
  x=Counter(i for e in A for i in e).most_common(1)[0][0]
  A=[e for e in A if x not in e];H.remove(x)
 return sorted(H)[:17]
def decomp(X,A):
 U=[];R=set()
 for i in A:
  for j,k in combinations(A,2):
   if i==j or i==k:continue
   a=2*X[i][0]-X[j][0]-X[k][0];b=2*X[i][1]-X[j][1]-X[k][1]
   if not b:
    if not a:U.append((i,j,k))
    continue
   if b<0:a=-a;b=-b
   if 0< -a<b:g=gcd(a,b);R.add((-a//g,b//g))
 return U,R
def go():
 st=monotonic();n=p=fail=0
 for key,Y in forms():
  X=reduce(Y);assert len(X)==len(set(X))==30
  U,_=decomp(X,range(30));I=independent(U)
  assert len(I)==17
  Q,R=decomp(X,I);assert not Q
  valid=bad=0
  for u,v in sorted(R):
   Z=[a*v+b*u for a,b in X]
   if len(set(Z))!=30:continue
   valid+=1
   A=list(progressions(Z));B=independent(A)
   if len(B)<17:
    Y0=sorted(Z);I0=[2,3,6,7,8,9,10,12,13,16,18,19,21,22,23,25,27]
    assert len(set(I0))==17 and not list(progressions([Y0[i] for i in I0]))
   else:assert not list(progressions([Z[j] for j in B]))
  print(key,len(U),len(R),valid,bad)
  n+=1;p+=valid;fail+=bad
 print('summary',n,p,fail,monotonic()-st)
if __name__=='__main__':go()
