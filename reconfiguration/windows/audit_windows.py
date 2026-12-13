"""Independent word-count and CNF check for the 207-component recognition.
Use python-sat==1.9.dev27 only to rediscover the refutation.
"""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import argparse
import json

N = 207
C = tuple(range(5))
COMPONENT = Path(__file__).resolve().parents[1] / 'component.json'


def domains(doc):
    one = {int(i): (c,) for i, c in doc['frozen'].items()}
    many = {int(i): tuple(cs) for i, cs in doc['movable'].items()}
    assert set(one).isdisjoint(many) and set(one) | set(many) == set(range(1, N+1))
    assert len(one) == 145 and len(many) == 62
    assert all(cs and set(cs) <= set(C) and tuple(sorted(set(cs))) == cs for cs in (*one.values(), *many.values()))
    d = tuple((one | many)[i] for i in range(1, N+1))
    return d, one


def dictionaries(d, m, w):
    boxes = [set() for _ in range(m)]
    words = [set() for _ in range(m)]
    for p in range(N-w+1):
        r = (p+1) % m
        boxes[r].add(d[p:p+w])
        words[r].update(product(*d[p:p+w]))
    return boxes, words


def count(words, m, w):
    # Differences from discovery script: start from the actual words of the
    # first phase and then count by transitions indexed by suffix and phase.
    step = [defaultdict(set) for _ in range(m)]
    for r, row in enumerate(words):
        for word in row:
            step[r][word[:-1]].add(word[-1])
    ways = defaultdict(int)
    for u in words[1%m]:
        ways[u[1:]] += 1
    for i in range(2, N-w+2):
        nxt = defaultdict(int)
        for old, n in ways.items():
            for c in step[i%m].get(old, ()):
                nxt[(*old[1:], c)] += n
        ways = nxt
    return sum(ways.values())


def independent_formula(boxes, d, m, w):
    top = N*5
    def var(i, c):
        return c*N+i
    clauses = []
    for i in range(1, N+1):
        p = [var(i,c) for c in C]
        clauses.append(p)
        clauses.extend([-a,-b] for a,b in combinations(p,2))
    for x,y in combinations(range(1,N+1), 2):
        z=x+y
        if z<=N:
            clauses.extend([-var(x,c),-var(y,c),-var(z,c)] for c in C)
    for i in range(1,N-w+2):
        selected=[]
        for box in sorted(boxes[i%m]):
            top+=1
            selected.append(top)
            for j, row in enumerate(box):
                # Rather than a positive admissible-colors clause, use a
                # single binary exclusion for each color outside the domain.
                clauses.extend([-top, -var(i+j,c)] for c in C if c not in row)
        clauses.append(selected)
    # Ask for some site outside its exact component projection (possibly a
    # non-anchor). This is logically equivalent under the known component
    # theorem but is a different clause from the original.
    clauses.append([var(i,c) for i, row in enumerate(d,1) for c in C if c not in row])
    return clauses, top


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mod',type=int)
    p.add_argument('width',type=int)
    p.add_argument('out',type=Path,nargs='?')
    p.add_argument('--component',type=Path,default=COMPONENT)
    p.add_argument('--solver',default='g42')
    p.add_argument('--budget',type=int,default=500000)
    a=p.parse_args()
    assert a.mod>0 and 2<=a.width<=N
    d, _=domains(json.loads(a.component.read_text()))
    b, words=dictionaries(d,a.mod,a.width)
    print(f'm={a.mod} w={a.width} boxes={list(map(len,b))} '
          f'words={list(map(len,words))} total={count(words,a.mod,a.width)}',flush=True)
    if not a.out:
        return
    f,v=independent_formula(b,d,a.mod,a.width)
    from pysat.solvers import Solver
    with Solver(name=a.solver,bootstrap_with=f,with_proof=True) as sat:
        sat.conf_budget(a.budget)
        answer=sat.solve_limited()
        print(f'answer={answer} vars={v} clauses={len(f)} stats={sat.accum_stats()}',flush=True)
        if answer is True:
            model=set(sat.get_model())
            witness=tuple(next(c for c in C if c*N+i in model) for i in range(1,N+1))
            assert all(witness[x-1]!=witness[y-1] or witness[x-1]!=witness[x+y-1]
                       for x,y in combinations(range(1,N+1),2) if x+y<=N)
            assert any(c not in d[i] for i,c in enumerate(witness))
            assert all(witness[i:i+a.width] in words[(i+1)%a.mod] for i in range(N-a.width+1))
            print(''.join(map(str,witness)),flush=True)
            return
        if answer is None:
            raise SystemExit('Budget exhausted; no conclusion')
        with a.out.with_suffix('.cnf').open('w') as sink:
            print('p cnf',v,len(f),file=sink)
            for q in f:
                print(*q,0,file=sink)
        a.out.with_suffix('.drat').write_text('\n'.join(sat.get_proof())+'\n')

if __name__=='__main__':
    main()
