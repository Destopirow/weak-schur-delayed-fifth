"""Finite list of possible ratios M/d for a distinguished exceptional group,
with no diameter restriction. Discovery and replay start here."""
from fractions import Fraction as Q
from collections import Counter,defaultdict
from itertools import combinations
D=[list(range(9,19)),[9,10,12,13,14,15,16,17,18,20]]
# Store (a,b) for position (a*M+b*d)/4.
def Y(k):return [(2,2*k),(-4,8*k)]
def Z(k):return [(a//2,b//2) for a,b in Y(k)]+[(2*a,2*b) for a,b in Y(k)]
def opp(t):return (4-t[0],-t[1])
def solve(v,w,x=1,y=1):
 # v/x = w/y
 a,b=v[0]*y-w[0]*x,v[1]*y-w[1]*x
 if a:return Q(-b,a)
 if not b:return 'identical'
def ratios(S):
 R=[set() for _ in range(4)]
 X=[(0,0),(2,0),(4,0)]+[p for k in S for p in [(0,4*k)]+Y(k)+Z(k)]
 assert len(X)==len(set(X))
 for v,w in combinations(X,2):
  q=solve(v,w)
  if q and q>=max(S):R[0].add(q)
 for k,l in combinations(S,2):
  for i,ww in enumerate([[(opp((0,4*k)),opp((0,4*l)))],[(v,w) for v in Y(k) for w in Y(l)]],1):
   for v,w in ww:
    for L in D:
     for a in L:
      for b in L:
       if a==b:continue
       q=solve(v,w,a,b)
       assert q!='identical'
       if q and q>=max(S) and 0<v[0]*q+v[1]<=4*q*a/max(L):R[i].add(q)
 # r=1: same right-hand exceptional group at (M-kd) covers
 # at least seven distinct second partners z_l for distinct l != k.
 for k in S:
  v=opp((0,4*k))
  for L in D:
   for a in L:
    hits=defaultdict(set);fixed=set()
    for l in S:
     if k==l:continue
     for w0 in Z(l):
      w=opp(w0)
      for b in L:
       if a==b:continue
       q=solve(v,w,a,b)
       if q=='identical':fixed.add(l)
       elif q and q>=max(S) and 0<q-k<=q*a/max(L):hits[q].add(l)
    assert len(fixed)<7
    R[3].update(q for q,t in hits.items() if len(t|fixed)>=7)
 return R
if __name__=='__main__':
 for S in D:
  R=ratios(S);A=set().union(*R)
  print(list(map(len,R)),len(A),min(A),max(A),max(q.numerator for q in A),max(q.denominator for q in A),flush=True)
