"""Shared threshold prefixes for boundary deficits.
P[d,c,j,dir] is true exactly when D_c + #c on the d-term
boundary in that direction is >= j (using truthful extensions).
Write two unary partial sums of two child deficits each. Each combination
must fit the shared threshold, counting chi(2d)=c if available.
"""
from slim_cert import *
class Sum(Slim):
 def allrows(self):
  self.acc={}
  for c in C:
   for right in (0,1):
    a=self.tokens[c][:10]
    for d in range(1,self.L+1):
     b=self.v(self.N+1-d if right else d,c)
     prev=a;a=[]
     for j in range(min(10,len(prev)+1)):
      z=self.new();a.append(z)
      base=[-z]+([prev[j]] if j<len(prev) else [])
      self.f.append(base+[b])
      if j:self.f.append(base+[prev[j-1]])
     self.acc[d,c,right]=a
  super().allrows()
 def partial(self,a,b):
  u=[self.new() for _ in range(4)]
  for i,j in [(i,j) for i in range(3) for j in range(3) if i+j>0]:
   self.f.append(([-a[i-1]] if i else [])+([-b[j-1]] if j else [])+[u[i+j-1]])
  return u
 def row(self,d,c,right):
  k=(d,c,right)
  if k in self.rows:return
  if d not in range(1,self.L+1) or c not in C or right not in (0,1):raise ValueError('row')
  self.rows.add(k)
  h=[self.holes(d,c,right,r) for r in C if r!=c]
  u=self.partial(*h[:2]);w=self.partial(*h[2:]);a=self.acc[k]
  for i in range(5):
   for j in range(5):
    q=[-self.v(d,c)]+([-u[i-1]] if i else [])+([-w[j-1]] if j else [])
    self.f.append(q+a[i+j:i+j+1])
    self.f.append(q+a[i+j+1:i+j+2]+[self.v(2*d,c)])
def build(fn):
 raw=Path(fn).read_bytes()
 d=json.loads(gzip.decompress(raw) if str(fn).endswith('.gz') else raw)
 a=Sum(d['N'],d['L'])
 for t in d['pairs']:a.test(t)
 for P,h,ig,inc in d['tests']:a.add(tuple(map(tuple,P)),h,ig,inc)
 return a
if __name__=='__main__':build(sys.argv[1]).dimacs(sys.argv[2])
