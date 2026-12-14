"""Study an exceptional one-block criterion using the forced complement.
Only F_1 is used. Rebuild directly with the standard library.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import time,sys
B=(6,10,14,18,36,40,41,44,45,48,49,53,56,60,61,64,65,68,69,72,73,155,156,159,160,163,164,167,168,172,175,183,184,187,188)
T=tuple((a,b,a+b) for a in range(1,104) for b in range(a+1,209-a))
U=tuple(sorted({x for e in T if len(set(B)&set(e))==2 for x in e if x not in B}))
D=tuple(x for x in range(1,209) if x not in U)
assert len(U)==166 and len(D)==42 and not any(set(e)<=set(D) for e in T)
def formula(n=208,ordering=0,amo=1):
 V=tuple(i for i in U if i<=n);E=tuple(e for e in T if set(e)<=set(V))
 degree=Counter(i for e in E for i in e)
 if ordering==1:V=sorted(V,key=lambda i:(-degree[i],i))
 if ordering==2:V=sorted(V,key=lambda i:(i%4!=0,i))
 if ordering==3:
  A=set(V);P=[]
  while A:
   z=max(A,key=lambda i:(sum(1 for e in E if i in e and len(set(e)&set(P))==2),degree[i],-i))
   P.append(z);A.remove(z)
  V=P
 v={(x,c):1+4*j+c for j,x in enumerate(V) for c in range(4)};f=[]
 for j,x in enumerate(V):
  f.append([v[x,c] for c in range(4)])
  if amo:
   f.extend([-v[x,c],-v[x,d]] for c,d in combinations(range(4),2))
  if j<14:f.extend([-v[x,c]]+[v[y,c-1] for y in V[:j]] for c in range(1,4))
 for i,j,k in E:
  f.extend([-v[i,c],-v[j,c],-v[k,c]] for c in range(4))
 return f,v,V
def witness(s,v):
 M=set(s.get_model());W=[None]+[next((c for c in range(4) if v[x,c] in M),None) if x in U else 4 for x in range(1,209)]
 assert all(c is not None for c in W[1:]) and all(not W[x]==W[y]==W[z] for x,y,z in T)
 print('SAT', ''.join(map(str,W[1:])),flush=True)
 Path('out/oneblock.word').write_text(''.join(map(str,W[1:]))+'\n')
 return W
def probe(limit):
 from pysat.solvers import Solver
 for solver in ('g4','cd195'):
  for o,amo in [(1,1),(0,0),(0,1),(2,1)]:
   t=time.monotonic();f,v,V=formula(208,o,amo)
   with Solver(name=solver,bootstrap_with=f) as s:
    s.conf_budget(limit);r=s.solve_limited()
    print(solver,o,amo,r,s.accum_stats(),time.monotonic()-t,flush=True)
    if r:witness(s,v);return
    if r is False:return
if __name__=='__main__':probe(int(sys.argv[1]))
