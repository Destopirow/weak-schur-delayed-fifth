"""Find all saturated three-anchor profiles inside the known 207 component."""
from collections import Counter,defaultdict
from itertools import permutations,product,combinations
from pathlib import Path
import json
C=range(5)
D=json.loads((Path(__file__).resolve().parent.parent/'component.json').read_text())
domain={int(x):[c] for x,c in D['frozen'].items()}|{int(x):p for x,p in D['movable'].items()}
M=[sum(1<<x for x,p in domain.items() if c in p) for c in C]
normal=[-1]+list(map(int,D['normal']))
ordered=D['layers'][0];special=[x for x,c in D['layers'][1]]
assert len(ordered)==60 and len(special)==2
def verify():
 for x,c in ordered:
  assert normal[x]==c and c in domain[x]
  for j in range(1,208):
   for k in [j+x,abs(j-x)]:
    if 1<=k<208 and len({x,j,k})==3:
     assert c not in domain[j] or c not in domain[k]
def words(g):
 for v in product(*(domain[x] for x in special)):
  if any(g.get(x,t)!=t for x,t in zip(special,v)):continue
  z=normal[:]
  for x,t in g.items():z[x]=t
  for x,t in zip(special,v):z[x]=t
  P=[[x for x in range(1,208) if z[x]==c] for c in C]
  if not any(x+y<=207 and z[x+y]==c for c,A in enumerate(P) for x,y in combinations(A,2)):yield z
def sites(m):
 while m:
  x=m&-m;yield x.bit_length()-1;m^=x
def cliques(t,s,a):
 # If a difference is forced old, some corresponding shift
 # must witness its equality. Two translated labels may not collide.
 def ok(x,y):
  if y-x in {s[1],s[2],s[2]-s[1]}:return False
  return any(c not in a or y-2*x==s[a.index(c)] for c in domain[y-x])
 V=list(sites(t));L={x:sum(1<<y for y in V if x<y and ok(x,y)) for x in V}
 def step(t,q):
  if len(q)==10:yield q;return
  while t.bit_count()+len(q)>=10:
   h=t&-t;x=h.bit_length()-1;t^=h
   yield from step(t&L[x],q+(x,))
 yield from step(t,())
def main():
 verify();hist=Counter();accepted=[];n=0;calls=0
 for a,b,c in permutations(C,3):
  for d in range(2,199):
   l=M[a]&(M[c]>>d)
   if l.bit_count()<10:continue
   for i in range(1,d):
    t=l&(M[b]>>i)
    if t.bit_count()<10:continue
    n+=1;s=(0,i,d);p=(a,b,c)
    for Q in cliques(t,s,p):
     calls+=1;g={x+u:h for x in Q for u,h in zip(s,p)};assert len(g)==30
     w=next(words(g),None)
     if w is None:continue
     U=tuple(x-Q[0] for x in Q)
     hist[U]+=1;accepted.append((s,p,Q))
 print(n,calls,len(accepted),hist)
 print(Counter(t for s,p,t in accepted).most_common(12))
 Path('out/tens207.json').write_text(json.dumps(accepted)+'\n')
if __name__=='__main__':main()
