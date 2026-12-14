from pathlib import Path
from itertools import combinations
import json,sys
root=Path(__file__).resolve().parent
ref=root/'reference'
r=Path(sys.argv[1]) if len(sys.argv)>1 else ref/'census.log'
rows={}
witnesses={}
for l in r.read_text().splitlines():
 if l.startswith('count '):
  _,n,g,m=l.split();rows[int(n),int(g)]=int(m)
 elif l.startswith('witness '):
  _,n,g,w=l.split();n,g=int(n),int(g);assert len(w)==n
  assert {i for i,c in enumerate(w,1) if c=='-'}=={g} and set(w)<={'0','1','2','3','-'}
  assert all(w[a-1]=='-' or not (w[a-1]==w[b-1]==w[a+b-1]) for a in range(1,n+1) for b in range(a+1,n+1-a))
  witnesses[n,g]=w
assert rows=={(101,1):68634736,**{(n,4):m for n,m in enumerate((168632,249224,131792,61264,28672,44864,13568),101)}} and set(rows)==set(witnesses)
D={int(i) for i,c in json.loads((ref/'component.json').read_text())['frozen'].items() if int(c)==1}|{2,52,57,171,176,179,180}
assert len(D)==42
P=[(x,y) for x,y in combinations(range(2,105,2),2) if x<=66 and (x%6==0 or y%6==0) and (y<=100 or (x,y)==(4,102))]
assert len(P)==595
P=[(x,y) for x,y in P if not {x,y}<=D];assert len(P)==527
out=''.join(f'{x}\t{y}\n' for x,y in P)
if len(sys.argv)>2 and sys.argv[2]=='generate':
 (ref/'candidate-pairs.tsv').write_text(out)
assert (ref/'candidate-pairs.tsv').read_text()==out
print('WITNESSES_AND_527_PAIR_FILTER_VERIFIED')
