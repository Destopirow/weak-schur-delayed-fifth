"""Endpoint contradiction at N=650. This uses only the proven necessary
edge-count inequalities, and independently builds them directly."""
import argparse
from itertools import combinations, permutations
from pathlib import Path
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def make(n=650,L=7):
    first=range(1,2*L+1)
    last=range(n-L+1,n+1)
    places=tuple(first)+tuple(last)
    place_set=set(places)
    colors=range(5)
    pool=IDPool()
    var={}
    for x in places:
        for c in colors:var[x,c]=pool.id((x,c))
    F=[]
    for x in places:
        F.append([var[x,c] for c in colors])
        for c,d in combinations(colors,2):F.append([-var[x,c],-var[x,d]])
    # Only one symmetry assumption, by permuting the five labels.
    F.append([var[1,0]])
    for x,y in combinations(places,2):
        if x+y in place_set:
            F.extend([-var[x,c],-var[y,c],-var[x+y,c]] for c in colors)
    def atleast(q,terms,k):
        guard=[-v for v in set(q)]
        if len(terms)<k:
            F.append(guard);return
        seq=CardEnc.atleast(terms,bound=k,vpool=pool,encoding=EncType.seqcounter)
        F.extend(guard+u for u in seq.clauses)
    def pair(x,d,u,r):
        assert x in place_set and x+d in place_set
        t=pool.id(('pair',x,d,u,r))
        a,b=var[x,u],var[x+d,r]
        F.extend([[-t,a],[-t,b],[t,-a,-b]])
        return t
    def count_bad_edge_points(d,side,col):
        interval=range(n-d+1,n+1) if side=='tail' else range(1,d+1)
        return [var[2*d,col]] + [var[i,col] for i in interval]
    info={'pairs_considered':0,'boundary_groups':0}
    for d in range(1,L+1):
        for c in colors:
            for side in ('head','tail'):
                atleast([var[d,c]],count_bad_edge_points(d,side,c),2)
                info['boundary_groups']+=1
        # t=x+h is the prospective third positioned color.
        for h in range(d-L,L+1):
            if h in (0,d):continue
            xleft=h if h>0 else -2*h
            yright=(h-d) if h>d else (2*(d-h))
            xright=yright-d
            extr=[x for x in range(1,n-d+1) if x+h<1 or x+h>n]
            # Count the union, so a possible duplicated cap is counted only once.
            candidate=sorted(set(extr+[x for x in (xleft,xright) if 1<=x<=n-d]))
            for u,r in permutations(colors,2):
                for c in (u,r):
                    q=[var[d,c],var[abs(h),u],var[abs(h-d),r]]
                    side='tail' if c==u else 'head'
                    terms=count_bad_edge_points(d,side,c)+[pair(x,d,u,r) for x in candidate]
                    atleast(q,terms,4)
                    info['pairs_considered']+=1
    return F,pool.top,info

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=Path('edge-649.cnf'))
    opt=ap.parse_args()
    F,nv,info=make()
    print(nv,len(F),info,flush=True)
    with opt.out.open('w') as h:
        print('p cnf',nv,len(F),file=h)
        for c in F:print(*c,0,file=h)
if __name__=='__main__':main()
