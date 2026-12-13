"""Emit the exact window-recognition CNF for the archived proof.
No optional packages or input from either discovery solver are required.
"""
from itertools import combinations
from pathlib import Path
import argparse
import json

N = 207
C = tuple(range(5))


def clauses(m, w, component):
    f, next_var = [], 5*N
    def lit(x, c):
        return 5*(x-1)+c+1

    anchors = {int(i): c for i, c in component['frozen'].items()}
    d = {int(i): tuple(v) for i,v in component['movable'].items()}
    assert len(anchors)==145 and len(d)==62
    assert not d.keys() & anchors.keys()
    d.update({i:(c,) for i,c in anchors.items()})
    assert set(d)==set(range(1,N+1))
    assert all(row and tuple(sorted(set(row)))==row and set(row)<=set(C) for row in d.values())
    for z in range(1, N+1):
        f.append([lit(z,c) for c in C])
        f.extend([-lit(z,c),-lit(z,e)] for c,e in combinations(C,2))
        for x in range(1,(z+1)//2):
            f.extend([-lit(x,c),-lit(z-x,c),-lit(z,c)] for c in C)

    boxes = [set() for _ in range(m)]
    for i in range(1,N-w+2):
        boxes[i%m].add(tuple(d[j] for j in range(i,i+w)))
    for i in range(1,N-w+2):
        alternatives=[]
        support=[[] for _ in range(5*w)]
        for box in sorted(boxes[i%m]):
            next_var+=1
            alternatives.append(next_var)
            for j,row in enumerate(box):
                f.append([-next_var]+[lit(i+j,c) for c in row])
                for c in row:
                    support[5*j+c].append(next_var)
        f.append(alternatives)
        for j in range(w):
            for c in C:
                f.append([-lit(i+j,c)]+support[5*j+c])
    f.append([-lit(i,anchors[i]) for i in sorted(anchors)])
    return f,next_var


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mod',type=int)
    p.add_argument('width',type=int)
    p.add_argument('out',type=Path)
    p.add_argument('--component',type=Path,default=Path(__file__).resolve().parents[1]/'component.json')
    a=p.parse_args()
    assert a.mod>0 and 2<=a.width<=N
    f,v=clauses(a.mod,a.width,json.loads(a.component.read_text()))
    with a.out.open('w') as out:
        print('p cnf',v,len(f),file=out)
        for row in f:
            print(*row,0,file=out)
