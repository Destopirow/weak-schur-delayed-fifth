"""Classify eight ordered integer points with a weakly sum-free
two-colouring of their positive differences. Exact Python only."""
from itertools import combinations
from collections import Counter
from math import gcd
K=8
V=range(K)
edges=list(combinations(V,2));triples=list(combinations(V,3))
# An AP at (i,j,k) equates the sum of gaps [i,j) and [j,k).
R=[tuple(int(i<=u<j)-int(j<=u<k) for u in range(K-1)) for i,j,k in triples]
def unit(v):return (min(v)>=0 and max(v)>0) or (min(v)<0 and max(v)<=0)
def norm(x):
 g=gcd(*x) or 1
 return tuple(t//g for t in x)
bad=[sum(1<<b for b,y in enumerate(R) if unit(tuple(z+w for z,w in zip(x,y))) or unit(tuple(z-w for z,w in zip(x,y)))) for x in R]
# Compare colour words on every old edge to a new vertex j.
rowbits=[[1<<triples.index((i,k,j)) for i,k in combinations(range(j),2)] for j in V]
def enumerate_graphs():
 # ordered increasing largest endpoint; fix colour of edge (0,1)
 labels=[[-1]*K for _ in V];degree=[[0,0] for _ in V]
 labels[0][1]=0;degree[0][0]=1
 nodes=Counter()
 def rec(j,blocked):
  nodes[j]+=1
  if j==K:
   yield tuple(labels[i][k] for i,k in edges);return
  old=list(combinations(range(j),2))
  for m in range(1<<j):
   if not j-4<=m.bit_count()<=4:continue
   if any(degree[i][(m>>i)&1]>=4 for i in range(j)):continue
   b=blocked
   for k,(i,u) in enumerate(old):
    if labels[i][u]==((m>>i)&1)==((m>>u)&1):
     bit=rowbits[j][k]
     if bit&b:break
     b|=bad[bit.bit_length()-1]
   else:
    for i in range(j):
     c=labels[i][j]=(m>>i)&1;degree[i][c]+=1
    yield from rec(j+1,b)
    for i in range(j):degree[i][labels[i][j]]-=1
 yield from rec(2,0)
 print('nodes',sorted(nodes.items()))
def classify(s):
 E=dict(zip(edges,s));B={}
 for (i,j,k),row in zip(triples,R):
  if not E[i,j]==E[j,k]==E[i,k]:continue
  for u in sorted(B):
   if row[u]:
    r=B[u];row=norm(tuple(z*r[u]-row[u]*w for z,w in zip(row,r)))
  if any(row):
   p=next(t for t,x in enumerate(row) if x)
   B[p]=row
 # For this finite list the following tests certify every rejection.
 def eliminate(i,j):
  row=tuple(int(i<=t<j) for t in range(K-1))
  # Constant scale to permit exact comparisons of root-to-root distances.
  for u,r in sorted(B.items()):
   row=tuple(z*r[u]-row[u]*w for z,w in zip(row,r))
  return row
 D={e:eliminate(*e) for e in edges}
 if any(not any(w) for w in D.values()):return 'coincident'
 if any(D[e]==D[f] and E[e]!=E[f] for e,f in combinations(edges,2)):return 'mismatch'
 assert len(B)==K-2
 arr=norm(tuple([0]+[sum(D[0,i]) for i in range(1,K)]))
 if arr[1]<0:arr=tuple(-x for x in arr)
 if not all(x<y for x,y in zip(arr,arr[1:])):return 'reversed'
 L={arr[j]-arr[i]:E[i,j] for i,j in edges}
 if any(L[a]==L[b]==L.get(a+b) for a,b in combinations(L,2)):return 'sum'
 accepted[arr,s]=L
 return 'valid'

def reductions():
 import nine
 result=set()
 for X,Z in [(list(range(9)),{1,2,4,8}),([0,6,8,10,11,12,14,16,22],{3,5,6,10,12,14})]:
  for k in X:
   Y=[x for x in X if x!=k];A=norm(tuple(x-Y[0] for x in Y))
   L=tuple(int(Y[j]-Y[i] not in Z) for i,j in edges)
   if L[0]:L=tuple(1-t for t in L)
   result.add((A,L))
 return result
if __name__=='__main__':
 accepted={}
 print(Counter(classify(s) for s in enumerate_graphs()))
 U=reductions()
 assert U<=set(accepted)
 print('uncoloured',len(set(a for a,s in accepted)),'coloured',len(accepted),'extendible',len(U))
 for a,s in sorted(set(accepted)-U):
  L=accepted[a,s]
  print('sporadic',a,[sorted(d for d,c in L.items() if c==i) for i in range(2)])
