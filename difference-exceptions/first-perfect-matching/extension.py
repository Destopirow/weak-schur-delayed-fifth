"""Replay the exact extension limit of the unique earliest matching geometry."""
from itertools import combinations
from math import prod
from pathlib import Path

X = (7, 11, 13, 16, 17, 22, 26, 32, 41, 47)
S = (0, 7, 33)
OLD = {x+s: 1 << (i+2) for i,s in enumerate(S) for x in X}
assert len(OLD) == 30
FRESH = {y-x for x,y in combinations(X,2)} - OLD.keys()
assert min(FRESH) == 1

def sums(n):
    return [(x,y,x+y) for x in range(1,n+1) for y in range(x+1,n+1-x)]

def count(n):
    nodes = 0
    d = [0] + [OLD.get(i, 3 if i in FRESH else 31) for i in range(1,n+1)]
    d[1] = 1
    def visit(d, t):
        nonlocal nodes
        nodes += 1
        while True:
            unresolved = []
            candidates = {}
            reduced = False
            for x,y,z in t:
                m = d[x] & d[y] & d[z]
                if m == 0:
                    continue
                v = [i for i in (x,y,z) if d[i].bit_count() > 1]
                if not v:
                    return 0
                if len(v) == 1:
                    i = v[0]
                    d[i] &= ~m
                    assert d[i]
                    reduced = True
                else:
                    unresolved.append((x,y,z))
                    for i in v:
                        candidates[i] = candidates.get(i,0) + 1
            t = unresolved
            if not reduced:
                break
        if not t:
            return prod(x.bit_count() for x in d[1:])
        i = min(candidates,key=lambda j:(d[j].bit_count(),-candidates[j],j))
        result = 0
        for c in range(5):
            if d[i] & (1<<c):
                new = d.copy()
                new[i] = 1<<c
                result += visit(new,t)
        return result
    return visit(d,sums(n)),nodes

if __name__ == "__main__":
    witness = [-1] + list(map(int, Path(__file__).with_name("witness121.txt").read_text().strip()))
    assert len(witness) == 122 and witness[1] == 0
    assert all(1 << witness[i] == bit for i,bit in OLD.items())
    assert all(witness[i] <= 1 for i in FRESH)
    assert all(not witness[x] == witness[y] == witness[z] for x,y,z in sums(121))
    assert [(x,y) for x,y in combinations(X,2) if witness[y-x] >= 2] == [(7,47),(11,22),(13,26),(16,32),(17,41)]
    for n, expected in [(121,26720),(122,0)]:
        got,nodes = count(n)
        print(n, got, nodes)
        assert got == expected
