from pathlib import Path
import itertools as I
from collections import Counter
from pysat.card import CardEnc
D=Path(__file__).resolve().parent
native=D
q=[]
for l in (native/'reference/punctured-case-4').read_text().splitlines():
 if l.startswith('bin '):
  q.append({x:tuple(c for c in range(4) if int(t,16)&1<<c) for x,t in enumerate(l.split()[-1],1) if x!=4})
assert len(q)==4 and all(len(z)==103 for z in q)
def triples(V):
 return ((x,y,x+y) for x,y in I.combinations(sorted(V),2) if x+y in V)
def equivalent(n,cap,j):
 A=q[j]; V=range(1,n+1)
 main={(x,c):5*x-4+c for x in V for c in range(5)}
 base={(x,c):5*n+4*x-3+c for x in A for c in A[x]}
 miss={x:5*n+416+x for x in A}
 available={x:tuple(c for c in range(5) if cap or x not in A or c==4 or (x,c) in base) for x in V}
 pos=[tuple(main[x,c] for c in available[x]) for x in V]
 project=[tuple(base[x,c] for c in A[x]) for x in A]
 project+= [tuple(-base[x,c] for c in b) for x in A for b in I.combinations(A[x],2)]
 for x,U in A.items():
  for c in sorted(set(available[x])-{4}):
   mismatch=(-main[x,c],)
   if (x,c) in base:mismatch+=(base[x,c],)
   if cap:mismatch+=(miss[x],)
   project.append(mismatch)
 for ix in triples(A):
  for c in sorted(set(A[ix[0]]).intersection(*(A[i] for i in ix[1:]))):
   project.append(tuple(-base[i,c] for i in ix))
 for ix in triples(V):
  for c in sorted(set(available[ix[0]]).intersection(*(available[i] for i in ix[1:]))):
   pos.append(tuple(-main[i,c] for i in ix))
 counter=CardEnc.atmost(list(miss.values()),bound=1,encoding=1).clauses if cap else []
 expected=Counter(project+pos+list(map(tuple,counter)))
 tag=f'repaint-x-{n}-1-{j}-{cap}'
 lines=(native/'proof'/f'{tag}.cnf').read_text().splitlines()
 actual=Counter(tuple(map(int,l.split()[:-1])) for l in lines[1:])
 assert actual==expected
 p,m,nv,nc=lines[0].split();assert (p,m)==('p','cnf') and int(nc)==sum(expected.values())
 assert int(nv)==max(abs(x) for l in expected for x in l)
 print('INDEPENDENT_REPAINT_FORMULA',tag,nv,nc)
for N,k in [(120,0),(128,1)]:
 for j in range(4):equivalent(N,k,j)
for name,n,k in [('119',119,0),('binary1',127,1)]:
 L=(native/'reference'/f'repaint-x-{name}').read_text().splitlines()
 found=0
 for l in L:
  if not l.startswith('word '):continue
  _,a,_,b=l.split()
  if len(a)!=n:continue
  found+=1
  w=dict(enumerate(a,1));base={i:c for i,c in enumerate(b,1) if c!='-'}
  assert len(a)==n and len(b)==104 and set(w.values())<=set('01234') and set(base.values())<=set('0123') and set(range(1,105))-base.keys()=={4}
  for X in [w,base]:
   assert all(X[x]!=X[y] or X[x]!=X[z] for x,y,z in triples(X))
  diff=[i for i,c in base.items() if w[i] not in (c,'4')]
  assert diff==([] if k==0 else [100]),diff
  print('INDEPENDENT_REPAINT_WITNESS',n,k,diff)
 assert found
