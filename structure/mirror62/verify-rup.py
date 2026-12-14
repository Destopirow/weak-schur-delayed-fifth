"""Check the archived RUP-only DRAT proofs without Z3 or external libraries."""
from pathlib import Path
from runpy import run_path
from hashlib import sha256
import argparse,gzip,json,re

HERE=Path(__file__).resolve().parent

def check_rup(n,F,P):
    if not __debug__: raise RuntimeError('Assertions required even when imported')
    watched=[[] for _ in range(2*n+1)]
    units=[]
    def add(cl):
        A=list(dict.fromkeys(cl))
        assert all(1<=abs(k)<=n for k in A)
        if len(A)==1:
            units.append(A[0]); return
        assert len(A)>=2
        watched[A[0]].append(A)
        watched[A[1]].append(A)
    for c in F:add(c)

    def conflict(cl):
        state=[0]*(2*n+1)
        stack=units+[-k for k in cl]
        for lit in stack:
            if state[lit]<0:return True
            if state[lit]>0:continue
            state[lit]=1
            state[-lit]=-1
            lst=watched[-lit]
            i=0
            while i<len(lst):
                A=lst[i]
                if A[1]==-lit:A[0],A[1]=A[1],A[0]
                assert A[0]==-lit
                b=A[1]
                if state[b]>0:
                    i+=1
                    continue
                for j in range(2,len(A)):
                    a=A[j]
                    if state[a]>=0:
                        A[j],A[0]=A[0],a
                        lst[i]=lst[-1]
                        lst.pop()
                        watched[a].append(A)
                        break
                else:
                    if state[b]<0:return True
                    stack.append(b)
                    i+=1
        return False

    assert P and not P[-1]
    for i,cl in enumerate(P):
        assert all(1<=abs(k)<=n for k in cl)
        assert conflict(cl), ('not RUP',i+1,cl[:20])
        if not cl:
            assert i+1==len(P)
            return i+1
        add(cl)
    raise RuntimeError('No empty clause')

def archive(meta):
    source='verify-wings62.py' if meta['kind']=='wing' else 'verify-mirror62.py'
    fn=run_path(str(HERE/source))['validated']
    n,F=fn(meta['index'])
    assert (n,len(F))==(meta['variables'],meta['clauses'])
    dimacs=(f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in F)).encode('ascii')
    assert sha256(dimacs).hexdigest()==meta['dimacs']
    compressed=(HERE/meta['path']).read_bytes()
    assert len(compressed)==meta['gzipbytes'] and sha256(compressed).hexdigest()==meta['gzipsha']
    raw=gzip.decompress(compressed)
    assert len(raw)==meta['rawbytes'] and sha256(raw).hexdigest()==meta['rawsha']
    lines=[row.split() for row in raw.decode('ascii').splitlines()]
    assert all(v and v[-1]=='0' and all(re.fullmatch(r'-?[1-9][0-9]*',x) for x in v[:-1]) for v in lines)
    P=[list(map(int,v[:-1])) for v in lines]
    assert len(P)==meta['lines']
    k=check_rup(n,F,P)
    return k

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('kind',choices=('mirror','wing'))
    cli.add_argument('branch',choices=('0','1','2','3','4','all'))
    args=cli.parse_args()
    rows=json.loads((HERE/'PROOFS.json').read_text())
    for m in rows:
        if m['kind']==args.kind and (args.branch=='all' or m['index']==int(args.branch)):
            print(m['kind'],m['index'],archive(m),'checked RUP lines')
