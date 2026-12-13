"""Unbounded-diameter 31-point obstruction for weakly three-coloured
positive differences. Pure Python builder; solver not needed to replay."""
from ratio31 import Q,ratios,D
from thirtycert import C,E
from itertools import combinations
from pathlib import Path
import sys
def universe(scales):
 P={Q(0),Q(1),Q(1,2),Q(1,3),Q(2,3)}
 for S,R in zip(D,scales):
  for q in R:
   for t in S:
    x=t/q
    if x<=Q(1,2):continue
    while x not in P:
     P.add(x);P.add(1-x)
     if not Q(1,4)<x<Q(3,4):break
     x=2*x-1 if x>Q(1,2) else 2*x
 return P
def reduce():
 scales=[set().union(*ratios(S)) for S in D]
 while True:
  P=universe(scales)
  print('support',len(P),list(map(len,scales)),flush=True)
  update=[{q for q in A if all(k/q in P for k in S)} for S,A in zip(D,scales)]
  if update==scales:return sorted(P),[sorted(t) for t in scales]
  scales=update
def build():
 P,scales=reduce()
 assert all(S[0]==s for S,s in zip(E,D))
 # Labels are needed also on a few auxiliary differences belonging
 # to the two exceptional palettes, not necessarily point positions.
 coordinates=set(P)
 for S,A in zip(E,scales):
  for q in A:
   for L in S:
    coordinates.update(k/q for k in L)
 assert all(0<=x<=1 for x in coordinates)
 F=[];top=0
 def new():
  nonlocal top
  top+=1;return top
 def one(bits):
  F.append(bits)
  for a,b in combinations(bits,2):F.append([-a,-b])
 def five(sel,bits):
  A=[]
  for b in bits:
   B=[new() for _ in range(min(5,len(A)+1))]
   for j,v in enumerate(B):
    r=[-v]+A[j:j+1];F.append(r+[b])
    if j:F.append(r+[A[j-1]])
   A=B
  F.append([-sel]+A[4:5])
 X={i:new() for i in P}
 W={d:[new() for _ in C] for d in sorted(coordinates) if d}
 F.append([X[0]]);F.append([X[1]])
 for L in W.values():one(L)
 for side in (0,1):
  def at(d):return X[d if not side else 1-d]
  for c in C:
   J={d:[] for d in P if d}
   modes=[]
   if side!=0 or c!=0:
    m=new();modes.append(m);pairs=[]
    for d in P[1:]:
     if 2*d not in X:continue
     b=new();pairs.append(b);F.append([-b,m])
     for k in (d,2*d):
      F.extend([[-b,at(k)],[-b,W[k][c]]])
      J[k].append(b)
    for pairs_at in J.values():
     for u,v in combinations(pairs_at,2):F.append([-u,-v])
    five(m,pairs)
   for S,A in zip(E,scales):
    for q in A:
     for swap in (0,1):
      if side==c==0 and (swap or 2*max(S[0])<=q):continue
      u=new();modes.append(u)
      fresh=[r for r in C if r!=c]
      for vals,r in zip(S,[c,fresh[swap],fresh[1-swap]]):
       for k in vals:
        d=k/q
        F.append([-u,W[d][r]])
        if r==c:
         F.append([-u,at(d)]);J[d].append(u)
   one(modes)
   for d in P[1:]:F.append([-at(d),-W[d][c]]+J[d])
 print('cnf',top,len(F),flush=True)
 return top,F
if __name__=='__main__':
 n,F=build()
 if sys.argv[1]=='prove':
  from isolate import proof
  proof(F,'any31',1000000)
 else:
  with open(sys.argv[1],'w') as f:
   print('p cnf',n,len(F),file=f)
   for row in F:print(*row,0,file=f)
