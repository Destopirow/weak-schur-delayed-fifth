"""Mixed AP demand from E and an external colour-2 nine-packet."""
from cross import *
from math import gcd
def gains(W):
 U=sorted({k for x,y in combinations(W,2) for k in (x+y,4*x-2*y,4*y-2*x) if k>0 and k not in {2*z for z in W}})
 M=range(12,18) if W[-1]==20 else range(10,18)
 P={2*x:c for c,S in enumerate(palette(W)) for x in S}
 def minzero(z):
  P0=P.copy()
  if P0.setdefault(z,2)!=2:return None
  Q=[abs(z-2*x) for x in W]
  T=set(Q)|set(P0)
  S=[(x,y,x+y) for x,y in combinations(T,2) if x+y in T]
  H=[abs(z-2*x) for x in M]
  R=list(set(Q)-set(P0));b=999
  for t in product(range(3),repeat=len(R)):
   A=P0.copy();A.update(zip(R,t))
   if not any(A[x]==A[y]==A[w] for x,y,w in S):b=min(b,sum(A[x]==0 for x in H))
  if b<999:return b
 return {t:len(M)//2-v for t in U if (v:=minzero(t)) is not None and v<len(M)//2}
if __name__=='__main__':
 with open('out/eneed.in','w') as f:
  for W in E:
   G=gains(W);print(W,G,flush=True);print(len(G),file=f)
   for x,y in G.items():print(x,y,file=f)
  T=open('out/enine.lst').read();print(len(T.splitlines()),file=f);f.write(T)
