#!/usr/bin/env python3
"""Generate the two tests of the proposed extremal pattern at length 104."""
import argparse
from pathlib import Path
from prefix import clauses

def write(output):
    C=list(clauses(104,52))
    E=[5*23+1,5*50+2]
    E += [-(5*(i-1)+1) for i in range(1,24)]
    E += [-(5*(i-1)+2) for i in range(1,53) if i!=51]
    O=[313]+[(260+i)*(1 if i in list(range(2,27))+[51,52] else -1) for i in range(2,53)]
    S=next(i for i,c in enumerate(C) if min(abs(x) for x in c)>260)
    for k,F in (('A',C[:S]+[tuple(-x for x in E)]+C[S:]),
                ('B',C+[(x,) for x in E]+[tuple(-x for x in O)])):
        p=output/f'template-104-{k}.cnf'
        p.write_text(f'p cnf 364 {len(F)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in F),encoding='ascii')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    write(p.parse_args().output)
