"""Pure Python DIMACS builders and inputs for an independent exact counter."""
from pathlib import Path
from itertools import combinations, permutations
import argparse
import json

COL=tuple(range(5))
N=207
BANDS=((48,71),(102,125))
COMPONENT=Path(__file__).resolve().parents[1]/'component.json'

def reps():
    p={i:i for i in range(1,N+1)}
    for a,b in BANDS:
        for j in range(a,b+1):
            p[j]=a+(j-a)%4
    return p

def data(fn):
    doc=json.loads(fn.read_text())
    fixed={int(x):int(c) for x,c in doc['frozen'].items()}
    free={int(x):set(cs) for x,cs in doc['movable'].items()}
    assert len(fixed)==145 and len(free)==62 and set(fixed.values())==set(COL)
    assert not fixed.keys()&free.keys() and fixed.keys()|free.keys()==set(range(1,N+1))
    assert all(d and d<=set(COL) for d in free.values())
    return fixed,free,tuple(map(int,doc['normal']))

def primary(fixed):
    p=reps()
    def x(i,c):return 5*(p[i]-1)+c+1
    F=[]
    H=set()
    for z in range(1,N+1):
        if z==p[z]:
            F.append([x(z,c) for c in COL])
            F.extend([-x(z,c),-x(z,d)] for c,d in combinations(COL,2))
        for a in range(1,(z+1)//2):
            k=tuple(sorted({p[a],p[z-a],p[z]}))
            if k not in H:
                H.add(k)
                F.extend([-x(i,c) for i in k] for c in COL)
    order=(48,49,50,51,*range(1,31))
    for j,i in enumerate(order):
        for c in COL[1:]:
            F.append([-x(i,c)]+[x(k,c-1) for k in order[:j]])
    for q in permutations(COL):
        F.append(sorted({-x(i,q[c]) for i,c in fixed.items()}))
    return F

def independent(fixed):
    def x(i,c):return i+N*c
    F=[]
    for i in range(1,N+1):
        F.append([x(i,c) for c in COL])
        F.extend([-x(i,c),-x(i,d)] for c,d in combinations(COL,2))
    for a,b in combinations(range(1,N+1),2):
        if a+b<=N:
            F.extend([-x(a,c),-x(b,c),-x(a+b,c)] for c in COL)
    for a,b in BANDS:
        for i in range(a,b-3):
            for c in COL:
                F.extend([[-x(i,c),x(i+4,c)],[x(i,c),-x(i+4,c)]])
    # Ordinary first occurrences, not the custom priority of the compact CNF.
    for i in range(1,41):
        for c in COL[1:]:
            F.append([-x(i,c)]+[x(j,c-1) for j in range(1,i)])
    for q in permutations(COL):
        F.append([-x(i,q[c]) for i,c in sorted(fixed.items())])
    return F

def count_input(fixed,free,witness,out):
    domains=free|{x:{c} for x,c in fixed.items()}
    assert len(witness)==N and all(witness[x-1] in d for x,d in domains.items())
    p=reps()
    groups={x:set(COL) for x in set(p.values())}
    for i,d in domains.items():
        groups[p[i]].intersection_update(d)
    assert all(groups.values())
    assert all(witness[i-1]==witness[p[i]-1] for i in p)
    variables=[x for x in sorted(groups) if len(groups[x])>1]
    ids={x:i for i,x in enumerate(variables)}
    edges=set()
    for a,b in combinations(range(1,N+1),2):
        z=a+b
        if z>N:continue
        assert not(witness[a-1]==witness[b-1]==witness[z-1])
        g=sorted(set(p[i] for i in (a,b,z)))
        for c in set.intersection(*(groups[x] for x in g)):
            e=tuple(ids[x] for x in g if x in ids)
            assert e, 'fixed choices already contradict validity'
            edges.add((e,c))
    with out.open('w') as h:
        print(len(variables),len(edges),file=h)
        print(*(sum(1<<c for c in groups[x]) for x in variables),file=h)
        for e,c in sorted(edges):
            print(len(e),*(v for x in e for v in (x,c)),file=h)
    print(f'counting {len(variables)} movable variables and {len(edges)} restrictions',flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('dimacs','independent','count-input'))
    p.add_argument('out',type=Path)
    p.add_argument('--component',type=Path,default=COMPONENT)
    a=p.parse_args()
    fixed,free,witness=data(a.component)
    if a.mode=='count-input':
        count_input(fixed,free,witness,a.out)
        return
    F=(primary if a.mode=='dimacs' else independent)(fixed)
    with a.out.open('w') as h:
        print('p cnf',5*N,len(F),file=h)
        for c in F:print(*c,0,file=h)

if __name__=='__main__':
    main()
