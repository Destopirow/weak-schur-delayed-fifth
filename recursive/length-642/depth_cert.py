"""Recursive endpoint tests for weak Schur colourings."""
from wall_cert import *
def exceptional(N,P,h):
 # P consists of offsets 0..w, labelled by distinct colours.
 w=P[-1][0]
 es=set(range(1,1-h))|set(range(N+1-h,N+1-w))
 es.update(abs(h-i)-min(i,h) for i,c in P)
 return sorted(x for x in es if 1<=x<=N-w)
def append(P,h,c):
 b=min(0,h)
 return tuple(sorted((i-b,t) for i,t in P+((h,c),)))
def valid(P):
 return len(P)==len({i for i,t in P})==len({t for i,t in P}) and P[0][0]==0 and P==tuple(sorted(P)) and all(t in C for _,t in P)
class Depth(CNF):
 def __init__(self,N,L,cap):
  super().__init__(N,L)
  self.cap=cap;self.error={};self.hit={}
  self.allrows()
 def holes(self,d,c,right,r):
  return self.slots(((0,c),(d,r)) if right else ((0,r),(d,c)))
 def slots(self,P):
  if P not in self.error:
   a=self.error[P]=[self.new() for _ in range(self.cap)]
   for x,y in zip(a,a[1:]):self.f.append([x,-y])
  return self.error[P]
 def occurrence(self,x,P):
  k=(x,P)
  if k not in self.hit:
   z=self.hit[k]=self.new()
   for i,t in P:self.f.append([-z,self.v(x+i,t)])
  return self.hit[k]
 def branch(self,P,h,include):
  if not (2<=len(P)<=5 and valid(P) and P[-1][0]-self.L<=h<=self.L and h not in {i for i,t in P}):raise ValueError((P,h))
  if not (set(include)<=set(C)-{t for i,t in P} and len(include)==len(set(include))):raise ValueError(include)
  old=self.slots(P)
  g=[self.v(abs(i-h),t) for i,t in P]
  # If the true deficit reaches cap, neglect this test. Otherwise even
  # truncated child deficits imply a valid lower bound on the parent.
  g.append(-old[-1])
  E=[self.occurrence(x,P) for x in exceptional(self.N,P,h)]
  extras=[-z for c in include for z in self.slots(append(P,h,c))]
  self.atleast(g,old+E+extras,2+len(extras))
def readdepth(fn):
 doc=json.loads(Path(fn).read_text());a=Depth(doc['N'],doc['L'],doc['cap'])
 for P,h,S in doc['tests']:a.branch(tuple(map(tuple,P)),h,S)
 return a
if __name__=='__main__':readdepth(sys.argv[1]).dimacs(sys.argv[2])
