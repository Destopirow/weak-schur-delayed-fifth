"""Stronger singletons, short direct tests, no assumption about
which tests are selected. Rely only on exact endpoint capacities."""
from sum_cert import *
class Peak(Sum):
 K=21
 def allrows(self):
  self.acc={}
  for c in C:
   for right in (0,1):
    a=self.tokens[c][:self.K]
    for d in range(1,self.L+1):
     b=self.v(self.N+1-d if right else d,c)
     prev=a;a=[]
     for j in range(min(self.K,len(prev)+1)):
      z=self.new();a.append(z)
      base=[-z]+([prev[j]] if j<len(prev) else [])
      self.f.append(base+[b])
      if j:self.f.append(base+[prev[j-1]])
     self.acc[d,c,right]=a
  Combo.allrows(self)
 def add(self,P,h,ignore,include):
  if len(P)>1:return super().add(P,h,ignore,include)
  if not (valid(P) and 1<=abs(h)<=self.L):raise ValueError('singleton')
  if not (len({t for t,m in include})==len(include) and {t for t,m in include}<=set(C)-{t for i,t in P}):raise ValueError(include)
  c=P[0][1];d=abs(h);B=2+sum(m for _,m in include)
  if B>self.K:return super().add(P,h,ignore,include)
  a=self.acc[d,c,int(h>0)]
  g=[-self.v(d,c)]+[-self.hole(append(P,h,r),m) for r,m in include]
  self.f.append(g+a[B-2:B-1])
  self.f.append(g+a[B-1:B]+[self.v(2*d,c)])
 def test(self,t):
  if t[-1]>0:return super().test(t)
  d,c,right,r,h=t
  self.row(d,c,right)
  if r not in C or r==c or h in (0,d) or not (d-self.L<=h<=self.L):raise ValueError(('test',t))
  P=((0,c),(d,r)) if right else ((0,r),(d,c))
  mandatory=tuple((i-h,u) for i,u in P)
  E=[self.occurrence(Q) for Q in events(self.N,P,h) if Q!=mandatory]
  g=[-self.v(d,c),-self.v(abs(h),P[0][1]),-self.v(abs(h-d),P[1][1])]
  m,n=self.holes(d,c,right,r)
  self.f.append(g+[m]+E)
def peak(fn):
 d=json.loads(Path(fn).read_text());a=Peak(d['N'],d['L'])
 for t in d['pairs']:a.test(t)
 for P,h,ig,inc in d['tests']:a.add(tuple(map(tuple,P)),h,ig,inc)
 return a
if __name__=='__main__':peak(sys.argv[1]).dimacs(sys.argv[2])
