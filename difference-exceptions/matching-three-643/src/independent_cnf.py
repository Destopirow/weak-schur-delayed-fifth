"""Standalone CNF with independent clause order. Exact inputs, no SAT dependency."""
from pathlib import Path
from itertools import combinations
from math import gcd
import json,sys

def cnf(rows):
 n=max(m for m,*_ in rows)
 def v(x,c):return 5*(x-1)+1+c
 def gate(x):return 5*n+x
 z=list(range(6*n+1,6*n+1+len(rows)))
 yield list(reversed(z))
 for selector,(m,T,S,data) in zip(z,rows):
  assert len(T)==10 and T[0]==0 and T==sorted(set(T))
  assert len(S)==3 and S==sorted(set(S)) and S[0]>0
  assert gcd(*T,*S)==1 and m==T[-1]+S[-1]<=643
  data=dict(data)
  D={b-a for a,b in combinations(T,2)}
  assert set(data)==D|{a+s for a in T for s in S}
  assert all(data[a+s]==2+i for i,s in enumerate(S) for a in T)
  assert all(1<=x<=m and c in range(-1,5) for x,c in data.items())
  yield [gate(m),-selector]
  for x,c in sorted(data.items(),reverse=True):
   yield ([v(x,1),v(x,0)] if c==-1 else [v(x,c)])+[-selector]
 for a,b in combinations(range(1,n+1),2):
  if a+b<=n:
   for c in range(4,-1,-1):yield [-v(a+b,c),-v(b,c),-v(a,c)]
 for x in range(n,0,-1):
  if x>=2:yield [gate(x-1),-gate(x)]
  yield [v(x,c) for c in range(4,-1,-1)]+[-gate(x)]
  for a,b in combinations(range(5),2):
   yield [-v(x,b),-v(x,a)]

def main(start,output):
 rows=json.loads(Path('out/catalog7-643.json').read_text())
 assert len(rows)==1410 and start in range(0,1410,282)
 W=rows[start:start+282]
 F=list(cnf(W))
 with Path(output).open('w') as f:
  print('p cnf',6*max(m for m,*_ in W)+len(W),len(F),file=f)
  for c in F:print(*c,0,file=f)
if __name__=='__main__':main(int(sys.argv[1]),sys.argv[2])
