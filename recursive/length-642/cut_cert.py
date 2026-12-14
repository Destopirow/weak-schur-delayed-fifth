"""Nested shift bound. A test is one (valid) clause plus defining
implications for some event variables. Only the truth-value extensions
of an actual weak colouring are used in the proof.
"""
from depth_cert import append,valid,CNF,C,Path,json,sys

def events(N,P,h):
 # An event is an exact set of positive site-colour facts.
 w=P[-1][0];out=set()
 for x in (*range(1,1-h),*range(N+1-h,N+1-w)):
  out.add(tuple((x+i,c) for i,c in P))
 for i,c in P:
  x=abs(h-i)-min(i,h)
  if 1<=x<=N-w and 1<=x+h<=N:
   out.add(tuple(sorted([(x+j,r) for j,r in P]+[(x+h,c)])))
 return sorted(out)

class Cuts(CNF):
 def __init__(self,N,L):
  super().__init__(N,L)
  self.hit={}
 def occurrence(self,Q):
  if len(Q)==1:return self.v(*Q[0])
  if Q not in self.hit:
   z=self.hit[Q]=self.new()
   for x,t in Q:self.f.append([-z,self.v(x,t)])
  return self.hit[Q]
 def hole(self,P,num):
  if not 1<=num<=130:raise ValueError('bad threshold')
  if len(P)==1:
   ts=self.tokens[P[0][1]]
   return ts[num-1] if num<=len(ts) else None
  if ('miss',P,num) not in self.names:
   y=self.id(('miss',P,num))
   if num>1:self.f.append([-y,self.hole(P,num-1)])
  return self.id(('miss',P,num))
 def add(self,P,h,ignore,include):
  if not (1<=len(P)<=5 and valid(P) and P[-1][0]-self.L<=h<=self.L and h not in {i for i,t in P}):raise ValueError((P,h))
  if not (len({t for t,m in include})==len(include) and {t for t,m in include}<=set(C)-{t for i,t in P}):raise ValueError(include)
  clauses=[-self.v(abs(i-h),t) for i,t in P]
  e=events(self.N,P,h)
  if not (len(set(ignore))==len(ignore) and set(ignore)<=set(range(len(e)))):raise ValueError(ignore)
  clauses.extend(self.occurrence(q) for j,q in enumerate(e) if j not in ignore)
  clauses.extend(-self.hole(append(P,h,t),m) for t,m in include)
  z=self.hole(P,2-len(ignore)+sum(m for _,m in include))
  if z:clauses.append(z)
  self.f.append(clauses)
def readcuts(fn):
 doc=json.loads(Path(fn).read_text());a=Cuts(doc['N'],doc['L'])
 for P,h,ig,inc in doc['tests']:a.add(tuple(map(tuple,P)),h,ig,inc)
 return a
if __name__=='__main__':readcuts(sys.argv[1]).dimacs(sys.argv[2])
