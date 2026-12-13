from cross import E,palette
from itertools import combinations,permutations,product
from fractions import Fraction as F
from math import gcd
from collections import Counter
def special(X):
 S=set()
 for i in X:
  S.update([F(i,3),F(2*i,3)])
  for j in X:
   if i!=j:
    for t in (F(i+j,2),F(2*i-j)):
     if t>0:S.update([t,t/2])
 return sorted(t for t in S if t not in X and 2*t not in X)
def valid(X,b,S,A=(),extra=(),fixed=(),scale=1):
 D=sorted({abs(i-j) for i,j in combinations([0]+list(X)+S+list(extra),2) if i!=j})
 if len(set([0]+list(X)+S))!=1+len(X)+len(S):return False
 J={x:i for i,x in enumerate(D)};n=len(D);H=[[] for i in D]
 M=[7]*n
 for c,Z in enumerate(palette(tuple(x//scale for x in X))):
  L=[scale*z for z in Z]
  for x in L:M[J[x]]&=1<<c
 for s in S:M[J[s]]&=1<<b
 for s in A:M[J[s]]&=1
 for x,c in fixed:M[J[x]]&=1<<c
 if min(M)==0:return False
 for i,x in enumerate(D):
  for j in range(i+1,n):
   y=D[j]
   if x+y>D[-1]:break
   if x+y not in J:continue
   k=J[x+y];H[k].append((i,j));H[i].append((j,k));H[j].append((i,k))
 def solve(M,Q):
  while Q:
   i=Q.pop();c=M[i]
   for j,k in H[i]:
    if not M[j]&M[k]&c:continue
    if M[j]==c:h=k
    elif M[k]==c:h=j
    else:continue
    M[h]^=c
    if not M[h]:return False
    if M[h].bit_count()==1:Q.append(h)
  h=min((i for i,c in enumerate(M) if c.bit_count()>1),key=lambda i:(M[i].bit_count(),-len(H[i])),default=None)
  if h is None:return True
  for c in (1,2,4):
   if M[h]&c:
    W=M[:];W[h]=c
    if solve(W,[h]):return True
  return False
 return solve(M,[i for i,c in enumerate(M) if c.bit_count()==1])
def edges(X,b):
 U=special(X);Y=[s for s in U if valid(X,b,[s,2*s])]
 print(X[-1],b,len(U),len(Y),*(str(v) for v in Y),flush=True)
 R=[]
 for i,j in combinations(Y,2):
  A=[abs(x-y) for x in (i,2*i) for y in (j,2*j)]
  if valid(X,b,[i,2*i,j,2*j],A):R.append((str(i),str(j)))
 print('hits',len(R),R[:15],flush=True)
if __name__=='__main__':
 for X in E:
  for b in (1,2):edges(X,b)
