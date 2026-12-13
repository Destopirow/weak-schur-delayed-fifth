"""Rebuild and check the two-block, one-deviation-EACH certificate.
Only additional input: out/component.json, field frozen. No SAT dependency."""
from pathlib import Path
from collections import Counter
from itertools import combinations,permutations
import sys,json,subprocess,gzip,tempfile
def build(a,b):
 C=range(5);I=range(1,208)
 D={int(i):t for i,t in json.load((Path(__file__).resolve().parent.parent/'component.json').open())['frozen'].items()}
 P=[sorted(x for x in D if D[x]==c) for c in [a,b]]
 def v(x,t):return 5*x-4+t
 f=[]
 for z in I:
  f.append([v(z,t) for t in C])
  for i,j in combinations(C,2):f.append([-v(z,i),-v(z,j)])
  for x in range(1,(z+1)//2):
   for t in C:f.append([-v(x,t),-v(z-x,t),-v(z,t)])
 if (a,b)!=(0,2):
  for t in (3,4):
   for i in range(1,68):f.append([-v(i,t)]+[v(j,t-1) for j in range(1,i)])
 for p in permutations(C):
  if p[a]==0 and p[b]==1:f.append([-v(x,p[D[x]]) for x in sorted(D)])
 for c,Q in enumerate(P):
  for x,y in combinations(Q,2):f.append([v(x,c),v(y,c)])
 if (a,b)==(0,2):
  triples=[(u,w,u+w) for u in I for w in range(u+1,208-u)]
  def two(x,S):
   B=[set(t)-{x} for t in triples if x in t and set(t)-{x}<=S]
   return any(i.isdisjoint(j) for i,j in combinations(B,2))
  S,T=map(set,P)
  Q={x for x in I if x not in S|T and two(x,S) and two(x,T)}
  deg=Counter(x for s in triples if set(s)<=Q for x in s)
  Z=sorted(Q,key=lambda x:(-deg[x],x));assert len(Z)==40
  for x in Z:
   for t in (0,1):f.append([-v(x,t)])
  for j,x in enumerate(Z):
   for t in (3,4):f.append([-v(x,t)]+[v(y,t-1) for y in Z[:j]])
 return f
def write(a,b,path):
 f=build(a,b)
 with open(path,'w') as fd:
  print('p cnf',1035,len(f),file=fd)
  for l in f:print(*l,0,file=fd)
if __name__=='__main__':
    write(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
