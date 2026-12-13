"""Incremental G4 proof search for matching-three catalogue.
Replaces each assumption-terminal empty clause by a selector denial;
no untrusted assumptions in the final RUP replay.
"""
from purge7 import *
def broadcast(N,start,width,cap):
 import pysolvers
 from pysat.solvers import Solver
 W=json.loads(Path('out',f'catalog7-{N}.json').read_text())[start:start+width];n=max(t[0] for t in W)
 tag=f'broad7-{N}-{start}-{width}'
 t=time.monotonic();path=Path('/tmp',tag+'.cnf');raw=Path('out',tag+'.drat.gz');rup=Path('out',tag+'.fullcore');lit=Path('out',tag+'.lrat')
 m=sum(1 for _ in gen(W))
 with open(path,'w') as f,Solver(name='g4',with_proof=True) as S:
  print('p cnf',6*n+len(W),m,file=f)
  for cl in gen(W):
   if max(map(abs,cl))<=6*n:S.add_clause(cl)
   print(*cl,0,file=f)
  print('built',tag,m,time.monotonic()-t,flush=True)
  v=lambda x,c:5*x-4+c
  with gzip.open(raw,'wb',compresslevel=2) as g:
   seen=0
   for i,(span,X,K,p) in enumerate(W):
    A=[5*n+span]
    for x,c in p:
     if c>=0:A.append(v(x,c))
     else:A.extend(-v(x,c) for c in (2,3,4))
    S.conf_budget(cap)
    r=S.solve_limited(assumptions=A)
    if r is not False:
     print('open',i,span,r,S.accum_stats(),flush=True);return
    pysolvers.flushpr(S.solver.prfp);u=S.solver.prfile;u.seek(seen);block=u.read();seen=u.tell()
    assert block.endswith(b'0\n') and (len(block)==2 or block[-3]==10)
    g.write(block[:-2]);g.write(f'-{6*n+i+1} 0\n'.encode())
    if i%50==0:print('checked',i,S.accum_stats()['conflicts'],seen,time.monotonic()-t,flush=True)
   g.write(b'0\n')
  print('solve',S.accum_stats(),time.monotonic()-t,flush=True)
 with subprocess.Popen(['gzip','-dc',raw],stdout=subprocess.PIPE) as g:
  p=subprocess.run([os.environ.get('DRAT','drat-trim'),str(path),'-I','-w','-U','-l',str(rup)],stdin=g.stdout,stdout=subprocess.PIPE)
 print('replay',p.returncode,p.stdout[-400:],time.monotonic()-t,flush=True)
 if b's VERIFIED' in p.stdout:
  with gzip.open(Path('out',tag+'.core.gz'),'wb',compresslevel=3) as g,rup.open('rb') as f:
   for line in f:
    if not line.startswith(b'd '):g.write(line)
  print('done',tag,time.monotonic()-t,flush=True);return
if __name__=='__main__':broadcast(*map(int,sys.argv[1:]))
