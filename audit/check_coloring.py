"""Check a weak-Schur coloring directly; uses no SAT implementation."""
from collections import Counter
from itertools import combinations
import argparse
import json
from pathlib import Path

def verify(groups, n, k):
    if not isinstance(groups, list) or len(groups) != k:
        raise ValueError(f"expected {k} color classes")
    if any(not isinstance(g,list) for g in groups):
        raise ValueError("partition must be a list of lists")
    flat = [v for g in groups for v in g]
    if any(type(v) is not int for v in flat):
        raise ValueError("all color-class entries must be integers")
    freq = Counter(flat)
    if len(flat) != n or set(freq)!=set(range(1,n+1)) or any(f!=1 for f in freq.values()):
        raise ValueError("color classes must partition 1,…,n exactly once")
    pair_count = 0
    for label,g in enumerate(groups,1):
        distinct = set(g)
        for x,y in combinations(sorted(g),2):
            if x+y>n:
                continue
            pair_count+=1
            if x+y in distinct:
                raise ValueError(f"color {label} contains {x}+{y}={x+y}")
    return pair_count

def controls():
    verify([[1,2]],2,1)  # Equal addends do not count.
    verify([[1,2,4,8],[3,5,6,7]],8,2)
    for classes,n,k in (([[1,2,3]],3,1),([[1,2,2],[]],3,2),([[True,2]],2,1)):
        try:
            verify(classes,n,k)
        except ValueError:
            pass
        else:
            raise RuntimeError("negative control was accepted")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("certificate",type=Path)
    p.add_argument("--n",type=int)
    p.add_argument("--colors",type=int,default=5)
    a=p.parse_args()
    controls()
    d=json.loads(a.certificate.read_text(encoding="utf-8"))
    g=d["partition"] if isinstance(d,dict) else d
    n=a.n if a.n is not None else sum(map(len,g))
    if isinstance(d,dict) and d.get("n",n)!=n:
        raise ValueError("declared n disagrees with target")
    checks=verify(g,n,a.colors)
    triples=sum((z-1)//2 for z in range(1,n+1))
    print(json.dumps(dict(n=n,colors=a.colors,class_sizes=list(map(len,g)),
                          same_color_distinct_pairs_with_sum_at_most_n=checks,
                          all_ordered_by_size_triples=triples,valid=True)))

if __name__=="__main__":
    main()
