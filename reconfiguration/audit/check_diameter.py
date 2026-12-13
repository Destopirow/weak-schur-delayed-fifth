"""Independent replay of the six upper-bound cases of the 207 component."""
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations, combinations_with_replacement, product
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
from pysat.card import CardEnc, EncType, ITotalizer
from pysat.formula import IDPool

ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'certificates'
N=207; B=52
doc=json.loads((ROOT/'component.json').read_text())
F={int(i):c for i,c in doc['frozen'].items()}
D={int(i):tuple(v) for i,v in doc['movable'].items()}
W={i:int(c) for i,c in enumerate(doc['normal'],1)}
M=sorted(D)
special=(192,204)
X=[x for x in M if x not in special]
Z=[x for x in X if len(D[x])==3]
T=set(Z)|set(special)
bit={i:1<<j for j,i in enumerate(M)}
allD={**{i:{c} for i,c in F.items()},**{x:set(v) for x,v in D.items()}}
E=set()
for i in range(1,N+1):
    for j in range(i+1,N-i+1):
        trip=(i,j,i+j)
        cc=allD[i]&allD[j]&allD[i+j]
        if not cc:continue
        ix=sum(bit.get(x,0) for x in trip)
        assert ix.bit_count() in (2,3)
        E|={(ix,c) for c in cc}
E=sorted(E)
assert len(E)==370 and len(M)==62 and len(X)==60 and len(Z)==19
assert all(W[x] not in (2,3) and set(D[x])-{W[x]}=={2,3} for x in Z)
assert all(not any(ix&bit[x] and c==W[x] for ix,c in E) for x in X)
assert [(ix,c) for ix,c in E if ix&bit[192] and ix&bit[204]]==[(bit[192]|bit[204],3)]

def formula(s,t,bound=B):
    ids=IDPool()
    def literal(y,x,c):return ids.id((y,x,c))
    F=[]
    for side,layer in enumerate((s,t)):
        for x in M:
            opts=[literal(side,x,c) for c in D[x]]
            F.append(opts)
            F.extend([-a,-b] for a,b in combinations(opts,2))
        for ix,c in E:
            F.append([-literal(side,x,c) for x in M if ix&bit[x]])
        F.extend([[literal(side,x,int(c))] for x,c in zip(special,layer)])
    g=[];active=[]
    for x in X:
        a=ids.id(('agree',x));g.append(a)
        for c in D[x]:
            z=literal(0,x,c);t1=literal(1,x,c)
            F.append([a,-z,-t1])
            if c==W[x]:continue
            e0=ids.id(('active',0,x,c));e1=ids.id(('active',1,x,c))
            active.extend((e0,e1))
            F.extend([[-e0,z],[-e0,-t1],[-e1,t1],[-e1,-z]])
        if x in Z:
            for c in (2,3):
                m=ids.id(('cross',x,c))
                p=literal(0,x,c);q=literal(1,x,5-c)
                F.extend([[-m,p],[-m,q],[-p,-q,m]])
    delta=sum(c!=d for c,d in zip(s,t))
    F.extend(CardEnc.atleast(active,bound+1-delta,vpool=ids,encoding=EncType.seqcounter).clauses)
    with ITotalizer(g,ubound=60+delta-bound+len(Z),top_id=ids.top) as z:
        F.extend(z.cnf.clauses)
        nofit=[-z.rhs[60+delta-bound+k-1] for k in range(20)]
        ids.occupy(ids.top+1,z.top_id)
    unavailable=[]
    for ix,c in E:
        vertices=[x for x in M if ix&bit[x]]
        if len(T.intersection(vertices))<2:continue
        directions=(('S','J','H') if x in T else ('H',) for x in vertices)
        for direction in product(*directions):
            arriving={x for x,p in zip(vertices,direction) if p=='J'}
            departing={x for x,p in zip(vertices,direction) if p=='S'}
            if not arriving or not departing:continue
            required=tuple((x,5-c if x in arriving else c,5-c if x in departing else c) for x in vertices)
            if any(x in special and (a,b)!=(int(s[special.index(x)]),int(t[special.index(x)])) for x,a,b in required):continue
            w=ids.id(('pattern',required))
            for x,d,e in required:
                F.extend([[-w,literal(0,x,d)],[-w,literal(1,x,e)]])
            unavailable.append((departing,arriving,w))
    manifest=A/('path'+s+t+'-52.json')
    templates=json.loads(manifest.read_text())
    for K,O in templates:
        assert len(K)==len(set(K)) and set(K)<=set(Z)
        assert len(O)==len(T)-len(K) and set(O)==T-set(K)
        pos={x:i for i,x in enumerate(O)}
        clause=[nofit[len(K)]]
        for S,J,w in unavailable:
            if (S|J)<=pos.keys() and max(pos[x] for x in J)<min(pos[x] for x in S):
                clause.append(w)
        F.append(clause)
    return F,max(abs(v) for c in F for v in c),len(templates)

def verify(pair, checker):
    s,t=pair
    f,nv,n= formula(s,t)
    base=f'path{s}{t}-52'
    print('START',base,'clauses',len(f),'vars',nv,'templates',n,flush=True)
    with tempfile.NamedTemporaryFile('w',suffix='.cnf') as q:
        print('p cnf',nv,len(f),file=q)
        for c in f:print(*c,0,file=q)
        q.flush()
        with subprocess.Popen(['gzip','-dc',A/(base+'.core.gz')],stdout=subprocess.PIPE) as gz:
            proof=subprocess.run([checker,q.name,'-w','-I','-U'],stdin=gz.stdout,capture_output=True)
    assert proof.returncode==0 and b's VERIFIED' in proof.stdout, proof.stdout[-2000:]
    print('VERIFIED',base,proof.stdout.decode().split('verification time:')[-1].strip(),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--drat',default='drat-trim')
    p.add_argument('--jobs',type=int,default=2)
    o=p.parse_args()
    with ThreadPoolExecutor(max_workers=o.jobs) as pool:
        list(pool.map(lambda pair:verify(pair,o.drat),combinations_with_replacement(('22','23','32'),2)))
    print('VERIFIED all six orientation-independent pairs; diameter at most 52.')
