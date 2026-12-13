"""Check completeness of local q30full job logs. Not a substitute for rerunning."""
from pathlib import Path
from hashlib import sha256
import sys
def main(prefix):
 tally=[]
 for k in (-1,0,10,11,20,21,22):
  p=Path(f'logs/{prefix}-{k}')
  if p.stat().st_size!=0:raise ValueError(f'uncleared cases: {k}')
  rows=[line.split() for line in Path(str(p)+'.sum').read_text().splitlines()]
  if [int(row[0]) for row in rows]!=list(range(29,644)):raise ValueError(f'incomplete: {k}')
  if any(len(row)!=9 or row[6]!='0' or row[7]!='0' for row in rows):raise ValueError(f'check: {k}')
  total=[sum(int(r[i]) for r in rows) for i in (2,4,5,7)]
  tally.append(total)
  print(k,*total,sep='\t')
 print('all',*map(sum,zip(*tally)),sep='\t')
 for fn in ['src/nearten.cc','src/nearpack.py','src/makerays.py','out/pack-rays','src/q30full.cc','src/qew.inc']:
  print(sha256(Path(fn).read_bytes()).hexdigest(),fn)
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'force2')
