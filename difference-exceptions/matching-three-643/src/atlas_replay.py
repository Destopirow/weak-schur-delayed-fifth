"""Regenerate all selector CNFs for the matching-three proof, and
independently replay trimmed files with an external DRAT checker.
Usage: python -B src/atlas_replay.py             (replay all)
       python -B src/atlas_replay.py 282 path   (one CNF)
"""
from purge7 import gen
import sys,subprocess,os,json,tempfile
from pathlib import Path
def emit(F,W):
 n=max(t[0] for t in W);m=sum(1 for t in gen(W))
 with open(F,'w') as f:
  print('p cnf',6*n+len(W),m,file=f)
  for cl in gen(W):print(*cl,0,file=f)
 return m
def replay(W,stem,checker):
 with tempfile.TemporaryDirectory() as work:
  cnf=Path(work,'a.cnf');m=emit(cnf,W)
  proof=Path('out',stem+'.core.gz')
  with subprocess.Popen(['gzip','-dc',proof],stdout=subprocess.PIPE) as g:
   r=subprocess.run([checker,str(cnf),'-I','-w','-U'],stdin=g.stdout,stdout=subprocess.PIPE)
  if g.returncode or r.returncode or b's VERIFIED' not in r.stdout:
   raise RuntimeError((stem,r.stdout[-500:]))
  print(stem,len(W),m,proof.stat().st_size,'VERIFIED',flush=True)
if __name__=='__main__':
 W=json.loads(Path('out/catalog7-643.json').read_text());assert len(W)==1410
 if len(sys.argv)==3:
  t=int(sys.argv[1]);assert t in range(0,1410,282)
  emit(sys.argv[2],W[t:t+282])
 else:
  for t in range(0,1410,282):
   replay(W[t:t+282],f'broad7-643-{t}-282',os.environ.get('DRAT','drat-trim'))
