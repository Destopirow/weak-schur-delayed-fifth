"""Independent exact weak-sum CSP for 30-point positions with a left pure nine."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse

SCALE = 3 * 2**30
SHAPES = (
    ((0,1,2,3,4,5,6,7,8), (1,2,4,8), (3,5,6,7)),
    ((0,6,8,10,11,12,14,16,22), (1,2,4,8,11,16,22), (3,5,6,10,12,14)),
)

def check(kind, u, v, sites):
    assert len(sites) == len(set(sites)) == 30 and min(sites) == 0
    assert sites[0] == 0 and sites[1] == max(sites) and max(sites) % SCALE == 0
    assert u > 0 and v > 0
    shape,p,q = SHAPES[kind]
    marks = {SCALE*(u+v*j) for j in shape}
    assert marks <= set(sites)
    rem = set(sites)-marks-{0}
    ident = {}
    while rem:
        a = min(rem)
        b = 2*a
        if b not in rem:
            return 0
        ident[a] = a
        ident[b] = a
        rem -= {a,b}
    pairs = sorted(set(ident.values()))
    assert len(pairs) == 10
    diffs = {abs(a-b) for a,b in combinations(sites,2)}
    pool = pairs + sorted(diffs-ident.keys())
    slots = {d:k for k,d in enumerate(pool)}
    var = {d:slots[ident.get(d,d)] for d in diffs}
    mask = [6]*10 + [7]*(len(pool)-10)
    for values,bit in ((marks,1),({v*SCALE*z for z in p},2),({v*SCALE*z for z in q},4)):
        assert values <= diffs
        for d in values:
            mask[var[d]] &= bit
    if 0 in mask:
        return 0
    edges = sorted({tuple(sorted({var[a],var[b],var[a+b]}))
                    for a,b in combinations(sorted(diffs),2) if a+b in diffs})
    if any(len(edge)==1 for edge in edges):
        return 0
    incident = [[] for _ in pool]
    for row,edge in enumerate(edges):
        for i in edge:
            incident[i].append(row)
    visits = 0
    def solve(mask, todo):
        nonlocal visits
        visits += 1
        waiting = set(todo)
        while True:
            for color in (2,4):
                fixed = mask[:10].count(color)
                flex = [j for j in range(10) if mask[j] == 6]
                if fixed > 5 or fixed + len(flex) < 5:
                    return False
                if flex and (fixed == 5 or fixed + len(flex) == 5):
                    for j in flex:
                        mask[j] = 6^color if fixed == 5 else color
                        waiting.update(incident[j])
            if not waiting:
                break
            edge = edges[waiting.pop()]
            together = 7
            for i in edge:
                together &= mask[i]
            for b in (1,2,4):
                if not together&b:
                    continue
                other = [i for i in edge if mask[i] != b]
                if not other:
                    return False
                if len(other) == 1:
                    j = other[0]
                    mask[j] ^= b
                    waiting.update(incident[j])
        undecided = [i for i,bits in enumerate(mask) if bits.bit_count()>1]
        if not undecided:
            return True
        j = min(undecided, key=lambda i: (mask[i].bit_count(), -len(incident[i])))
        for b in (1,2,4):
            if mask[j]&b:
                trial = mask[:]
                trial[j] = b
                if solve(trial, incident[j]):
                    return True
        return False
    assert not solve(mask, range(len(edges))), (kind,u,v,sites)
    return visits

def main():
    p=argparse.ArgumentParser()
    p.add_argument('files', nargs='+', type=Path)
    args=p.parse_args()
    for path in args.files:
        n=0
        counts=Counter()
        for line in path.read_text().splitlines():
            if line.startswith('F ') or line.startswith('LINE '):
                continue
            code,u,v,*sites=map(int,line.split())
            k=code//10000
            visits=check(k,u,v,sites)
            n+=1
            counts['nodes']+=visits
            counts['setup_rejected']+=not visits
            counts['max_nodes']=max(counts['max_nodes'],visits)
        print(path.name, n, dict(counts), flush=True)

if __name__=='__main__':
    main()
