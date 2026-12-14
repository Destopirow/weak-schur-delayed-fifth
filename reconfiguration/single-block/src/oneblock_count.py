"""Finite residual check and counts, conditional on the external search
for the four monochromatic groups. Standard library, no SAT or randomness.
"""
import component as a
from oneblock import D,B,U,T
from itertools import combinations
from collections import Counter
from math import factorial
fixed=sorted(set(a.F)-set(B))
def assertions():
 assert list(B)==[i for i in a.F if a.R[i]==1]
 assert set(fixed)<=set(U) and len(fixed)==110
 assert len(D)==42 and len(U)==166 and U[-1]==208
 assert all(not set(t)<=set(D) for t in T)
 assert all(any(set(t)-set(B)=={x} for t in T) for x in U)
 # Verify the four extra groups are exactly the numbered lists used
 # in the standalone bit-set proof.
 inp=list(map(int,open('out/onebit-4.in').read().split()))
 assert inp[:len(U)+2]==[len(U),*U,4]
 i=len(U)+2
 for c in (0,2,3,4):
  x=[t for t in fixed if a.R[t]==c]
  assert inp[i]==len(x) and inp[i+1:i+1+len(x)]==x
  i+=len(x)+1
 assert i==len(inp)
 # After the four groups have been named 0,2,3,4, prove by singleton
 # propagation plus one negative fact in turn that all B must be 1.
 q=[0]+[31]*207
 for x in fixed:q[x]=1<<a.R[x]
 assert a.propagate(q,fixed[:])
 trials=[]
 for x in B:
  assert q[x]&2
  if q[x]!=2:
   trials.append((x,list(a.vertices(q[x]))))
   for c in a.vertices(q[x]^2):
    z=q[:];z[x]=1<<c
    assert not a.propagate(z,[x])
 print('residual B candidates',trials,flush=True)
 # 208 is blocked in every colour by a pair on the fixed groups.
 pairs={}
 for c in range(5):
  X=[x for x in a.F if a.R[x]==c]
  pairs[c]=next((i,j) for i,j in combinations(X,2) if i+j==208)
 print('208 blockers',pairs,flush=True)
 # The 4-colour restriction itself is blocked by the four pairs with
 # colours other than 1, independently of the B saturation.
 assert all(set(pairs[c])<=set(U) for c in (0,2,3,4))
 W=a.R[:]
 for i in D:W[i]=1
 assert a.valid(W)
 assert all(W[x]!=1 for x in U if x<208)
 print('witness projected', ''.join(str(W[x]) for x in U if x<208),flush=True)
 return q
def count():
 assertions()
 # Set all D (rather than just B) to 1; this restores exactly the
 # 4-colour projection to U excluding 208. Propagate all pinned sites.
 q=[0]+[31]*207
 for x in fixed:q[x]=1<<a.R[x]
 for x in D:q[x]=2
 assert a.propagate(q,fixed+list(D))
 assert not any(q[x]&2 for x in U if x<208)
 print('direct domains',Counter(m.bit_count() for m in q[1:]),flush=True)
 b,e=a.compress(q)
 cnt=a.count(b,e)
 print('per assignment',cnt,'H-labelled 4-colour words',cnt*factorial(4),'cache',a.count.cache_info(),flush=True)
if __name__=='__main__':count()
