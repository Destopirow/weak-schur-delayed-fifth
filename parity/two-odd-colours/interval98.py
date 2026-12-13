#!/usr/bin/env python3
"""Generate the exact optional-prefix weak Schur formula for lengths 98..134, with the exact length-98 template blocked."""
from itertools import combinations
from pathlib import Path
from sys import argv
from witness133 import var, witness

def interval():
    for site in range(1,135):
        act=670+site
        odds=(site%2==1)
        if site==98:
            yield (act,)
        if site>1:
            yield (-act,act-1)
        yield (-act, *(var(site,c) for c in range(2 if odds else 5)))
        for c in range(5):
            yield (-var(site,c), act)
        for c,d in combinations(range(5),2):
            yield (-var(site,c),-var(site,d))
        if odds:
            for c in [2,3,4]:
                yield (-var(site,c),)
        for c in [3,4]:
            yield (-var(site,c), *(var(j,c-1) for j in range(2,site,2)))
    triples=sorted((a,z-a,z) for z in range(3,135) for a in range(1,(z+1)//2))
    for a,b,z in triples:
        cap=2 if any(x%2 for x in [a,b,z]) else 5
        for c in range(cap):
            yield tuple(-var(x,c) for x in [a,b,z])
    yield (var(1,0),)
    for c in [0,1]:
        yield tuple(var(j,c) for j in range(2,135,2))
    violation=[670+99]
    violation += [-var(i,0 if i<=49 else 1) for i in range(1,99,2)]
    violation += [-var(48,1),-var(98,0)]
    for i in range(2,98,2):
        violation.append(var(i,0))
        if i<48: violation.append(var(i,1))
    yield tuple(violation)

def check_overlap(word):
    w=word.strip()
    assert len(w)==98 and set(w)<=set('01234')
    assert set(w[::2])==set('01') and set('01')<=set(w[1::2])
    assert w[0:49:2]=='0'*25 and w[50:98:2]=='1'*24
    assert w[47]=='1' and w[97]=='0'
    assert '0' not in w[1:97:2] and '1' not in w[1:47:2]
    for z in range(3,99):
        for a in range(1,(z+1)//2):
            assert not w[a-1]==w[z-a-1]==w[z-1]

if __name__=='__main__':
    W=list(interval())
    assert len(W)==14862
    with Path(argv[1]).open('w',encoding='ascii',newline='\n') as f:
        print('p cnf',804,len(W),file=f)
        for row in W: print(*row,0,file=f)
    check_overlap(Path(argv[2]).read_text(encoding='ascii'))
    print(witness())
