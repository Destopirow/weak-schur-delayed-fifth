"""Rank-two old matching-three planes. Enumerate every normalized
ten-set with its compulsory shifts over diameters up to N."""
from math import gcd
from itertools import combinations
from collections import Counter
import sys
def eg(a,b):
 if b==0:return abs(a),(-1 if a<0 else 1),0
 g,u,v=eg(b,a%b)
 return g,v,u-(a//b)*v
def basis(D):
 g=h=0
 for a,b in D:
  g,s,t=eg(g,a);h=s*h+t*b
 assert g>0
 w=gcd(*(b-a//g*h for a,b in D));assert w>0
 h%=w
 E=[(a//g,(b-a//g*h)//w) for a,b in D]
 a,b=max(E,key=lambda x:gcd(*x))
 k,s,t=eg(a,b);a//=k;b//=k
 return tuple((s*x+t*y,-b*x+a*y) for x,y in E),k
def points(D,N):
 E,k=basis(D);x=E[:10];s=E[10:];assert len(s)==3
 walls=[(b[0]-a[0],b[1]-a[1],-1) for a,b in zip(x,x[1:])]
 walls.extend((a,b,-1) for a,b in s)
 walls.extend((-a-x[-1][0],-b-x[-1][1],N) for a,b in s)
 for j in range(1,N//k+1):
  lo=hi=None;ok=True
  for a,b,c in walls:
   u=a*j+c
   if b>0:lo=-(u//b) if lo is None else max(lo,-(u//b))
   elif b<0:hi=u//(-b) if hi is None else min(hi,u//(-b))
   elif u<0:ok=False;break
  if not ok:continue
  assert lo is not None and hi is not None
  for z in range(lo,hi+1):
   if gcd(j,z)==1:yield tuple(a*j+b*z for a,b in E)
def parse(line):
 r,m,X,e,S=line.split();assert r=='2' and m=='3'
 s=list(map(int,(X+S).rstrip(',').split(',')))
 A=list(zip(s[::2],s[1::2]))
 Y=[(x-A[0][0],y-A[0][1]) for x,y in A[:10]]+[(x+A[0][0],y+A[0][1]) for x,y in A[10:]]
 return Y,e
def check(B):
 for i,Z in enumerate(B):
  if any(x+y in Z for x,y in combinations(Z,2)):return False
  if any(T&Z for T in B[:i]):return False
 return True
def records(N):
 seen=set()
 for line in sorted(set(open('out/stage7.raw'))):
  D,e=parse(line)
  for Z in points(D,N):
   X=Z[:10];S=tuple(sorted(Z[10:]))
   fresh=[{y-x for (x,y),v in zip(combinations(X,2),e) if int(v)==c} for c in (0,1)]
   U=(X,S,tuple(sorted(tuple(sorted(q)) for q in fresh)))
   if U in seen:continue
   seen.add(U)
   B=fresh+[{x+k for x in X} for k in S]
   if check(B):yield X,S,e,B
def prop(N,B):
 mask=[31]*(N+1);V=[];Q=[]
 for c,T in enumerate(B):
  for x in T:mask[x]=1<<c;Q.append(x)
 while Q:
  x=Q.pop();s=mask[x]
  for y in V:
   if mask[y]!=s:continue
   for z in (x+y,abs(x-y)):
    if z>N or z==x or z==y:continue
    old=mask[z];mask[z]&=~s
    if mask[z]==0:return None
    if mask[z]!=old and mask[z].bit_count()==1:Q.append(z)
  V.append(x)
 return mask
if __name__=='__main__':
 import json
 A=Counter()
 with open('out/rays7-open.jsonl','w') as f:
  for X,S,e,B in records(int(sys.argv[1])):
   N=max(X)+max(S);d=prop(N,B);A[d is None]+=1
   if d is not None:print(json.dumps([N,X,S,e,[sorted(q) for q in B]]),file=f)
 print(A)
