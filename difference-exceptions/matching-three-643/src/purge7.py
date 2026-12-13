"""Projected exclusion of all primitive matching-three possibilities.
First generate catalogue once: python -B src/purge7.py prepare 643.
"""
from prop7 import records
import sys,json,gzip,subprocess,shutil,time
from pathlib import Path
def prepare(N):
 D={}
 for X,S,e,B in records(N):
  Z=sorted(B[:2],key=min)+B[2:];p={x:c for c,U in enumerate(Z) for x in U}
  if (X,S) not in D:D[X,S]=p;continue
  M=D[X,S];assert set(M)==set(p)
  for x in p:
   if p[x]!=M[x]:assert p[x]<2 and M[x] in (-1,0,1);M[x]=-1
 W=[]
 for (x,s),p in D.items():
  W.append([x[-1]+s[-1],x,s,sorted(p.items())])
 W.sort();Path('out',f'catalog7-{N}.json').write_text(json.dumps(W)+'\n')
 print('catalog',N,len(W),sum(len(w[3]) for w in W))
def gen(W):
 n=max(row[0] for row in W)
 v=lambda x,c:5*x-4+c;on=lambda x:5*n+x
 for z in range(1,n+1):
  yield [-on(z)]+[v(z,c) for c in range(5)]
  if z>1:yield [-on(z),on(z-1)]
  for a in range(5):
   for b in range(a):yield [-v(z,a),-v(z,b)]
   for x in range(1,(z+1)//2):yield [-v(x,a),-v(z-x,a),-v(z,a)]
 U=[]
 for i,(m,x,s,p) in enumerate(W):
  z=6*n+i+1;U.append(z)
  yield [-z,on(m)]
  for y,c in p:yield [-z,v(y,c)] if c>=0 else [-z,v(y,0),v(y,1)]
 yield U
def run(N,start,width,cap):
 from pysat.solvers import Solver
 W=json.loads(Path('out',f'catalog7-{N}.json').read_text())[start:start+width];n=max(t[0] for t in W)
 tag=f'purge7-{N}-{start}-{width}'
 t=time.monotonic();path=Path('/tmp',tag+'.cnf');raw=Path('out',tag+'.drat.gz');rup=Path('out',tag+'.fullcore')
 m=sum(1 for _ in gen(W))
 with open(path,'w') as f,Solver(name='g4',with_proof=True) as S:
  print('p cnf',6*n+len(W),m,file=f)
  for cl in gen(W):
   S.add_clause(cl);print(*cl,0,file=f)
  S.set_phases(cl);S.conf_budget(cap);print('built',tag,m,time.monotonic()-t,flush=True)
  r=S.solve_limited();print('solve',r,S.accum_stats(),time.monotonic()-t,flush=True)
  if r is not False:
   if r:
    model=set(S.get_model());print([start+i for i,v in enumerate(cl) if v in model])
   return
  S.solver.prfile.seek(0)
  with gzip.open(raw,'wb',compresslevel=2) as g:shutil.copyfileobj(S.solver.prfile,g)
 with subprocess.Popen(['gzip','-dc',raw],stdout=subprocess.PIPE) as g:
  p=subprocess.run(['../ws5-audit/drat-trim',str(path),'-I','-w','-U','-l',str(rup)],stdin=g.stdout,stdout=subprocess.PIPE)
 print('replay',p.returncode,p.stdout[-400:],time.monotonic()-t,flush=True)
 if b's VERIFIED' in p.stdout:
  with gzip.open(Path('out',tag+'.core.gz'),'wb',compresslevel=3) as g,rup.open('rb') as f:
   for line in f:
    if not line.startswith(b'd '):g.write(line)
if __name__=='__main__':
 if sys.argv[1]=='prepare':prepare(int(sys.argv[2]))
 else:run(*map(int,sys.argv[1:]))
