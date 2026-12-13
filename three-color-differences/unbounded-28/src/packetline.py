"""Single-plane case in the three-ray attack. All other cases with
at least two nonparallel planes are handled by packet3.cc."""
import json
from pathlib import Path
import packetrank as pr
from packetrank import *
from tenchain import clique
pr.M=10**8
def affine(L,w,r):
 K=pr.M
 j=max((abs(a),i) for i,a in enumerate(r))[1]
 if r[j]<0:r=[-a for a in r]
 a,b=[i for i in range(3) if i!=j]
 U=[0]*3;U[j]=-(r[a]+r[b]*K);U[a]=r[j];U[b]=r[j]*K
 assert max(map(abs,r))<=160
 A=tuple(t*(2<<h) for d,t in zip(L,U) for h in range(d))
 P={abs(x):0 for x in A}
 def scale(v):
  assert len(v)==2
  p,q=abs(v[1]),abs(v[0]);T=[0]*3
  T[a]=r[j]*p;T[b]=r[j]*q;T[j]=-p*r[a]-q*r[b]
  if min(T)<1:return None
  d=gcd(*T);T=tuple(t//d for t in T)
  assert sum(s*t for s,t in zip(r,T))==0
  return T
 Y={}
 for n,((x,y),c) in enumerate(zip(combinations(A,2),map(int,w))):
  for h,z in enumerate(((x+y)//2,2*x-y,2*y-x)):Y[3*n+h]=z,x,y,c
  if not x or not y or x==y or P.setdefault(abs(y-x),c)!=c:return None
 return A,P,Y,scale
def process(L,w,U,F,plane,target=15):
 r,V,E,status,need=plane
 F1={i:set(F[i]) for i in U}
 for a,b in E:F1[a].add(b);F1[b].add(a)
 K=len(clique(F1,F1))
 if K+len(V)<target:return 'light',None,set()
 field=affine(L,w,r)
 if not field:return 'invalid',None,set()
 A,P,Y,scale=field;C=set()
 def roots():return {y for x in C if (y:=scale(x)) is not None}
 for x,y in combinations(P,2):
  if P[x]==P[y]==P.get(x+y):
   C.update(clashes((x,y,x+y)))
   return 'sum',None,roots()
 # Recovered vertices require a fresh test on this plane.
 V1=[v for v in V if check(A,P,[Y[v]],C)]
 if K+len(V1)<target:return 'few',K+len(V1),roots()
 U1=[v for v in U if check(A,P,[Y[v]],C)]
 if len(U1)+len(V1)<target:return 'single',len(U1)+len(V1),roots()
 cand=V1+U1
 G={x:set() for x in cand}
 for a,b in combinations(cand,2):
  if a in F1 and b in F1 and b not in F1[a]:continue
  if check(A,P,[Y[a],Y[b]],C):
   G[a].add(b);G[b].add(a)
 best=clique(G,G)
 if len(best)>=target:return 'OPEN',len(best),roots()
 return 'graph',len(best),roots()
def main(i):
 L,w,U,F,D=json.load(open(f'out/surplus-{i}.json'));F={int(k):set(v) for k,v in F.items()}
 assert len(L)==3
 S=Counter();R=defaultdict(set);big=0
 for plane in D:
  if not plane[-1]:continue
  tag,k,A=process(L,w,U,F,plane)
  S[tag]+=1
  if tag=='OPEN':print('OPEN',i,plane[0],k,flush=True)
  for t in A:
   R[t].update(U);R[t].update(plane[1])
 with open(f'out/line3-{i}.lst','w') as f:
  for t,V in sorted(R.items()):
   if 10*max(x*(1<<d) for x,d in zip(t,L))>=1<<20:big+=1
   print(*t,*sorted(V),file=f)
 print(i,S,len(R),big,flush=True)
if __name__=='__main__':
 for i in range(2,10):main(i)
