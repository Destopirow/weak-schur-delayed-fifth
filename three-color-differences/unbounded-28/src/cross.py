"""One ten-point exceptional packet versus a monochromatic family.
No SAT calls; all ratios are integers/Fractions."""
from fractions import Fraction
from itertools import combinations,product
from collections import Counter
from time import monotonic
E=[tuple(range(9,19)),(9,10,12,13,14,15,16,17,18,20)]
def palette(W):
 return [W,(1,2,4,8,11) if W==E[1] else (1,2,4,8),(3,5,6,7)]
def words(W):
 p={d:k for k,L in enumerate(palette(W)) for d in L}
 pairs=[(i,j,p[y-x]) for (i,x),(j,y) in combinations(enumerate(W),2)]
 M=list(range(10,18)) if W==E[0] else list(range(12,18))
 A=[W.index(x) for x in M];n=0;r=Counter()
 for w in product(range(3),repeat=10):
  if any(w[i]==w[j]==c for i,j,c in pairs):continue
  k=sum(w[i]==0 for i in A);assert 2*k>=len(A)
  n+=1;r[k]+=1
 print('matrix',W[-1],n,sorted(r.items()))
def scales(i,j):
 R=set()
 for orientation,(X,Y) in enumerate(((E[i],E[j]),(E[j],E[i]))):
  for a,b in combinations(X,2):
   for z in (a+b,4*a-2*b,4*b-2*a):
    if z<=0:continue
    for y in Y:
     t=Fraction(2*y,z);R.add(t if orientation==0 else 1/t)
 if i==j:R={t for t in R if t<=1}
 return sorted(R)
def direct(i,j,p,q):
 X=[p*x for x in E[i]];Y=[q*y for y in E[j]]
 if set(X)&set(Y):return -1
 D=sorted({abs(x-y) for x,y in combinations([0]+X+Y,2)})
 J={x:j for j,x in enumerate(D)};A=[[] for _ in D]
 for k,z in enumerate(D):
  for h,x in enumerate(D):
   if 2*x>=z:break
   if z-x not in J:continue
   r=J[z-x]
   A[h].append((r,k));A[r].append((h,k));A[k].append((h,r))
 F=sorted(range(len(A)),key=lambda h:-len(A[h]));n=0
 def solve(B,Q):
  nonlocal n
  n+=1
  while Q:
   h=Q.pop();c=B[h]
   for l,r in A[h]:
    if not B[l]&B[r]&c:continue
    if B[l]!=c and B[r]!=c:continue
    t=r if B[l]==c else l;B[t]^=c
    if not B[t]:return False
    if B[t].bit_count()==1:Q.append(t)
  z=next((x for x in F if B[x].bit_count()==2),None)
  if z is None:z=next((x for x in F if B[x]==7),None)
  if z is None:return True
  for c in (1,2,4):
   if B[z]&c:
    T=B[:];T[z]=c
    if solve(T,[z]):return True
  return False
 for a,b in product((0,1),repeat=2):
  B=[7]*len(D)
  for h,r,t,d in [(i,a,0,p),(j,b,1,q)]:
   labels=[t,2,1-t] if r else [t,1-t,2]
   for values,c in zip(palette(E[h]),labels):
    for x in values:B[J[x*d]]&=1<<c
  if min(B):assert not solve(B,[z for z in F if B[z]!=7])
 return n
if __name__=='__main__':
 for T in E:words(T)
 for i,j in [(0,0),(0,1),(1,1)]:
  t=monotonic();R=scales(i,j);L=[direct(i,j,f.numerator,f.denominator) for f in R]
  Z=[n for n in L if n>=0]
  print(i,j,len(R),len(Z),sum(Z),max(Z),monotonic()-t,flush=True)
