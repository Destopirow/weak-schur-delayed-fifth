"""Find a 17-point progression-free subset, without any assumptions
when no witness is found. Indices are always checked directly."""
from chain30 import decomp,progressions,independent
from collections import Counter
def find(A,limit=5000):
 S=independent(A)
 if len(S)==17:return S
 n=0
 def solve(E,V):
  nonlocal n
  n+=1
  if n>limit:return 0
  while True:
   if V.bit_count()<17:return 0
   if not E:return V
   Z=0
   for b in E:
    if not b:return 0
    if not b&(b-1):Z|=b
   if not Z:break
   E=[e for e in E if not e&Z];V^=Z
  M=k=0;h={}
  for e in E:
   if not e&M:M|=e;k+=1
   j=e
   while j:
    i=j&-j;j-=i
    h[i]=h.get(i,0)+(4-e.bit_count())
  if V.bit_count()<17+k:return 0
  x=max(h,key=h.get)
  return solve([e for e in E if not e&x],V^x) or solve([e&~x for e in E],V)
 H=solve([sum(1<<i for i in e) for e in A],(1<<30)-1)
 return [i for i in range(30) if H>>i&1][:17]
def apfree(Y):
 A=list(progressions(Y));S=find(A,40)
 if len(S)!=17:return False
 assert not list(progressions([Y[i] for i in S]));return True
def pencil(W):
 U,_=decomp(W,range(30));S=find(U)
 if len(S)!=17:return None
 Q,R=decomp(W,S);assert not Q
 return R
