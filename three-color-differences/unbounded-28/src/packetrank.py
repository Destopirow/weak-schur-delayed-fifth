"""Outer compatibility of AP witnesses on a monochrome ten-packet.
The generic tests work modulo possible pairwise coincidences of
difference forms. Assertion checks require python WITHOUT -O."""
from collections import defaultdict,Counter
from itertools import combinations
from math import gcd
from functools import lru_cache
from time import monotonic
import sys
M=100000
@lru_cache(None)
def relation(x):
 # unpack coefficients of the generic linear combination. All start
 # coordinates at most 2*512 in any variable. An AP continuation
 # has maximum coefficient <=3072; a difference <=6144, a signed
 # sum/difference of two distances <=12288. This is less than M/2.
 a=[];v=x
 while v:
  t=(v+M//2)%M-M//2;a.append(t);v=(v-t)//M
 if not (min(a,default=0)<0<max(a,default=0)):return None
 h=gcd(*a)
 if a[0]<0:h=-h
 return tuple(k//h for k in a)
def clashes(trip):
 a,b,c=trip
 return {s for i,j in combinations(trip,2) for w in (i+j,i-j) if (s:=relation(w))}
def check(A,P,Q,book):
 # Q is a list of tuples (z,x,y,r) denoting the presence of vertex z
 # and a monochromatic triangle (x,y,z) of colour r. x,y in A.
 Z=[e[0] for e in Q]
 if len(set(Z))!=len(Q):return False
 fixes={p:1<<v for p,v in P.items()}
 for z,x,y,r in Q:
  if z in A or not z:return False
  if not (fixes.setdefault(abs(z),7)&6):return False
  fixes[abs(z)]&=6
  for v in (abs(z-x),abs(z-y)):
   if not (fixes.get(v,7)&(1<<r)):return False
   fixes[v]=1<<r
 for z in Z:
  for a in A:fixes.setdefault(abs(z-a),7)
 for u,v in combinations(Z,2):fixes.setdefault(abs(u-v),7)
 # All assigned distances, including each absolute vertex itself, are now
 # present. Each distinct-addend equation in the generic test is valid
 # under specialization unless some two absolute lengths coincide.
 T=[]
 for x,y in combinations(fixes,2):
  z=x+y
  if z in fixes and fixes[x]&fixes[y]&fixes[z]:T.append((x,y,z))
 def dfs(dom):
  again=True;openv=set()
  while again:
   again=False;openv.clear()
   for tri in T:
    x,y,z=tri
    b=dom[x]&dom[y]&dom[z]
    if not b:continue
    if b&(b-1)==0 and ((dom[x]==b)+(dom[y]==b)+(dom[z]==b))>=2:
     if book is not None:book.update(clashes(tri))
     if dom[x]!=b:i=x
     elif dom[y]!=b:i=y
     elif dom[z]!=b:i=z
     else:return False
     dom[i]^=b;again=True
    else:openv.update(tri)
  if not openv:return True
  i=min((x for x in openv if dom[x]&(dom[x]-1)),key=lambda x:(dom[x].bit_count(),x))
  for k in (1,2,4):
   if dom[i]&k:
    D=dom.copy();D[i]=k
    if dfs(D):return True
  return False
 return dfs(fixes)
def single(L,w,scales=None,restrict=None):
 gen=scales is None
 if gen:scales=tuple(M**j for j in range(len(L)))
 A=tuple(t*(2<<j) for d,t in zip(L,scales) for j in range(d))
 if len(set(A))<10:return (),{},[],{}
 P={t:0 for t in A}
 for (x,y),c in zip(combinations(A,2),map(int,w)):
  if P.setdefault(abs(x-y),c)!=c:return (),{},[],{}
 if not gen:
  if any(P[x]==P[y]==P.get(x+y) for x,y in combinations(P,2)):return (),{},[],{}
 U=[];exc=defaultdict(list)
 for j,((x,y),c) in enumerate(zip(combinations(A,2),map(int,w))):
  for k,z in enumerate(((x+y)//2,2*x-y,2*y-x)):
   if restrict is not None and (3*j+k) not in restrict:continue
   if not gen and z<=0:continue
   e=(z,x,y,c);R=set() if gen else None
   if check(A,P,[e],R):U.append((3*j+k,e))
   elif gen:
    for t in R:exc[t].append(3*j+k)
 return A,P,U,exc
def rows():
 for i,l in enumerate(open('out/ten-types')):
  L,w,n=l.split();yield i,list(map(int,L.split(','))),w
if __name__=='__main__':
 st=monotonic()
 for i,L,w in rows():
  if len(L)<=1:continue
  A,P,U,R=single(L,w)
  C=Counter(len(t) for t in R.values())
  print(i,L,len(U),len({z for _,(z,*_) in U}),len(R),sum(t for k,t in C.items() if k+len(U)>=15),max(C,default=0),round(monotonic()-st,2),flush=True)
