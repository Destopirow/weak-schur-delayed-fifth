"""Exact residual check of the nine leaves from ten.cc. Python stdlib."""
import sys,math,itertools
from collections import Counter
V=range(11)
E=list(itertools.combinations(V,2))
def norm(row):
 g=math.gcd(*row) or 1
 return tuple(t//g for t in row)
def e(i):return tuple(int(j==i) for j in range(1,11))
def solve(w):
 assert len(w)==45 and set(w)<={'0','1','2'}
 c=dict(zip(E,map(int,'0'*10+w)));B={}
 for i,j,k in itertools.combinations(V,3):
  if not c[i,j]==c[i,k]==c[j,k]:continue
  r=tuple(a-2*b+d for a,b,d in zip(e(i),e(j),e(k)))
  for u,q in sorted(B.items()):
   if r[u]:r=norm(tuple(x*q[u]-r[u]*y for x,y in zip(r,q)))
  if any(r):B[next(v for v,z in enumerate(r) if z)]=r
 assert len(B)==9
 Y=[0]*10;Y[next(i for i in range(10) if i not in B)]=1
 for i,r in sorted(B.items(),reverse=True):
  a=r[i];b=-sum(t*z for t,z in zip(r,Y))
  Y=[y*a for y in Y];Y[i]=b
 Y=(0,)+norm(Y)
 if Y[1]<0:Y=tuple(-x for x in Y)
 assert Y[1]>0 and all(sum(x*y for x,y in zip(r,Y[1:]))==0 for r in B.values())
 if not all(Y[i]<Y[i+1] for i in range(10)):return 'unsorted'
 L={}
 for i,j in E:
  d=Y[j]-Y[i]
  if L.setdefault(d,c[i,j])!=c[i,j]:return 'inconsistent'
 for x,y in itertools.combinations(sorted(L),2):
  if L[x]==L[y]==L.get(x+y):
   print('forbidden',Y,x,y,x+y,L[x]);return 'sum'
 print('valid',Y,[sorted(x for x,t in L.items() if t==i) for i in range(3)])
 return Y[1:]
from dyads import valid,palette
from cross import E as packets
from fractions import Fraction
def scales(X,Y):
 L=set()
 for W,V,swap in [(X,Y,False),(Y,X,True)]:
  for a,b in itertools.combinations(W,2):
   for z in (a+b,4*a-2*b,4*b-2*a):
    if z>0:
     for v in V:L.add(Fraction(2*v,z) if not swap else Fraction(z,2*v))
 return sorted(L)
def finish(X,Y,b,k,w):
 D=[0,*Y];R=scales(X,Y);f=0
 for t in R:
  p,q=t.numerator,t.denominator
  T=tuple(p*x for x in X);S=[q*y for y in Y]
  if set(S)&set(T):continue
  labels={0:b,k:0,3-k:3-b}
  fixed=[(q*(D[j]-D[i]),labels[int(r)]) for (i,j),r in zip(E,'0'*10+w)]
  f+=1
  assert not valid(T,b,S,fixed=fixed,scale=p)
 print('finish',X[-1],Y[-1],b,k,len(R),f,flush=True)
def run(fn):
 L=[s.strip().split() for s in open(fn)]
 assert L[-1][:3]==['end','7971','2740']
 T=Counter()
 for s in L:
  if s[0]!='candidate':continue
  w=s[-1];g=dict(zip(itertools.combinations(range(1,11),2),map(int,w)))
  dyads=[e for e in g if not g[e]]
  for k in (1,2):
   Q=[(u,v) for u,v in itertools.combinations(dyads,2) if not set(u)&set(v) and all(g[tuple(sorted(e))]==k for e in itertools.product(u,v))]
   if len(Q)>=2:T['many']+=1;continue
   Y=solve(w)
   if type(Y)==str:T['invalid',Y]+=1;continue
   T[len(Q),Y]+=1
   assert Y in packets or Y==tuple(1<<j for j in range(10))
   if Y in packets:continue # already excluded by cross.py
   if Q:
    x,y=[Y[D[0]-1] for D in Q[0]]
    assert 31*min(x,y)!=22*max(x,y)
    continue
   for X in packets:
    for b in (1,2):finish(X,Y,b,k,w)
 print('result',T,flush=True)
if __name__=='__main__':run(sys.argv[1])
