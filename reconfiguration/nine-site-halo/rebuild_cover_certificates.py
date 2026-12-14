import json
from itertools import combinations
from pathlib import Path
from pysat.card import CardEnc
from pysat.solvers import Solver
d=Path(__file__).resolve().parent
C=json.loads((d/'component.json').read_text())
F={int(i):v for i,v in C['frozen'].items()}
B={x for x,t in F.items() if t==1}
D=B|{2,52,57,171,176,179,180}
W=set(range(1,208))-D
def witness_pairs(Y,A):
 P={x:[] for x in Y}
 for a,b in combinations(sorted(A),2):
  for x in {a+b,b-a}&Y:P[x].append({a,b})
 return P
Q=witness_pairs(W,B)
X={x for x,p in Q.items() if not set.intersection(*p)}
assert X==W-{37,76,77,80,151,152,191,192,206} and len(X)==156
bounds={t:sum(F.get(i)==t for i in X) for t in [0,2,3,4]}
assert all(bounds.values()),bounds
print('FOUND_X_AND_GROUP_INTERSECTIONS',sorted(W-X),bounds)
Q={x:Q[x] for x in sorted(X)}
bad=[]
for y in combinations(sorted(B),2):
 if any(not any(not p.intersection(y) for p in L) for L in Q.values()):bad.append(y)
assert len(bad)==39
(d/'possible-two-exceptions.tsv').write_text(''.join(f'{a}\t{b}\n' for a,b in bad))
print('POSSIBLE_TWO_EXCEPTIONS',len(bad),'covered',595-len(bad))
def formula(A,k):
 I={i:c+1 for c,i in enumerate(sorted(A))}
 C=CardEnc.atmost(list(I.values()),k,encoding=1)
 rows=list(C.clauses); top=C.nv
 need={x:[] for x in X}
 for a,b in combinations(sorted(A),2):
  p={a+b,b-a}&X
  if not p:continue
  top+=1;rows.extend([[-top,I[a]],[-top,I[b]],[-I[a],-I[b],top]])
  for x in p:need[x].append(top)
 rows.extend(need[x] for x in sorted(need))
 return I,rows
def verify_unsat(name,rows):
 with (d/f'{name}.cnf').open('w') as o:
  print('p cnf',max(abs(x) for r in rows for x in r),len(rows),file=o)
  for r in rows:print(*r,0,file=o)
 with Solver(name='g4',bootstrap_with=rows,with_proof=True) as s:
  assert s.solve() is False
  (d/f'{name}.rup').write_text('\n'.join(s.get_proof())+'\n')
for A,k,e in [(B,20,21),(D,19,1)]:
 _,f=formula(A,k-1);n=len(A);verify_unsat(f'min-{n}',f)
 I,f=formula(A,k);P=witness_pairs(X,A);found=[]
 with Solver(name='g4',bootstrap_with=f) as s:
  while s.solve():
   m=set(s.get_model());w=tuple(sorted(i for i,x in I.items() if x in m))
   assert len(w)==k and all(any(p<=set(w) for p in L) for L in P.values())
   found.append(w)
   s.add_clause([-I[i] for i in w])
 assert len(found)==len(set(found))==e
 if A==D:assert set(found[0])-B=={52,171}
 found.sort()
 (d/f'min-{n}.tsv').write_text(''.join('\t'.join(map(str,w))+'\n' for w in found))
 verify_unsat(f'all-{n}',f+[[-I[i] for i in w] for w in found])
 print('MINIMUM_COVERS',n,k,e)
