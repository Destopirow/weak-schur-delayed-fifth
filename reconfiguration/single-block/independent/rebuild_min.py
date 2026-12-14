"""Rebuild every minimum-cover formula and check every witness.

Requires python-sat 1.9.dev27 solely for the sequential counter encoder.
No SAT solver is invoked by this script.
"""
from pathlib import Path
from itertools import combinations
from pysat.card import CardEnc
import runpy,io
root=Path(__file__).resolve().parent
g=runpy.run_path(str(root.parent/'verify_consequences.py'))
W,Q,B=g['W'],g['Q'],g['B']
def refine(V,k):
 V=sorted(V);u={v:i+1 for i,v in enumerate(V)}
 K0=CardEnc.atmost(list(u.values()),bound=k,encoding=1)
 top=K0.nv
 clauses=list(K0.clauses)
 support={j:[] for j in W}
 for a,b in combinations(V,2):
  ses={a+b,b-a}&W
  if not ses:continue
  top+=1
  clauses.extend([[-top,u[a]],[-top,u[b]],[-u[a],-u[b],top]])
  for j in ses:support[j].append(top)
 clauses.extend(support.values())
 return V,u,clauses
def compare(rows,name):
 out=io.StringIO()
 print('p cnf',max(abs(x) for r in rows for x in r),len(rows),file=out)
 for r in rows: print(*r,0,file=out)
 assert (root/(name+'.cnf')).read_bytes()==out.getvalue().encode('ascii'),name
for X,expected in [(B,1),(B|Q,105)]:
 n=len(X)
 _,_,a=refine(X,20);compare(a,'mincover-%d'%n)
 _,index,a=refine(X,21)
 witnesses=[tuple(map(int,line.split())) for line in (root/f'exact-{n}.tsv').read_text().splitlines()]
 assert len(witnesses)==len(set(witnesses))==expected and witnesses==sorted(witnesses)
 for row in witnesses:
  assert row==tuple(sorted(set(row))) and len(row)==21
  assert set(row)<=X and W<=g['completions'](row,207)
  a.append([-index[x] for x in row])
 if n==35:assert set(witnesses[0])==g['K']
 compare(a,'covers-complete-%d'%n)
print('ALL_MINIMUM_COVER_INPUTS_REBUILT')
