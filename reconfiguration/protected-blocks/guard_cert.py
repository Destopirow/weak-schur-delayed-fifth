"""Standalone replay of colour-specific packing clauses and their distance bound.
Input: out/component.json, key frozen only. Python standard library."""
import json,sys
from itertools import combinations
from pathlib import Path
def guard(K):
 frozen={int(x):c for x,c in json.load((Path(__file__).resolve().parent.parent/'component.json').open())['frozen'].items()}
 assert len(frozen)==145
 L=range(1,208);C=range(5);clauses=[];last=1035
 v=lambda x,c:5*x-4+c
 for z in L:
  clauses.append([v(z,c) for c in C])
  for i,j in combinations(C,2):clauses.append([-v(z,i),-v(z,j)])
  for x in range(1,(z+1)//2):
   for i in C:clauses.append([-v(x,i),-v(z-x,i),-v(z,i)])
 clauses.append([-v(x,frozen[x]) for x in sorted(frozen)])
 def combine(bits):
  nonlocal last
  while len(bits)>1:
   new=[]
   for h in range(0,len(bits),2):
    if h+1==len(bits):new.append(bits[h]);break
    a,b=bits[h:h+2];k=min(K+1,len(a)+len(b))
    z=list(range(last+1,last+k+1));last+=k
    new.append(z)
    clauses.extend([[-z[j],z[j-1]] for j in range(1,k)])
    for j in range(len(a)+1):
     for r in range(len(b)+1):
      if 1<=j+r<=k:
       terms=[]
       if j:terms.append(-a[j-1])
       if r:terms.append(-b[r-1])
       clauses.append(terms+[z[j+r-1]])
   bits=new
  return bits[0]
 sets=[{x for x in frozen if frozen[x]==c} for c in C]
 counts=[combine([[-v(x,c)] for x in sorted(S)]) for c,S in enumerate(sets)]
 bits=combine(counts)
 clauses.append([-bits[K]])
 triples=[(a,b,a+b) for a in L for b in range(a+1,208-a)]
 for c,S in enumerate(sets):
  X=[x for x in L if x not in S];edges={x:[] for x in X}
  for t in triples:
   if sum(x in S for x in t)==2:
    x=next(x for x in t if x not in S);edges[x].append([u for u in t if u!=x])
  for r in [1,2]:
   for marked in combinations(X,r):
    remove=set()
    if r==2:
     x,y=marked
     for z in (x+y,y-x):
      if z in S and z!=x and z!=y:remove.add(z)
    cost=len(remove)
    for x in marked:
     for edge in edges[x]:
      if remove.isdisjoint(edge):
       remove.update(edge);cost+=1
    if cost:clauses.append([-v(x,c) for x in marked]+[counts[c][min(cost,K+1)-1]])
 return clauses,last
if __name__=='__main__':
 f,n=guard(int(sys.argv[1]))
 with open(sys.argv[2],'w') as s:
  print('p cnf',n,len(f),file=s)
  for line in f:print(*line,0,file=s)
