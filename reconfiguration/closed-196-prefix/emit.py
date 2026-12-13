from itertools import combinations
from pathlib import Path
import argparse
def build(n,seed,target,domains=None,witnesses=None):
    F=[]
    X=lambda i,c: (i-1)*5+c+1
    allowed=[0]*n
    used=0
    for line in seed.read_text().splitlines():
        s=line.split()[-1] if n==65 else str(line)
        if n==65:
            assert len(s)==65
            for i,z in enumerate(s):allowed[i]|=int(z,16)
        else:
            assert len(s)==66 and set(s)==set('0123')
            for i,z in enumerate(s):allowed[i]|=1<<int(z)
        used+=1
    assert used==(7 if n==65 else 29931)
    for i in range(1,197):
        F.append([X(i,c) for c in range(5)])
        F.extend([-X(i,a),-X(i,b)] for a,b in combinations(range(5),2))
        if i<=n:
            F.extend([-X(i,c)] for c in range(5) if not (allowed[i-1]>>c)&1)
            F.extend([-X(i,c),*(X(j,c-1) for j in range(1,i))] for c in range(1,4))
    for i in range(1,197):
        for j in range(i+1,197-i):
            F.extend([-X(i,c),-X(j,c),-X(i+j,c)] for c in range(5))
    F += [[X(66,4)]] if n==65 else [[-X(136,4) if j==136 else X(j,4) for j in range(135,197)]]
    if domains is not None:
        assert n==66 and witnesses is not None
        D=[set(z) for z in domains.read_text().splitlines()]
        assert len(D)==196 and all(d and d<=set('01234') for d in D)
        rows=witnesses.read_text().splitlines()
        assert len(rows)==83
        seen=[set() for d in D]
        for w in rows:
            assert len(w)==196 and ''.join(dict.fromkeys(w[:66]))=='0123'
            for i,c in enumerate(w):
                assert c in D[i]
                seen[i].add(c)
            assert all(not(w[i-1]==w[j-1]==w[i+j-1])
                       for i,j in combinations(range(1,197),2) if i+j<=196)
        assert seen==D
        F[-1]=[X(i,int(c)) for i,d in enumerate(D,1) for c in '01234' if c not in d]
        print('EXACT_PALETTE_WITNESSES',len(rows))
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
