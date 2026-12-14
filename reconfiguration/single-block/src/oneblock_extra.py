"""Rebuild low-cost auxiliary inputs and check the combinatorial tables.
Use in ws5-study/ first without arguments, and again with 'tables' after
running forceset and oneq. No third-party libraries."""
import json,sys
from pathlib import Path
from itertools import combinations
from oneblock import B,D,U
C=json.loads(Path('out/component.json').read_text())
F={int(k):v for k,v in C['frozen'].items()}
Q=sorted(set(D)-set(B))
assert Q==[2,52,57,171,176,179,180]
assert set(B)=={x for x in F if F[x]==1}
if len(sys.argv)==1:
 for k,A in [('B',B),('D',D)]:
  Path('out/forceset-'+k).write_text(' '.join(str(x if x in A else -x) for x in D)+'\n')
 with open('out/oneblock-q.in','w') as dst:
  for x in range(1,208):
   cols=C['movable'].get(str(x))
   mask=sum(1<<c for c in cols) if cols else 1<<F[x]
   print(mask,C['normal'][x-1],file=dst)
else:
 assert sys.argv[1:]==['tables']
 for k,A in [('B',B),('D',D)]:
  for n in (207,208):
   lines=Path(f'logs/forceset-{k}-{n}').read_text().splitlines()
   stats=[list(map(int,s.split())) for s in lines[1:]]
   assert [a[0] for a in stats]==list(range(21,len(A)+1))
   for i,c,m,*L in stats:
    assert c>=m>=0 and bool(m)==bool(L)
    if L:
     assert i==len(set(L))==len(L) and set(L)<=set(A)
     def cover(H):
      return set(range(1,n+1))-set(D)<={w for x,y in combinations(H,2) for w in (x+y,abs(x-y))}
     assert cover(L) and not any(cover(set(L)-{x}) for x in L)
   print(k,n,sum(a[1] for a in stats),sum(a[2] for a in stats),stats[0])
 counts={int(m):int(v) for m,v in map(str.split,Path('out/oneq.tsv').read_text().splitlines())}
 assert set(counts)==set(range(128))
 E=[(2,176),(52,176),(171,179),(176,180)]
 hist=[0]*8
 for m,v in counts.items():
  support={x for j,x in enumerate(Q) if m>>j&1}
  assert (v>0)==all(not set(e)<=support for e in E)
  assert v>=0
  hist[len(support)]+=v
 print('positive',sum(v>0 for v in counts.values()),'histogram',hist,'total',sum(hist))
