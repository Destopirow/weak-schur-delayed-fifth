"""Regenerate certificate(s), then validate with drat-trim, not the SAT solver."""
import argparse
from pathlib import Path
import gzip
import os
import subprocess
import tempfile

from verify import clauses, collect

def check_output(result):
    if result.returncode or b's VERIFIED' not in result.stdout:
        raise RuntimeError(result.stdout[-2500:].decode(errors='replace'))

def main():
    from pysat.solvers import Solver
    ap=argparse.ArgumentParser()
    ap.add_argument('--case',help='regenerate a single case from cover63.json')
    ap.add_argument('--drat',default='drat-trim',help='path to external drat-trim')
    ap.add_argument('--output',type=Path,default=Path('out'))
    ap.add_argument('--overwrite',action='store_true')
    a=ap.parse_args()
    a.output.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as root:
        tmp=Path(root)
        subprocess.check_call([os.environ.get('CXX','g++'),'-O3','-std=c++17','src/catalog.cc','-o',str(tmp/'catalog')])
        subprocess.check_call([os.environ.get('CXX','g++'),'-O3','-std=c++17','src/look.cc','-o',str(tmp/'look')])
        cases=[q for p in (64,63,62) for q in collect(tmp,p)]
        selected=[q for q in cases if not a.case or q[0]==a.case]
        if not selected:raise ValueError('unknown case: '+a.case)
        for name,mask,pairs,exact in selected:
            target=a.output/(name+'.core.gz')
            if target.exists() and not a.overwrite:
                print('SKIP existing',target,flush=True)
                continue
            f=list(clauses(mask,pairs,exact))
            cnf=tmp/'case.cnf'; proof=tmp/'case.drat'; reduced=tmp/'case.core'
            with cnf.open('w') as h:
                print('p cnf 985',len(f),file=h)
                for c in f:print(*c,0,file=h)
            print('SOLVE',name,flush=True)
            with Solver(name='g4',bootstrap_with=f,with_proof=True) as s:
                if s.solve() is not False:raise RuntimeError('expected unsatisfiable: '+name)
                raw=s.solver.prfile
                raw.seek(0)
                with proof.open('wb') as h:
                    for line in raw:
                        if not line.startswith(b'd '):h.write(line)
                print('UNSAT',name,s.accum_stats(),flush=True)
            check_output(subprocess.run([a.drat,str(cnf),str(proof),'-I','-w','-U','-l',str(reduced)],capture_output=True))
            new=target.with_suffix('.tmp')
            with reduced.open('rb') as inp,new.open('wb') as out,gzip.GzipFile(fileobj=out,mode='wb',filename='',mtime=0,compresslevel=4) as z:
                for line in inp:
                    if not line.startswith(b'd '):z.write(line)
            new.replace(target)
            print('VERIFIED and saved',target,flush=True)
if __name__=='__main__':main()
