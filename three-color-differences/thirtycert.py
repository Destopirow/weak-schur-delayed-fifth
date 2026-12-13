"""Necessary endpoint cover constraints for a hypothetical 31-point set
whose positive difference set is weakly three-colourable.
Conditional only on the ten-point anchor dichotomy. Python stdlib replay."""
from itertools import combinations
import sys
from pathlib import Path
E=[([*range(9,19)],[1,2,4,8],[3,5,6,7]),
   ([9,10,12,13,14,15,16,17,18,20],[1,2,4,8,11],[3,5,6,7])]
C=range(3)
def formula(M):
 assert M>=30 and M%6==0
 F=[];top=4*M+1
 def new():
  nonlocal top
  top+=1;return top
 def x(j):return 1+j
 def colour(d,c):return M+2+3*(d-1)+c
 def one(bits):
  F.append(bits)
  for a,b in combinations(bits,2):F.append([-a,-b])
 def five(sel,bits):
  A=[]
  for b in bits:
   B=[new() for _ in range(min(5,len(A)+1))]
   for j,v in enumerate(B):
    r=[-v]+A[j:j+1]
    F.append(r+[b])
    if j:F.append(r+[A[j-1]])
   A=B
  F.append([-sel,A[4]])
 F.append([x(0)]);F.append([x(M)])
 for j in range(1,M+1):one([colour(j,c) for c in C])
 for side in (0,1):
  def pos(j):return x(j if not side else M-j)
  for c in C:
   J=[[] for _ in range(M+1)]
   modes=[]
   if side!=0 or c!=0:
    m=new();modes.append(m);pairs=[]
    for d in range(1,M//2+1):
     b=new();pairs.append(b)
     F.append([-b,m])
     for k in (d,2*d):
      F.extend([[-b,pos(k)],[-b,colour(k,c)]])
      J[k].append(b)
    for d in range(1,M//4+1):F.append([-pairs[d-1],-pairs[2*d-1]])
    five(m,pairs)
   for S in E:
    for step in range(1,M//max(S[0])+1):
     for swap in (0,1):
      if side==c==0 and (swap or 2*max(S[0])*step<=M):continue
      u=new();modes.append(u)
      fresh=[r for r in C if r!=c]
      for vals,r in zip(S,[c,fresh[swap],fresh[1-swap]]):
       for k in vals:
        d=k*step
        F.append([-u,colour(d,r)])
        if r==c:
         F.append([-u,pos(d)]);J[d].append(u)
   one(modes)
   for d in range(1,M+1):F.append([-pos(d),-colour(d,c)]+J[d])
 return top,F
def dimacs(M,p):
 top,F=formula(M)
 with open(p,'w') as f:
  print('p cnf',top,len(F),file=f)
  for line in F:print(*line,0,file=f)
if __name__=='__main__':dimacs(int(sys.argv[1]),sys.argv[2])
