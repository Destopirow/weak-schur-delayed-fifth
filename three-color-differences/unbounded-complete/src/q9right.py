"""Direct exhaustive three-colour completion of remaining projected
D(X) with right packet labelled 0 and its pure differences labelled by
the two-colour nine-point theorem."""
from itertools import combinations
import sys
T=[list(range(9)),[0,6,8,10,11,12,14,16,22]]
A=[[1,2,4,8],[1,2,4,8,11,16,22]]
B=[[3,5,6,7],[3,5,6,10,12,14]]
def check(row):
 k,u,v,*X=row;c=3<<30
 assert len(X)==len(set(X))==30 and min(X)==0 and max(X)==X[1] and X[1]%c==0
 Y=[(u+v*t)*c for t in T[k]]
 assert set(X[1]-y for y in Y)<=set(X)
 H=sorted(set(abs(a-b) for a,b in combinations(X,2)))
 E={x:i for i,x in enumerate(H)}
 d=[7]*len(H);q=[]
 for t,Z in enumerate((Y,[v*c*x for x in A[k]],[v*c*x for x in B[k]])):
  for x in Z:
   i=E[x];d[i]&=1<<t
   if not d[i]:return 0
   q.append(i)
 R=set(X[1]-x for x in X if x<X[1])-set(Y)
 assert len(R)==20
 pairs=[]
 while R:
  z=min(R)
  if 2*z not in R:return 0
  pairs.append((E[z],E[2*z]))
  R-={z,2*z}
 nodes=0
 def solve(d,q,known):
  nonlocal nodes
  nodes+=1
  while q:
   i=q.pop();x=H[i];M=d[i]
   for j in known:
    if d[j]!=M:continue
    y=H[j]
    for z in (x+y,abs(x-y)):
     if z==x or z==y or z not in E:continue
     m=E[z]
     if not d[m]&M:continue
     d[m]^=M
     if not d[m]:return False
     if d[m]&(d[m]-1)==0:q.append(m)
   known.append(i)
  W=[i for i,e in enumerate(d) if e&(e-1)]
  if not W:return True
  i=min(W,key=lambda j:(d[j].bit_count(),j))
  for t in (1,2,4):
   if not d[i]&t:continue
   e=d[:];e[i]=t
   if solve(e,[i],known[:]):return True
  return False
 for U in combinations(range(10),5):
  D=d[:]
  for j,(a,b) in enumerate(pairs):
   m=2 if j in U else 4;D[a]&=m;D[b]&=m
  if 0 in D:continue
  units=[i for i,t in enumerate(D) if t.bit_count()==1]
  assert not solve(D,units,[])
 return nodes
if __name__=='__main__':
 n=s=m=0
 for line in open(sys.argv[1]):
  assert len(line.split())==33
  w=check(list(map(int,line.split())))
  n+=1;s+=w;m=max(m,w)
  if n%100==0:print(n,s,m,flush=True)
 print(n,s,m,flush=True)
