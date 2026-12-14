"""A projected cut may extend the guard window past L, without adding
any new site variables. Check coverage of every potentially unseen event.
"""
from twig_cert import *
class Canopy(Twig):
 def emit(self,P,h,ig,inc,w):
  if w is None:return super().emit(P,h,ig,inc,w)
  W=2*self.L
  if not (1<=len(P)<=5 and valid(P) and P[-1][0]<=W and P[-1][0]-W<=h<=W and h not in {i for i,t in P}):raise ValueError('offset')
  if not (len({t for t,m in inc})==len(inc) and {t for t,m in inc}<=set(C)-{t for i,t in P}):raise ValueError(inc)
  f=[-self.v(abs(i-h),t) for i,t in P]
  E=events(self.N,P,h)
  if not (len(set(ig))==len(ig) and set(ig)<=set(range(len(E)))):raise ValueError(ig)
  S=set(map(tuple,w))
  if not all(any(e in S for e in Q) for j,Q in enumerate(E) if j not in ig):raise ValueError('event')
  f.extend(self.v(x,t) for x,t in sorted(S))
  f.extend(-self.hole(append(P,h,t),m) for t,m in inc)
  k=2-len(ig)+sum(m for _,m in inc);z=self.hole(P,k)
  if z is not None:f.append(z)
  self.f.append(f)
def canopy(fn):
 d=json.loads(Path(fn).read_text());a=Canopy(d['N'],d['L'])
 for t in d['pairs']:a.test(t)
 for P,h,ig,inc,w in d['tests']:a.emit(tuple(map(tuple,P)),h,ig,inc,w)
 return a
if __name__=='__main__':canopy(sys.argv[1]).dimacs(sys.argv[2])
