"""Exact restriction of a pair of monochromatic doubling dyads
whose four cross gaps all have packet colour 0."""
from apword import *
from math import lcm
from time import monotonic
def realize(X,b,u,v):
 if u<=0 or v<=0:return False
 d=lcm(u.denominator,v.denominator);p=int(u*d);q=int(v*d)
 return scaled(X,b,p,q,d)
def scaled(X,b,p,q,d):
 S=[p,2*p,q,2*q];A=[abs(x-y) for x in (p,2*p) for y in (q,2*q)]
 return valid(tuple(d*x for x in X),b,S,A,scale=d)
def roots(X,b,L):
 a,h,c=L
 # The only lines surviving the mask tests for non-special
 # parameters are the three about the centre 9.
 assert X==E[0] and b==1 and L in [(1,1,18),(2,-1,9),(-1,2,9)]
 Z={(0,x*h) for x in (0,)+X}|{(h,0),(2*h,0),(-a,c),(-2*a,2*c)}
 D=set((i-u,j-v) for (i,j),(u,v) in permutations(Z,2))|{(0,0)}
 # At t=(10+1/P), every signed identity of three distances is formal:
 # P would have to divide the sum of their slopes. Test this exact point.
 P=1+3*max(abs(i) for i,j in D);u=10+F(1,P);v=(c-a*u)/h
 assert v>0 and not realize(X,b,u,v)
 # If no absolute lengths collapse, all formal forbidden triples at
 # this sample are still forbidden: their three distinct lengths
 # satisfy a signed addition law, regardless of the order on the line.
 for (i,j),(k,l) in combinations(D,2):
  if i==k:continue
  u=F(l-j,i-k);v=(c-a*u)/h
  if u>0 and v>0:yield u,v
def assess(X,b):
 st=monotonic();Z=data(X,b);G=area(X)
 assert not hit(Z,Z)
 S=set()
 for u in special(X):
  if not valid(X,b,[u,2*u]):continue
  assert not hit(data(X,b,u),Z)
  S.add(u)
 # If one dyad is special, both are special or the point lies
 # on a cross line. If neither is special, at least one cross
 # line is needed, and isolated-line cases are tested above.
 R=set()
 def put(u,v):
  if u>0 and v>0 and u!=v:R.add(tuple(sorted((u,v))))
 for u,v in combinations(S,2):put(u,v)
 for (a,h,c),M in G.items():
  for u in S:
   put(u,(c-a*u)/h);put((c-h*u)/a,u)
  if hit(Z,Z,M):
   for u,v in roots(X,b,(a,h,c)):put(u,v)
 for (a,h,c),(e,k,g) in combinations(G,2):
  w=a*k-e*h
  if w:put(F(c*k-g*h,w),F(a*g-e*c,w))
 hits=[(u,v) for u,v in sorted(R) if realize(X,b,u,v)]
 print(X[-1],b,'raw',len(R),'success',len(hits),monotonic()-st,flush=True)
 for u,v in hits:print('ok',X[-1],b,u,v,flush=True)
if __name__=='__main__':
 for X in E:
  for b in (1,2):assess(X,b)
