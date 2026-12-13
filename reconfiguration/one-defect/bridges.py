"""Check the two-conflict bridges and independent Hamming lower bounds."""
from itertools import combinations
from quotient import ROOT, E, D, N, A, W, defects, fibre, main
import json

def main_bridges():
    groups,target=main()
    parts=[fibre(j) for j in range(len(E))]
    labels={v:i for i,g in enumerate(groups) for v in g}
    assert set(groups[1])==set(target)
    def which(u):
        e=defects(u)
        assert len(e)==1
        j=E.index(e[0])
        k,p=parts[j]
        return labels[j,p[tuple(u[i] for i in k)]]
    lengths={}
    for b in json.loads((ROOT/'data/bridges.json').read_text()):
        path=[(-1,*map(int,u)) for u in b['path']]
        for a in path:
            assert all(a[i]==W[i] for i in A) and len(defects(a))<=2
        assert all(sum(x!=y for x,y in zip(u,v))==1 for u,v in zip(path,path[1:]))
        ends=tuple(sorted((which(path[0]),which(path[-1]))))
        assert ends[0]!=ends[1]
        lengths[ends]=min(lengths.get(ends,N),len(path)-1)
    assert lengths=={(0,1):2,(0,2):2,(1,2):4}

    # Every original word in a kernel class lies in the corresponding box
    # with its kernel coordinates pinned. Count forced disagreements between
    # any two such boxes, even allowing assignments that violate extra triples.
    def box(j,group):
        k,p=parts[j]
        base=tuple(sum(1<<c for c in D[j][x]) for x in range(1,N+1))
        for s,r in p.items():
            if r!=group:continue
            row=list(base)
            for i,c in zip(k,s):
                row[i-1]=1<<c
            yield tuple(row)
    small=[y for j,r in groups[2] for y in box(j,r)]
    lower=[]
    for j,r in sorted(groups[1]):
        d=min(sum(not(a&b) for a,b in zip(u,v)) for u in box(j,r) for v in small)
        lower.append(d)
    assert min(lower)==4
    print('Shortest bridges at conflict budget 2:',lengths)
    print('Hamming lower bounds by Rowley fiber versus the small component:',lower)

if __name__=='__main__':
    main_bridges()
