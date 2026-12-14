"""Fixed-order DIMACS for stream_generate.sh, no SAT dependencies."""
from canopy_cert import canopy
import sys
def reproduce(fn,path):
 a=canopy(fn);repeats=0
 for i,c in enumerate(a.f):
  if len(set(c))!=len(c):
   y=list(dict.fromkeys(c));repeats+=len(c)-len(y);a.f[i]=y
 a.dimacs(path);print(a.top,len(a.f),repeats,flush=True)
if __name__=='__main__':reproduce(*sys.argv[1:])
