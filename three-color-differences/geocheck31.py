"""No SAT, no colours. Replays the last step of the thirty-point bound
using exact endpoint covers by two- and ten-element sets."""
from ratio31 import Q,ratios,D
def universe(scales):
 P={Q(0),Q(1),Q(1,2),Q(1,3),Q(2,3)}
 for S,R in zip(D,scales):
  for q in R:
   for term in S:
    y=term/q
    if y<=Q(1,2):continue
    while y not in P:
     P.update((y,1-y))
     if not Q(1,4)<y<Q(3,4):break
     y=2*y-1 if y>Q(1,2) else 2*y
 return P
def reduce():
 scales=[set().union(*ratios(S)) for S in D]
 while True:
  P=universe(scales)
  print('support',len(P),list(map(len,scales)),flush=True)
  new=[{q for q in A if all(k/q in P for k in S)} for S,A in zip(D,scales)]
  if new==scales:return sorted(P),[sorted(t) for t in scales]
  scales=new
def run():
 P,A=reduce();I={x:i for i,x in enumerate(P)}
 pieces=[];at=[[[] for _ in P] for side in (0,1)]
 for side in (0,1):
  def add(vals):
   sites=[I[x if not side else 1-x] for x in vals]
   mask=sum(1<<i for i in sites)
   assert mask.bit_count()==len(sites)
   for i in sites:at[side][i].append(len(pieces))
   pieces.append((mask,side))
  for x in P[1:]:
   if 2*x in I:add((x,2*x))
  for S,T in zip(D,A):
   for q in T:add([k/q for k in S])
 start=sum(1<<I[x] for x in (0,Q(1,2),1))
 cycle=sum(1<<I[x] for x in (Q(1,3),Q(2,3)))
 count=0;closed=[]
 def dfs(U,C):
  nonlocal count
  count+=1
  best=None
  for s in (0,1):
   rem=U&~C[s]
   while rem:
    bit=rem&-rem;rem^=bit
    options=[]
    for j in at[s][bit.bit_length()-1]:
     m,t=pieces[j];assert s==t
     if not m&C[s] and (U|m).bit_count()<=31:options.append(j)
    if not options:return
    if best is None or len(options)<len(best):best=options
  if best is None:
   v=U.bit_count();closed.append(v)
   assert v<31 and not (v==29 and not U&cycle)
   if v+10>31:return
   best=[j for j,(m,s) in enumerate(pieces) if m.bit_count()==10 and not m&U]
  for j in best:
   m,s=pieces[j];c=C.copy();c[s]|=m
   dfs(U|m,c)
 for m,s in pieces:
  if s==0 and m.bit_count()==10:
   dfs(start|m,[1|m,1<<I[1]])
 print('NO COVER',count,'closed',closed)
if __name__=='__main__':run()
