"""At most two matching edges in a three-anchored ten-set. Enumerate
every extension of an eight-element pure subset. Unary affine version.
"""
from at10 import *
from fractions import Fraction as F
from math import gcd
from functools import lru_cache
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def make(X,p,Y,extra):
 D=[{(i,)+(0,)*(len(Y[0])-1) for i,v in p.items() if v==c} for c in range(2)]
 S=set()
 for x,y,c in extra:
  if c==2:S.add(sub(y,add(x,x)))
  else:D[c].add(sub(y,x))
 for s in sorted(S):D.append({add(x,s) for x in Y})
 return S,D
def fix(X,p,row,t):
 m=t.denominator;u=t.numerator;Y=[m*x for x in X];P={m*d:c for d,c in p.items()}
 if u in Y:return False
 A=valid(Y+[u],P,zip(Y,[u]*8,row))
 return A is not None
def unary(X,p,row,cand):
 def one(u):return sum(x<u for x in X),u
 if cand is not None:
  for k in sorted(cand):
   t=F(k,2)
   if fix(X,p,row,t):yield one(t)
  return
 A=[(x,0) for x in X];u=(0,1)
 for j in range(9):
  if sum(x==2 for x in row[:j])>3 or sum(x==2 for x in row[j:])>1:continue
  # Points with two old shifts coincident are covered separately.
  for a,b in product([i for i in range(j) if row[i]==2],[i for i in range(j,8) if row[i]==2]):
   t=F(2*X[a]+X[b],3)
   if one(t)[0]==j and fix(X,p,row,t):yield one(t)
  S,D=make(X,p,A+[u],[(x,u,c) if i<j else (u,x,c) for i,(x,c) in enumerate(zip(A,row))])
  if len(S)>3 or sum(map(len,D))!=len(set.union(*D)):continue
  lb=X[j-1] if j>0 else None;ub=X[j] if j<8 else None
  ok=True
  for a,b in set.union(*D):
   if b==0:
    if a<=0:ok=False;break
   elif b>0:lb=F(-a,b) if lb is None else max(lb,F(-a,b))
   else:ub=F(-a,b) if ub is None else min(ub,F(-a,b))
  if not ok or lb is not None and ub is not None and lb>=ub:continue
  forced=next((sub(x,y) for Q in D for x,y in combinations(Q,2) if add(x,y) in Q),None)
  if forced is not None:
   a,b=forced
   if b:
    t=F(-a,b)
    if one(t)[0]==j and fix(X,p,row,t):yield one(t)
  else:yield j,None
def extensions():
 for (X,s),p in bases():
  A=set()
  for row,cand in stars(X,p):
   for j,t in unary(X,p,row,cand):A.add((row,j,t))
  yield X,p,sorted(A,key=lambda r:(r[:2],str(r[2])))
if __name__=='__main__':
 for X,p,A in extensions():
  print(X,len(A),Counter((r.count(2),t is None) for r,j,t in A))
