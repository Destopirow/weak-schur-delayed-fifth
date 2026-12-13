"""One-dimensional path families. Use either a generic 17-point
progression-free witness, or 252 left-endpoint colour tests. No SAT.
Every exit other than a successful assertion run means no conclusion."""
from families30 import *
from indep30 import pencil,apfree
from q9left import left
def linefamily(line):
 _,row,md,mask,rem,w,*z=line.split()
 row,md,mask,rem,w=map(int,(row,md,mask,rem,w));z=list(map(int,z))
 j,r=divmod(row,10000)
 ray=list(map(int,list(open('out/pack-rays'))[r].split()))[1:]
 H=T[j][-1]
 assert (md,mask,rem,w)==(0,262143,0,4)
 assert z==[3,0,0,-2*H,1,4] and ray==[H+k for k in T[j]]
 V=[mul(p,6) for p in [(3,-2*H),(0,1),(0,4*H),(0,4),(4,0)]]
 P=spec(j,j,V);O=V[4]
 def pos(i,d):return list(arm(P[i],O,d,i>=9))[-1]
 L=[(i,k,a,n-a) for i in range(9) for k in range(9,18) for n in (0,2) for a in range(n+1) if pos(i,a)==pos(k,n-a)]
 assert L==[(i,17-i,2,0) for i in range(9)]
 yield from emit(j,j,V,0,False,L)
def replay(files):
 cnt=Counter()
 for fn in files:
  for ix,line in enumerate(open(fn)):
   assert line.endswith('\n')
   ray=line.startswith('LINE ')
   if not ray and not line.startswith('F '):
    assert not fn.endswith('.pencil')
    continue
   cnt['families']+=1
   for Fm in (linefamily(line) if ray else family(line)):
    cnt['distinct']+=1
    r,s,V,W,X,Y,pairs=Fm
    x,d,y,e,O=V
    assert len(x)==2
    if not poss(Fm):continue
    cnt['possible']+=1
    J=None if ray else pencil(W)
    if J is not None:
     cnt['ap']+=1;R={F(a,b) for a,b in J}
    else:
     cnt['endpoint']+=1;R=set()
     for U in combinations(range(10),5):
      C=fixed(Fm,U);cnt['assignments']+=1
      if C is None:continue
      eq=next(conflicts(C),None)
      assert eq is not None,(fn,ix,U,V)
      if eq[1]:R.add(F(-eq[0],eq[1]))
    cnt['roots']+=len(R)
    for t in sorted(R):
     def at(v):return v[0]*t.denominator+v[1]*t.numerator
     if not 0<t<1 or any(at(v)<=0 for v in [x,d,y,e]):continue
     L=sorted({at(v) for v in W})
     if len(L)!=30 or min(L)!=0 or max(L)!=at(O):continue
     if apfree(L):continue
     c=3<<30;cnt['tested']+=1
     cnt['nodes']+=left([10000*r,at(x),at(d),0,c*L[-1]]+[c*j for j in L[1:-1]])
   if cnt['families']%1000==0:print('progress',cnt,flush=True)
 print('complete',cnt,flush=True)
if __name__=='__main__':replay(sys.argv[1:])
