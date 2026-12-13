"""Independently reconstruct the 1..b anchor-displacement problem."""
import argparse
import itertools
import json
from pathlib import Path
import subprocess
import tempfile
from pysat.card import CardEnc, EncType

D=Path(__file__).resolve().parents[1]

def f_number_major(F,b):
    def v(i,c):return 5*(i-1)+c+1
    N=207
    out=[]
    for a in range(1,N+1):
        for c,d in itertools.combinations(range(5),2):
            out.append([-v(a,c),-v(a,d)])
        out.append([v(a,c) for c in range(5)])
    for a in range(1,N+1):
        for c in range(5):
            for b0 in range(a+1,N-a+1):
                out.append([-v(a,c),-v(b0,c),-v(a+b0,c)])
    ds=[-v(i,c) for i,c in sorted(F.items())]
    out.append(ds)
    card=CardEnc.atmost(ds,bound=b,top_id=5*N,encoding=EncType.seqcounter)
    out.extend(card.clauses)
    return out,card.nv

def write(path,f,nv):
    with Path(path).open('w') as h:
        print('p cnf',nv,len(f),file=h)
        for c in f:print(*c,0,file=h)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--drat',default='drat-trim')
    a=p.parse_args()
    data=json.loads((D/'component.json').read_text())
    F={int(x):c for x,c in data['frozen'].items()}
    assert len(F)==145
    f,nv=f_number_major(F,12)
    with tempfile.NamedTemporaryFile('w',suffix='.cnf') as h:
        write(h.name,f,nv)
        with subprocess.Popen(['gzip','-dc',D/'certificates/iso12.core.gz'],stdout=subprocess.PIPE) as s:
            r=subprocess.run([a.drat,h.name,'-w','-I','-U'],stdin=s.stdout,capture_output=True)
        print(r.stdout.decode(errors='replace'))
        assert r.returncode==0 and b's VERIFIED' in r.stdout
if __name__=='__main__':main()
