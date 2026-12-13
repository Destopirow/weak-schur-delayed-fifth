"""Standalone matching-four RUP replay. Usage:
python -B src/cert6.py                # all 16 blocks, N<=300
python -B src/cert6.py prefix         # only the first block, N<=208
python -B src/cert6.py 0 /tmp/s.cnf   # generate one block with start index 0
"""
import json,sys,os,subprocess,tempfile
from pathlib import Path
from records6 import tables
def clauses(W):
 n=W[-1][0];on=lambda i:5*n+i;v=lambda i,c:5*i-4+c
 for z in range(1,n+1):
  yield [-on(z)]+[v(z,c) for c in range(5)]
  if z>1:yield [-on(z),on(z-1)]
  for c in range(5):
   for a in range(c):yield [-v(z,c),-v(z,a)]
   for i in range(1,(z+1)//2):yield [-v(i,c),-v(z-i,c),-v(z,c)]
 selectors=[]
 for i,(m,X,S,p) in enumerate(W):
  t=6*n+i+1;selectors.append(t)
  yield [-t,on(m)]
  for x,c in p:
   if c==-1:
    for a in (2,3,4):yield [-t,-v(x,a)]
   else:yield [-t,v(x,c)]
 yield selectors
def emit(W,path):
 n=W[-1][0];m=sum(1 for _ in clauses(W))
 with open(path,'w') as f:
  print('p cnf',6*n+len(W),m,file=f)
  for cl in clauses(W):print(*cl,0,file=f)
 return m
def replay(W,start,dir):
 path=Path(dir,'f.cnf');m=emit(W,path);tag=f'proven6-300-{start}-{len(W)}'
 file=Path('out',tag+'.core.gz');checker=os.environ.get('DRAT','drat-trim')
 with subprocess.Popen(['gzip','-dc',file],stdout=subprocess.PIPE) as g:
  p=subprocess.run([checker,str(path),'-I','-w','-U'],stdin=g.stdout,stdout=subprocess.PIPE)
 if g.returncode or p.returncode or b's VERIFIED' not in p.stdout:raise RuntimeError((tag,p.stdout[-500:]))
 print(tag,m,file.stat().st_size,'VERIFIED',flush=True)
def main():
 prefix=len(sys.argv)==2 and sys.argv[1]=='prefix'
 W=sorted(tables('out/planes6.208' if prefix else 'out/planes6.300'))
 if len(W)!=(433 if prefix else 14502):raise ValueError('incomplete catalogue')
 groups=[(0,433)]+[(j,min(1000,len(W)-j)) for j in range(433,len(W),1000)]
 if len(sys.argv)==3:
  start=int(sys.argv[1]);emit(W[start:start+dict(groups)[start]],sys.argv[2]);return
 with tempfile.TemporaryDirectory() as dir:
  for start,z in groups:replay(W[start:start+z],start,dir)
if __name__=='__main__':main()
