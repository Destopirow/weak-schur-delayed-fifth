from packetpairs import *
import json
from pathlib import Path
def projection(L,w,rel):
 # Generic coordinates on one hyperplane.
 row=tuple(rel)+(0,)*(len(L)-len(rel))
 j=max((abs(a),t) for t,a in enumerate(row))[1]
 if row[j]<0:row=tuple(-a for a in row)
 K=10**8
 V=[K**i for i in range(len(L))];v=-sum(x*z for x,z in zip(row,V) if z!=V[j])
 U=[(row[j]*x if i!=j else v) for i,x in enumerate(V)]
 A=tuple(x*(2<<j) for x,l in zip(U,L) for j in range(l))
 if not all(A) or len(set(A))<10:return 'zero'
 P={abs(a):0 for a in A}
 for (a,b),r in zip(combinations(A,2),map(int,w)):
  if P.setdefault(abs(a-b),r)!=r:return 'conflict'
 if any(P[a]==P[b]==P.get(a+b) for a,b in combinations(P,2)):return 'weak'
 return 'ok'
def write(i,L,w):
 U,R,F,E,hard=analyze(i,L,w)
 U=sorted(k for k,e in U)
 H=sorted(set(R)|set(E));D=[]
 def pad(t):return list(t)+[0]*(len(L)-len(t))
 for t in H:D.append([pad(t),R[t],E[t],projection(L,w,t),t in hard])
 print('projection',i,Counter((d[-2],d[-1]) for d in D),flush=True)
 fname='out/surplus-%d'%i
 Path(fname+'.json').write_text(json.dumps([L,w,U,F if False else {k:sorted(v) for k,v in F.items()},D]))
 with open(fname+'.in','w') as f:
  print(len(L),*L,w,len(U),*U,file=f)
  for k in U:print(len(F[k]),*sorted(F[k]),file=f)
  print(len(D),file=f)
  for t,V,W,status,need in D:
   print(*t,len(V),*V,len(W),*(z for e in W for z in e),status,int(need),file=f)
if __name__=='__main__':
 for i,L,w in rows():
  if len(L)>2:write(i,L,w)
