"""Restore the site palettes from lattice projection output."""
from itertools import combinations
from pathlib import Path
import json,sys
def tables(path):
 seen=set()
 for line in open(path):
  v=line.split();M,m=map(int,v[:2]);X=tuple(map(int,v[2:12]));S=tuple(map(int,v[12:-1]));E=v[-1]
  assert len(S)==m and len(E)==45 and X[0]==0 and X[-1]+S[-1]==M
  p={}
  for c,s in enumerate(S,2):
   for x in X:
    assert x+s not in p;p[x+s]=c
  for (x,y),b in zip(combinations(X,2),E):
   if b=='4':assert p[y-x]>=2;continue
   z={'1':0,'2':1,'3':-1}[b];assert p.setdefault(y-x,z)==z
  t=(M,X,S,tuple(sorted(p.items())))
  if t in seen:continue
  seen.add(t);yield t
def run(path,cap):
 from pysat.solvers import Solver
 W=sorted(tables(path));N=max(z[0] for z in W)
 with Solver(name='g4') as A:
  v=lambda x,c:5*x-4+c
  for z in range(1,N+1):
   A.add_clause([-5*N-z]+[v(z,c) for c in range(5)])
   if z>1:A.add_clause([-5*N-z,5*N+z-1])
   for c in range(5):
    for b in range(c):A.add_clause([-v(z,c),-v(z,b)])
    for i in range(1,(z+1)//2):A.add_clause([-v(i,c),-v(z-i,c),-v(z,c)])
  for j,(n,T,S,P) in enumerate(W):
   h=[5*N+n]
   for x,c in P:h.extend([v(x,c)] if c>=0 else [-v(x,a) for a in (2,3,4)])
   A.conf_budget(cap);r=A.solve_limited(assumptions=h)
   if r is not False:
    print(j,n,r,T,S,A.accum_stats(),flush=True)
    if r:
     model=set(A.get_model());q=[-1]+[next(c for c in range(5) if v(x,c) in model) for x in range(1,n+1)]
     ok=[s for s in range(1,n-T[-1]+1) if s not in S and all(q[x+s]==4 for x in T)]
     if len(S)==3 or ok:print(''.join(map(str,q[1:])),ok,flush=True);return
  print('checked',len(W),A.accum_stats())
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]))
