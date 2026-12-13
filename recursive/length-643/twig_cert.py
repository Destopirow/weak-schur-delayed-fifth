"""Projected deficit inequalities: to witness a missed event, pick only
a single absent site-colour fact from it. These clauses are weaker than
the event clauses and are used only to reduce discovery overhead.
"""
from peak_cert import *
class Twig(Peak):
 def emit(self,P,h,ig,inc,w):
  if w is None:return self.add(P,h,ig,inc)
  if not (2<=len(P)<=5 and valid(P) and P[-1][0]-self.L<=h<=self.L and h not in {i for i,t in P}):raise ValueError('offset')
  if not (len({t for t,m in inc})==len(inc) and {t for t,m in inc}<=set(C)-{t for i,t in P}):raise ValueError(inc)
  f=[-self.v(abs(i-h),t) for i,t in P];E=events(self.N,P,h)
  if not (len(set(ig))==len(ig) and set(ig)<=set(range(len(E)))):raise ValueError(ig)
  witnesses=set(map(tuple,w))
  if not all(any(e in witnesses for e in Q) for j,Q in enumerate(E) if j not in ig):raise ValueError('uncovered')
  f.extend(self.v(x,t) for x,t in sorted(witnesses))
  f.extend(-self.hole(append(P,h,t),m) for t,m in inc)
  f.append(self.hole(P,2-len(ig)+sum(m for _,m in inc)))
  self.f.append(f)
def twig(fn):
 d=json.loads(Path(fn).read_text());a=Twig(d['N'],d['L'])
 for t in d['pairs']:a.test(t)
 for P,h,ig,inc,w in d['tests']:a.emit(tuple(map(tuple,P)),h,ig,inc,w)
 return a
if __name__=='__main__':
 a=twig(sys.argv[1])
 for i,cl in enumerate(a.f):
  if len(cl)!=len(set(cl)):
   a.f[i]=list(dict.fromkeys(cl))
 a.dimacs(sys.argv[2])
