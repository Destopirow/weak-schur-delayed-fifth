"""Exploratory one-anchor neighbourhood decomposition at deficiency one.
All surviving families are outer approximations."""
from itertools import combinations
from collections import Counter
from math import gcd
from functools import reduce
import json
slots=range(10);D=list(combinations(slots,2));AP=list(combinations(slots,3))
X=[tuple(int(i<j) for i in range(9)) for j in slots]
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def norm(x):
 g=gcd(*x) or 1;return tuple(y//g for y in x)
A={(i,j,k):sub(sub(X[k],X[j]),sub(X[j],X[i])) for i,j,k in AP}
P={d:sub(X[d[1]],X[d[0]]) for d in D}
def classify(w):
 edge=dict(zip(D,map(int,'2'*9+w)))
 B={}
 def insert(v):
  for u,r in sorted(B.items()):
   if v[u]:
    z=v[u];h=r[u]
    v=norm(tuple(b*h-z*a for a,b in zip(r,v)))
  if not any(v):return True
  if min(v)>=0 or max(v)<=0:return False
  i=next(i for i,j in enumerate(v) if j)
  if v[i]<0:v=tuple(-x for x in v)
  B[i]=v;return True
 for i,j,k in AP:
  if edge[i,j]==edge[j,k]==edge[i,k] and not insert(A[i,j,k]):return ()
 for it in slots:
  free=[i for i in range(9) if i not in B];f=len(free)
  M=[tuple(int(i==j) for j in free) for i in range(9)]
  for i,q in sorted(B.items(),reverse=True):
   a=q[i];M[i]=tuple(-sum(q[t]*M[t][z] for t in range(i+1,9)) for z in range(f))
   if a!=1:
    for j in range(9):
     if j!=i:M[j]=tuple(v*a for v in M[j])
  if any(max(u)<=0 for u in M):return ()
  V=[(0,)*f]
  for u in M:V.append(add(V[-1],u))
  seen={};parts=[[],[],[]]
  for t in D:
   v=sub(V[t[1]],V[t[0]]);c=edge[t]
   if v in seen:
    if seen[v]!=c:return ()
   else:
    seen[v]=c;parts[c].append((v,t))
  conflict=next(((p,q) for c,L in enumerate(parts) for (x,p),(y,q) in combinations(L,2) if seen.get(add(x,y))==c),None)
  if not conflict:break
  old=len(B)
  if not insert(sub(P[conflict[0]],P[conflict[1]])):return ()
  assert len(B)>old

 return tuple(V[1:])
def outer(w):
 I=list(combinations(range(1,10),2))
 M=dict(zip(I,w));Z=[e for e in I if M[e]=='2']
 return all(b==x or not (M[a,x]==M[a,y]==M[tuple(sorted((b,x)))]==M[tuple(sorted((b,y)))]=='0') for (a,b),(x,y) in combinations(Z,2))
if __name__=='__main__':
 T=Counter();R=[]
 for l in open('logs/nearten'):
  if not l.startswith('candidate'):continue
  raw=l.split()[-1]
  for out in ('201','210'):
   w=raw.translate(str.maketrans('012',out))
   if not outer(w):continue
   v=classify(w)
   if not v:T[0]+=1;continue
   h=gcd(*(x for y in v for x in y))
   v=tuple(tuple(z//h for z in y) for y in v)
   n=len(v[0]);assert n<=2;T[n]+=1
   R.append((v,w))
 print(T,len(R),len(set(a for a,b in R)),len(set(R)),max(abs(x) for v,_ in R for u in v for x in u),flush=True)
 with open('out/enine.lst','w') as f:
  for v,w in sorted(R):print(len(v[0]),w,*(x for y in v for x in y),file=f)
