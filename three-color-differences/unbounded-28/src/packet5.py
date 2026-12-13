from itertools import combinations,product
from collections import defaultdict,Counter
from math import gcd
def zero(y):return not any(y)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def ap(a,b):return tuple(tuple((m*x+n*y)//2 for x,y in zip(a,b)) for m,n in ((1,1),(4,-2),(-2,4)))
def norm(r):
 if min(r)>=0 or max(r)<=0:return None
 h=gcd(*r)
 if next(x for x in r if x)<0:h=-h
 return tuple(x//h for x in r)
def data():
 X=[tuple(2*(1+i%2) if i//2==j else 0 for j in range(5)) for i in range(10)]
 T=list(open('out/ten-types'))[0].split()[1]
 e=dict(zip(combinations(range(10),2),map(int,T)))
 rows=defaultdict(set)
 for w in product([1,2],repeat=5):
  F=[(i,j) for i,j in combinations(range(5),2) if e[2*i,2*j]==w[i]==w[j]]
  assert len(F)>=2
  S=sorted(set(F[0]+F[1]))
  for a in product([0,1],repeat=len(S)):
   D={z:X[2*z+h] for z,h in zip(S,a)}
   L,R=(ap(D[i],D[j]) for i,j in F[:2])
   for u,v in product(L,R):
    r=sub(u,v)
    assert any(r)
    t=norm(r)
    if t is not None:
     b=next(i for i,x in enumerate(t) if x)
     if t[b]<0:t=tuple(-x for x in t)
     d=t[b];q=[x*d-u[b]*y for x,y in zip(u,t)]
     if not max(q)>0:continue
     h=gcd(*q,d);rows[t].add(tuple(v//h for v in q+[d]))
 return rows
if __name__=='__main__':
 rows=data()
 print(len(rows),Counter((sum(x!=0 for x in t),len(v)) for t,v in rows.items()))
 for t,v in list(rows.items())[:5]:print(t,v)
