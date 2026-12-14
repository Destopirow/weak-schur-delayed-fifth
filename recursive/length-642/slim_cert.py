"""Compact equivalent encoding of pair tests; no auxiliary cardinalities
for direct two-anchor exams. For discovery and pruning."""
from combo_cert import *
class Slim(Combo):
 def test(self,t):
  d,c,right,r,h=t
  self.row(d,c,right)
  if r not in C or r==c or h in (0,d) or not (d-self.L<=h<=self.L):raise ValueError(('test',t))
  P=((0,c),(d,r)) if right else ((0,r),(d,c))
  E=[self.occurrence(Q) for Q in events(self.N,P,h)]
  g=[-self.v(d,c),-self.v(abs(h),P[0][1]),-self.v(abs(h-d),P[1][1])]
  m,n=self.holes(d,c,right,r)
  if not E:self.f.append(g+[n]);return
  self.f.append(g+[n]+E)
  for i in range(len(E)):self.f.append(g+[m]+E[:i]+E[i+1:])
def slim(fn):
 d=json.loads(Path(fn).read_text());a=Slim(d['N'],d['L'])
 for t in d['pairs']:a.test(t)
 for P,h,ig,inc in d['tests']:a.add(tuple(map(tuple,P)),h,ig,inc)
 return a
if __name__=='__main__':slim(sys.argv[1]).dimacs(sys.argv[2])
