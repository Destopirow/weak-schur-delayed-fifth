"""Reconstruct and independently check the five two-wing Boolean proofs."""
from pathlib import Path
from runpy import run_path
base=run_path(str(Path(__file__).with_name('verify-mirror62.py')))
rows,union,z3cnf,replay_z3,dimhash,cuts,combinations=(base[p] for p in
    ('rows','union','z3cnf','replay_z3','dimhash','cuts','combinations'))
def wing(m,G=None,j0=-62,j1=61,left=-6,right=6):
    T=list(range(j0,left+1))+list(range(right,j1+1))
    F=[]
    def w(i,c):return 4*i-3+c
    for i in range(1,m+len(T)+1):
        Z=[w(i,c)for c in range(4)]
        F.append(Z)
        for a,b in combinations(Z,2):F.append([-a,-b])
    for i in range(1,m+1):
        for c in range(4):
            if c:F.append([-w(i,c)]+[w(j,c-1)for j in range(1,i)])
            if G and not G[4*i]>>c&1:F.append([-w(i,c)])
    for c in range(4):
        for i,j in combinations(range(1,m+1),2):
            if i+j<=m:F.append([-w(i,c),-w(j,c),-w(i+j,c)])
        for i,j in combinations(range(len(T)),2):
            d=T[j]-T[i]
            if d<=m:F.append([-w(m+i+1,c),-w(m+j+1,c),-w(d,c)])
    return 4*(m+len(T)),F
def boxwing(m,ids=None,miss=None):
    G=rows(m)
    if ids is None:ids=range(len(G))
    G=[G[j]for j in ids]
    n,F=wing(m,union(G),-62,60,-10,1)
    if len(G)>1:
        F.append([n+i+1 for i in range(len(G))])
        for j,g in enumerate(G):
            for i in range(1,m+1):
                for k in range(4):
                    if not (g[4*i]>>k)&1:F.append([-n-j-1,-4*i+3-k])
        n+=len(G)
    return n,F

EXPECTED=[tuple(v) for v in [[709,24791,"3c868e19668a3178eafb2aeb300f0095c4591635538d8b9270a0a6db3c709968"],[708,24367,"dc742f11852fcdfbc7abd8cac36fe38eb6be74bd47e6275cf3e15b9d2ee04c70"],[707,24131,"c2ad9f6cfa4c60224ca6fbfb239fafb54b4e0a4722d3ef3c8c502b5cdfe4ddc1"],[711,24855,"c18955a7297f54a39a14f30aa8291aa5cfcb83855c1053ed1429a8ef463319ef"],[716,26096,"5ef20ed27943472a697519476c059c7078118e85aed08d797c3eb6b19f1d050b"]]]
def validated(j):
    if not __debug__: raise RuntimeError('Assertions required')
    assert 0<=j<5
    assert len(rows(62))==51
    n,F=boxwing(62,range(cuts[j],cuts[j+1]))
    assert (n,len(F),dimhash(n,F))==EXPECTED[j]
    return n,F

if __name__=='__main__':
    import argparse,sys
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('branch',type=int,choices=range(5))
    p.add_argument('--timeout-ms',type=int,default=5000)
    m=p.add_mutually_exclusive_group()
    m.add_argument('--proof',type=Path)
    m.add_argument('--dimacs',action='store_true')
    args=p.parse_args()
    n,F=validated(args.branch)
    if args.dimacs:
        sys.stdout.write(f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,row))+' 0\n' for row in F))
    else:
        trace=args.proof.read_text(encoding='ascii') if args.proof else z3cnf(n,F,timeout=args.timeout_ms)
        print('branch',args.branch,'input',EXPECTED[args.branch],'proof check',replay_z3(trace,F))
