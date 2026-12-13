#!/usr/bin/env python3
"""Build O2(5) component proof formulas from the cut hypotheses."""
import argparse
from itertools import combinations
from pathlib import Path
from prefix import clauses

def emit(path, n, clauses):
    with path.open("w", encoding="ascii") as f:
        print("p cnf", n, len(clauses),file=f)
        for c in clauses:
            print(*c,0,file=f)

def generate(rows,output):
    all_clauses=list(clauses(134,67))
    start=next(i for i,c in enumerate(all_clauses) if all(x<=-403 for x in c))
    evens=all_clauses[:start]
    odds=[c for c in all_clauses[start:] if len(c)!=2]
    odds.extend(tuple(-z for z in C) for C in combinations(range(403,470),3))
    A=[]
    for line in rows.read_text(encoding="ascii").splitlines():
        shifts=tuple(map(int,line.split()))
        assert shifts and len(shifts)==len(set(shifts)) and all(0<abs(i)<=67 for i in shifts)
        A.append(tuple(5*(abs(i)-1)+1+int(i<0) for i in shifts))
    assert len(A)==29346
    output.mkdir(parents=True,exist_ok=True)
    for start in range(0,len(A),1000):
        subset=A[start:start+1000]
        flag=list(range(470,470+len(subset)))
        extra=[(-f,lit) for f,row in zip(flag,subset) for lit in row]
        emit(output/f"{start//1000:03d}.cnf",flag[-1],odds+[flag]+extra)
    emit(output/"final.cnf",335,evens+[tuple(-lit for lit in a) for a in A])

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("assumption_rows",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    generate(a.assumption_rows,a.output)
