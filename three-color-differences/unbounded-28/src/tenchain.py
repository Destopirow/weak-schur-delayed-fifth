"""Single-chain ten-packets in arbitrary three-colour difference sets."""
from itertools import combinations
from collections import Counter
from math import gcd
from time import monotonic
def test(P,A,Z):
 S=(0,)+A+Z
 D={y-x for x,y in combinations(sorted(S),2)}
 U=sorted(D-P.keys());W={x:i for i,x in enumerate(U)}
 masks=[6 if x in Z else 7 for x in U]
 if any(P.get(x)==0 for x in Z):return False
 for u in U:
  ix=W[u]
  for a in P:
   for b in (a+u,a-u,u-a):
    if b==a or b==u:continue
    if P.get(b)==P[a]:masks[ix]&=~(1<<P[a])
   if not masks[ix]:return False
 R=[];T=[]
 for a,b in combinations(U,2):
  for z in (b-a,b+a):
   if z==a or z==b:continue
   if z in P:R.append((W[a],W[b],1<<P[z]))
  if a+b in W:T.append((W[a],W[b],W[a+b]))
 def solve(L):
  again=True
  while again:
   again=False
   for i,j,t in R:
    if not(L[i]&L[j]&t):continue
    if L[i]==t:x=j
    elif L[j]==t:x=i
    else:continue
    L[x]^=t
    if not L[x]:return False
    again=True
   for i,j,k in T:
    t=L[i]&L[j]&L[k]
    if not t:continue
    if L[i]==L[j]==t:x=k
    elif L[j]==L[k]==t:x=i
    elif L[i]==L[k]==t:x=j
    else:continue
    if t&(t-1):continue
    L[x]^=t
    if not L[x]:return False
    again=True
  i=next((i for i,a in enumerate(L) if a&(a-1)),None)
  if i is None:return True
  return any(solve(L[:i]+[1<<j]+L[i+1:]) for j in range(3) if L[i]>>j&1)
 return solve(masks)
def clique(Y,F):
 best=()
 def extend(X,C):
  nonlocal best
  if len(X)>len(best):best=X
  while len(X)+len(C)>len(best):
   v=C.pop()
   extend(X+(v,),[w for w in C if w in F[v]])
 extend((),list(Y))
 return best
if __name__=='__main__':
 st=monotonic()
 A=tuple(6<<i for i in range(10))
 Z={x+(y-x)*t//6 for x,y in combinations(A,2) for t in (-6,-2,2,3,4,8,12)}-set(A)
 Y=sorted(z for z in Z if z>0)
 for i,row in enumerate(open('out/ten-types')):
  L,w,n=row.split()
  if L!='10':continue
  P={x:0 for x in A}
  for (a,b),t in zip(combinations(A,2),map(int,w)):
   assert P.setdefault(b-a,t)==t
  U=[x for x in Y if test(P,A,(x,))]
  F={x:set() for x in U}
  for x,y in combinations(U,2):
   if test(P,A,(x,y)):F[x].add(y);F[y].add(x)
  C=clique(U,F);print(i,len(Y),len(U),len(C),C,round(monotonic()-st,3),flush=True)
