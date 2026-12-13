"""Distance to the union of saturated profiles and the intersection of all."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tens207 import *
A=[set(range(x,x+40,4)) for x in range(38,147,4)]
B=[set(range(x,x+40,4)) for x in list(range(47,92,4))+list(range(101,146,4))]
Q=set(range(36,73,4))
H=set.union(Q,*A,*B)
assert len(A)==28 and len(B)==24
assert {x for x in Q if len(domain[x])>1}=={52} and normal[52]==1
assert H.issubset(set(int(x) for x in D['frozen'])|{x for x,c in ordered})
def mins(w):
 diff={x for x in H if w[x]!=normal[x]}
 return int(52 in diff),min(len(t&diff) for t in A),min(len(t&diff) for t in B),len(diff)
def formula(what,d):
 f=[];v=lambda x,c:5*x-4+c
 for z in range(1,208):
  f.append([v(z,c) for c in C])
  for c in C:
   if c not in domain[z]:f.append([-v(z,c)])
   for b in range(c):f.append([-v(z,b),-v(z,c)])
   for x in range(1,(z+1)//2):f.append([-v(x,c),-v(z-x,c),-v(z,c)])
 last=1035
 def new():
  nonlocal last
  last+=1;return last
 def unsafe(x):return -v(x,normal[x])
 if what=='any':
  alts=[]
  for h,a,b in product(range(2),range(6),range(7)):
   if h+a+b!=d:continue
   q=new();alts.append(q)
   if h:f.append([-q,unsafe(52)])
   for t,r in [(A,a),(B,b)]:
    for e in t:
     X=[unsafe(x) for x in sorted(e) if len(domain[x])>1]
     for S in combinations(X,len(X)+1-r):f.append([-q]+list(S))
  f.append(alts)
 else:
  assert what=='all'
  w=[]
  for x in sorted(H):
   if len(domain[x])==1:continue
   z=[]
   for i in range(min(len(w)+1,d)):
    q=new();z.append(q)
    f.append([-q]+w[i:i+1]+[unsafe(x)])
    if i:f.append([-q,w[i-1]])
   w=z
  f.append([w[d-1]])
 return last,f
def save(what,d,path):
 n,f=formula(what,d)
 with open(path,'w') as s:
  print('p cnf',n,len(f),file=s)
  for c in f:print(*c,0,file=s)
def test():
 import time
 from pysat.solvers import Solver
 for what,lim in [('any',12),('all',33)]:
  for d in range(lim,0,-1):
   n,f=formula(what,d);t=time.monotonic()
   with Solver(name='g4',bootstrap_with=f) as s:
    s.conf_budget(100000);r=s.solve_limited()
    print(what,d,n,len(f),r,s.accum_stats()['conflicts'],round(time.monotonic()-t,3),flush=True)
    if r is None:break
    if r:
     M=set(s.get_model());w=[-1]+[next(c for c in C if 5*x-4+c in M) for x in range(1,208)]
     assert all(not w[x]==w[y]==w[x+y] for x in range(1,208) for y in range(x+1,208-x))
     h,a,b,m=mins(w);print(h,a,b,m,flush=True)
     assert (h+a+b if what=='any' else m)==d
     Path('out',f'satradius-{what}.txt').write_text(''.join(map(str,w[1:]))+'\n')
     break
if __name__=='__main__':
 import sys
 if len(sys.argv)==1:test()
 else:save(sys.argv[1],int(sys.argv[2]),sys.argv[3])
