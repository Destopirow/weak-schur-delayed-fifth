import gzip
from cut_cert import *
class Combo(Cuts):
 def __init__(self,N,L):
  super().__init__(N,L);self.allrows()
 def holes(self,d,c,right,r):
  P=((0,c),(d,r)) if right else ((0,r),(d,c))
  return [self.hole(P,i) for i in [1,2]]
 def test(self,t):
  d,c,right,r,h=t
  self.row(d,c,right)
  if r not in C or r==c or h in (0,d) or not (d-self.L<=h<=self.L):raise ValueError(('test',t))
  P=((0,c),(d,r)) if right else ((0,r),(d,c))
  E=[self.occurrence(Q) for Q in events(self.N,P,h)]
  g=[self.v(d,c),self.v(abs(h),P[0][1]),self.v(abs(h-d),P[1][1])]
  self.atleast(g,self.holes(d,c,right,r)+E,2)
def combo(fn):
 doc=json.loads(gzip.decompress(Path(fn).read_bytes()) if str(fn).endswith('.gz') else Path(fn).read_bytes());a=Combo(doc['N'],doc['L'])
 for t in doc['pairs']:a.test(t)
 for P,h,ig,inc in doc['tests']:a.add(tuple(map(tuple,P)),h,ig,inc)
 return a
if __name__=='__main__':combo(sys.argv[1]).dimacs(sys.argv[2])
