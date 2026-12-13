from itertools import combinations
from pathlib import Path
import argparse
def build(n,seed,target,domains=None,witnesses=None):
    F=[]
    X=lambda i,c: (i-1)*5+c+1
    allowed=[0]*n
    used=0
    for line in seed.read_text().splitlines():
        s=line.split()[-1] if n<66 else str(line)
        if n<66:
            assert len(s)==n
            for i,z in enumerate(s):allowed[i]|=int(z,16)
        else:
            assert len(s)==66 and set(s)==set('0123')
            for i,z in enumerate(s):allowed[i]|=1<<int(z)
        used+=1
    assert used>0 and all(x for x in allowed) and n in (63,64)
    for i in range(1,197):
        F.append([X(i,c) for c in range(5)])
        F.extend([-X(i,a),-X(i,b)] for a,b in combinations(range(5),2))
        if i<=n:
            F.extend([-X(i,c)] for c in range(5) if not (allowed[i-1]>>c)&1)
            F.extend([-X(i,c),*(X(j,c-1) for j in range(1,i))] for c in range(1,4))
    for i in range(1,197):
        for j in range(i+1,197-i):
            F.extend([-X(i,c),-X(j,c),-X(i+j,c)] for c in range(5))
    if n==64:
        F.append([X(65,4)])
    else:
        F.extend([X(i,4)] for i in range(64,129))
    assert len(F)==(50023 if n==64 else 50033)
    target.write_text(f'p cnf 980 {len(F)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in F),encoding='ascii')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('seed',type=Path)
    p.add_argument('target',type=Path)
    p.add_argument('--domains',type=Path)
    p.add_argument('--witnesses',type=Path)
    a=p.parse_args()
    build(a.n,a.seed,a.target,a.domains,a.witnesses)
