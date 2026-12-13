"""Bivariate affine completion and exact elimination after atlas.py."""
from atlas import *
def scale(a,s):return tuple(x*s for x in a)
def subst(u,t):return add(u,scale(t,u[max(i for i in range(len(t)) if t[i]!=0)]))
def reducevec(t):
 k=max(i for i in range(3) if t[i]!=0)
 if k==0:return
 return lambda x:add(x,scale(t,-F(x[k],t[k])))
def pos(P):
 P=set(P)
 for k in (2,1):
  pos=[t for t in P if t[k]>0];neg=[t for t in P if t[k]<0]
  P={t for t in P if t[k]==0}|{sub(scale(u,-v[k]),scale(v,-u[k])) for u in pos for v in neg}
 return all(t[0]>0 for t in P)
def solve(X,B,S):
 # X sorted affine expressions; B list of two fresh palettes, S set of compulsory old shifts
 def retry(t):
  op=reducevec(t)
  if op is not None:
   yield from solve([op(x) for x in X],[set(map(op,Q)) for Q in B],set(map(op,S)))
 if len(S)>3:
  for a,b in combinations(sorted(S)[:4],2):yield from retry(sub(a,b))
  return
 U=sorted(S);D=B+[{add(x,s) for x in X} for s in U]
 for i,j in combinations(range(len(D)),2):
  if D[i]&D[j]:
   if i>=2:yield from retry(sub(U[i-2],U[j-2]))
   return
 if not pos([sub(y,x) for x,y in zip(X,X[1:])]+[add(X[0],s) for s in S]):return
 for Q in D:
  for a,b in combinations(sorted(Q),2):
   if add(a,b) in Q:
    yield from retry(sub(a,b));return
 # No nontrivial equation has to hold. Finite further equation
 # exclusions can't remove an open set.
 if any(x[1:]!=(0,0) for x in X):
  yield ('free',tuple(X),tuple(tuple(sorted(q)) for q in D))
 else:
  M=1
  for x in X:M=M*x[0].denominator//gcd(M,x[0].denominator)
  G=gcd(*(int(M*(x[0]-X[0][0])) for x in X))
  def val(x):
   v=F(M*x[0],G)
   assert v.denominator==1
   return int(v)
  Y=tuple(val(sub(x,X[0])) for x in X)
  L=tuple(tuple(sorted(map(val,Q))) for Q in D)
  yield ('fixed',Y,tuple(sorted(L[:2]))+tuple(sorted(L[2:])))
def combine(X,p,A):
 Q=[(x,0,0) for x in X]
 for (r,i,t),(s,j,w),c in product(A,A,range(3)):
  if i>j or t is not None and w is not None and t>=w:continue
  u=(t,0,0) if t is not None else (0,1,0)
  v=(w,0,0) if w is not None else (0,0,1)
  edges=[(x,u,a) if k<i else (u,x,a) for k,(x,a) in enumerate(zip(Q,r))]
  edges+=[(x,v,a) if k<j else (v,x,a) for k,(x,a) in enumerate(zip(Q,s))]
  Y=Q[:i]+[u]+Q[i:j]+[v]+Q[j:]
  S,D=make(X,p,Y,edges+[(u,v,c)])
  yield from solve(Y,D[:2],S)
def main():
 K=Counter();L=Counter();counts=Counter();nodes=0
 for X,p,A in extensions():
  counts.update(combine(X,p,A));nodes+=1
  for r,j,t in A:K[r.count(2),t is None]+=1
  L[len(A)]+=1
 print('inputs',nodes,'types',K,'dist',L)
 print('outputs',len(counts),sum(counts.values()))
 for k,m in sorted(counts.items()):print(m,*k)
if __name__=='__main__':main()
