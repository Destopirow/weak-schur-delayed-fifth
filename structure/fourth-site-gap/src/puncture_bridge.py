"""Lift support bins at n=104 to exact extension counts and midpoint-code RUPs."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import sys
n=104
V=range(1,n+1)
def bins(g):
 for line in Path(f'logs/punctured-case-{g}').read_text().splitlines():
  if not line.startswith('bin '):continue
  _,a,b,c,sig,count,d=line.split()
  q=[0]+[int(t,16) for t in d];assert [i for i in V if not q[i]]==[g]
  q[g]=16
  yield (int(a),int(b),int(c),int(sig)),int(count),q
def witnesses(g):
 for j,(key,count,q) in enumerate(bins(g)):
  pairs=[]
  for y in range(n+1,209-g*0):
   L=[next(((i,y-i) for i in V if i<y-i<=n and q[i]==q[y-i]==1<<c),None) for c in range(4)]
   if all(L):pairs.append((y,L))
  P=dict(pairs)
  print(g,j,key,count,'double',[(y,y+g) for y in P if y+g in P],flush=True)
  if 112 in P and 116 in P:print('witnesses',P[112],P[116])
def sat(g):
 from pysat.solvers import Solver
 for j,(key,count,q) in enumerate(bins(g)):
  fixed={i:q[i].bit_length()-1 for i in V if q[i].bit_count()==1}
  def v(i,c):return (i-1)*5+c+1
  f=[[v(i,c) for c in range(5)] for i in V]
  for i,jj in combinations(V,2):
   for d in (jj-i,i+jj-1):
    if d in fixed:f.append([-v(i,fixed[d]),-v(jj,fixed[d])])
  p=f'out/half-{g}-{j}'
  with open(p+'.cnf','w') as w:
   print('p cnf',5*n,len(f),file=w)
   for cl in f:print(*cl,0,file=w)
  with Solver(name='g4',bootstrap_with=f,with_proof=True) as s:
   s.conf_budget(500000);r=s.solve_limited();print(g,j,r,s.accum_stats(),len(f),flush=True)
   if r is False:
    with open(p+'.drat','w') as out:
     for line in s.get_proof():print(line,file=out)
def count(g):
 links=[[] for i in range(n+1)]
 for i,j in combinations(V,2):
  if i+j>n:continue
  k=i+j
  links[k].append((i,j));links[i].append((j,k));links[j].append((i,k))
 def solutions(q,queue):
  while queue:
   x=queue.pop()
   c=q[x]
   for y,z in links[x]:
    if q[y]&q[z]&c==0:continue
    if q[y]==c:i=z
    elif q[z]==c:i=y
    else:continue
    q[i]^=c
    if not q[i]:return
    if q[i].bit_count()==1:queue.append(i)
  x=min((i for i in V if q[i].bit_count()>1),default=None,key=lambda i:q[i].bit_count())
  if x is None:
   yield [v.bit_length()-1 for v in q];return
  b=q[x]
  while b:
   t=b&-b;b-=t
   w=q[:];w[x]=t;yield from solutions(w,[x])
 def follow(w):
  m=len(w)-1;hist[m]+=1;examples.setdefault(m,''.join(map(str,w[1:])) if m not in examples else '')
  assert m<116
  z=0
  for i in range(1,(m+2)//2):
   if w[i]==w[m+1-i]:z|=1<<w[i]
  top=m
  for c in range(5):
   if z>>c&1:continue
   w.append(c);top=max(top,follow(w));w.pop()
  return top
 total=0;hist=Counter();last=Counter();examples={}
 for j,(key,expected,q) in enumerate(bins(g)):
  num=0
  for w in solutions(q,[i for i in V if q[i].bit_count()==1]):
   names=[w.index(c) for c in range(4)];assert names==sorted(names)
   sig=0
   for i in range(1,11):
    if i!=g:sig=4*sig+w[i]
   assert tuple(names[1:]+[sig])==key
   last[follow(w)]+=1;num+=1
  print('bin',g,j,num,expected,flush=True);assert num==expected
  total+=num
 print('total',total,'all extensions',dict(sorted(hist.items())),'base last',dict(sorted(last.items())),flush=True)
 print('longest',max(examples),examples[max(examples)],flush=True)
if __name__=='__main__':
 g=int(sys.argv[1]);witnesses(g)
 if len(sys.argv)>2 and sys.argv[2]=='sat':sat(g)
 else:count(g)
