"""Independent RUP encoding of monochromatic frozen-coordinate blocks."""
from itertools import combinations, permutations
from pathlib import Path
import json
import sys

def read():
    f={int(x):y for x,y in json.loads((Path(__file__).resolve().parent.parent/'component.json').read_text())['frozen'].items()}
    assert sorted(list(f.values())).count(0)==22
    assert len(f)==145 and all(1<=p<=207 and c in range(5) for p,c in f.items())
    return f
def instances(n,a,b,f):
    def var(x,c): return 5*(x-1)+1+c
    cases=list(combinations(range(5),2))
    assert (a,b) in cases
    U={x for x,v in f.items() if v==a or v==b}
    for x,y in combinations(sorted(U),2):
        if x+y in U and len({f[x],f[y],f[x+y]})==2:
            print('blocks forced different by',x,y,x+y, file=sys.stderr)
            break
    else: raise AssertionError('missing mixed-color witness')
    yield from ((var(x,0 if c==a else 1),) for x,c in f.items() if c in (a,b))
    for c in (4,3):
        for i in range(67,0,-1):
            yield [-var(i,c),*(var(j,c-1) for j in range(i-1,0,-1))]
    if n==207:
        rest=sorted(set(range(5))-{a,b})
        for values in permutations((2,3,4)):
            p={a:0,b:1,**dict(zip(rest,values))}
            yield [-var(x,p[c]) for x,c in reversed(tuple(f.items()))]
    for i,j in combinations(range(1,n+1),2):
        if i+j<=n:
            for c in range(4,-1,-1): yield [-var(i+j,c),-var(j,c),-var(i,c)]
    for x in range(n,0,-1):
        for c,d in cases: yield [-var(x,c),-var(x,d)]
        yield [var(x,c) for c in range(4,-1,-1)]

def main(n,a,b,output):
    assert n in (207,208)
    f=list(instances(n,a,b,read()))
    with Path(output).open('w') as of:
        print('p cnf',5*n,len(f),file=of)
        for cl in f: print(*cl,0,file=of)
if __name__=='__main__': main(*map(int,sys.argv[1:4]),sys.argv[4])
