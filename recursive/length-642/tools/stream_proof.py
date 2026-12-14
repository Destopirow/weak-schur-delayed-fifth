"""Send Glucose4.1's DRAT to a FIFO, compressed by gzip. The file
descriptor must be read/write to satisfy fdopen's mode; never use this
in a long-running driver, as closing Glucose's C stream requires Python
process shutdown. Run as a separate proof-producing process.
"""
from pathlib import Path
import sys,os,resource,time
def send(cnf,fifo,cap):
 from pysat.solvers import Solver
 import tempfile
 def clauses():
  with open(cnf) as f:
   for line in f:
    if line.startswith(('c','p')):continue
    v=list(map(int,line.split()));assert v[-1]==0 and 0 not in v[:-1]
    yield v[:-1]
 t=time.monotonic()
 # Open O_WRONLY first to synchronize with the gzip reader. Keep
 # the reader live through setup of the read/write C file pointer.
 with open(fifo,'wb',buffering=0) as _:
  fp=open(fifo,'r+b',buffering=0)
  tempfile.TemporaryFile=lambda:fp
  s=Solver(name='g4',bootstrap_with=clauses(),with_proof=True)
 print('START',s.nof_vars(),s.nof_clauses(),time.monotonic()-t,flush=True)
 s.conf_budget(cap);r=s.solve_limited()
 print('RESULT',r,s.accum_stats(),time.monotonic()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
 if r is not False:sys.exit(1)
if __name__=='__main__':send(sys.argv[1],sys.argv[2],int(sys.argv[3]))
