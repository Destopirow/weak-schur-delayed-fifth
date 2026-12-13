"""Universal no-mixed-triangle column masks for the ten matched packet."""
from matchtypes import *
import contextlib,io
def masks(L,w):
 with contextlib.redirect_stdout(io.StringIO()):T=inspect(L,w)
 C=[]
 for t in range(3):
  M=set()
  for a,b in product(T,repeat=2):
   I=a[t]&b[t];assert min(a[t].bit_count(),b[t].bit_count())>=2
   if I.bit_count()>=4:continue # at most three AP completions
   if I.bit_count()==3:
    s=0;reject=False
    for d in L:
     if (I>>s&((1<<d)-1)).bit_count()==3:reject=True
     s+=d
    if reject:continue # three powers of two never form an AP
   M.add(I)
  if M:
   I=(1<<10)-1
   for s in M:I&=s
   C.append((t,I))
 return T,C
def run():
 for i,l in enumerate(open('out/ten-types')):
  k,w,n=l.split();L=tuple(map(int,k.split(',')))
  T,C=masks(L,w)
  if len(L)>=2:
   assert not C or len(C)==1 and C[0][1].bit_count()>=1 or len(C)==2 and min(v.bit_count() for t,v in C)>=2
   if len(L)>=4:assert not T
  else:
   assert sum(any((a[t]&b[t]).bit_count()<2 for a,b in product(T,repeat=2)) for t in range(3))<=1
  print(i,k,len(T),C,flush=True)
if __name__=='__main__':run()
