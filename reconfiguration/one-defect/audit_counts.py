"""Reconstruct exact independent-set inputs and check the frozen coordinates."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from sys import argv
import json
from quotient import (A,COL,D,E,N,ROOT,T,W,connected,defects,fibre)
from cert import refined,validate

def count_input(j,out):
    d={i:set(cs) for i,cs in D[j].items()}
    target=E[j][:3]
    movable={i for i,cs in d.items() if len(cs)>1}
    reduced=set()
    for t in T:
        if t==target:continue
        scope=tuple(i for i in t if i in movable)
        for c in set.intersection(*(d[i] for i in t)):
            assert len(scope)>1
            reduced.add((scope,c))
    bad=defaultdict(set)
    for t,c in reduced:
        for i in t:
            bad[i].add(c)
    defaults={i:min(d[i]-bad[i]) for i in movable if d[i]-bad[i]}
    exceptional=movable-defaults.keys()
    ids={(i,c):k for k,(i,c) in enumerate((i,c) for i in sorted(defaults)
                                        for c in sorted(d[i]-{defaults[i]}))}
    assert len(ids)<128
    base_pairs=set()
    for i in defaults:
        options=sorted(ids[i,c] for c in d[i] if c!=defaults[i])
        base_pairs.update(combinations(options,2))
    base_triples=set()
    mixed=[]
    pure=defaultdict(list)
    for t,c in sorted(reduced):
        sites=tuple(i for i in t if i in exceptional)
        z=tuple(sorted(ids[i,c] for i in t if i in defaults))
        if not sites:
            (base_pairs if len(z)==2 else base_triples).add(z)
            assert len(z) in (2,3)
        elif z:
            mixed.append((sites,z,c))
        else:
            for i in sites:
                pure[i].append((tuple(y for y in sites if y!=i),c))
    order=sorted(exceptional,key=lambda i:(len(d[i]),-len(pure[i]),i))
    K,P=fibre(j)
    assert set(K)<=exceptional
    case=Counter()
    w={}
    def visit(depth):
        if depth<len(order):
            x=order[depth]
            for c in sorted(d[x]):
                if any(v==c and all(w.get(i)==c for i in y) for y,v in pure[x]):continue
                w[x]=c
                visit(depth+1)
                del w[x]
            return
        forbidden=set()
        pairs=set()
        for a,z,c in mixed:
            if all(w[i]==c for i in a):
                assert len(z) in (1,2)
                if len(z)==1:forbidden.add(z[0])
                else:pairs.add(z)
        # Every completion of this outside assignment can be taken to
        # its default completion by legal moves. Kernel classification
        # consequently does not depend on the unassigned alternatives.
        tag=P[tuple(w[i] for i in K)]
        new=tuple(sorted(x for x in pairs-base_pairs if not forbidden.intersection(x)))
        case[tag,tuple(sorted(forbidden)),new]+=1
    visit(0)
    with out.open('w') as f:
        print(len(ids),len(base_pairs),len(base_triples),len(case),file=f)
        for edge in sorted(base_pairs)+sorted(base_triples):
            print(*edge,file=f)
        for (tag,forbidden,pairs),t in sorted(case.items(),key=lambda x:(x[0][1],x[0][2],x[0][0])):
            print(tag,t,len(forbidden),len(pairs),*forbidden,
                  *(i for z in pairs for i in z),file=f)

def frozen():
    validate()
    parts=[fibre(j) for j in range(len(E))]
    d=refined()
    target={j:(1 if j in (0,5,6) else 0) for j in range(len(E))}
    for j,(K,P) in enumerate(parts):
        if 18 in K:
            assert all(s[K.index(18)]==1 for s,g in P.items() if g==target[j])
        else:
            assert D[j][18]==(1,)
    # The third checked RUP proof bounds domains for protected words with
    # position 18 equal to 1. Every word of the target component is such a word.
    fixed={i for i in range(1,N+1) if all(q[i]==(W[i],) for q in d)}
    movable=set()
    for row in json.loads((ROOT/'data/movable-witnesses.json').read_text()):
        j=row['j']
        w=(-1,*map(int,row['w']))
        assert all(w[i]==W[i] for i in fixed|set(A))
        assert defects(w)==[E[j]]
        K,P=parts[j]
        assert P[tuple(w[i] for i in K)]==target[j]
        movable.update(i for i in range(1,N+1) if w[i]!=W[i])
    assert fixed.isdisjoint(movable) and len(fixed)==92 and len(movable)==116
    print('confirmed frozen',len(fixed),'movable',len(movable),sorted(fixed))

def totals(directory):
    from quotient import main as graph
    groups, target=graph()
    by_vertex={}
    for j in range(len(E)):
        line=(directory/f'count-{j}.log').read_text().splitlines()[-1].split()
        assert line[:2]==['TOT',str(j)]
        for k in range(3):
            by_vertex[j,k]=int(line[k+2])
    vertices={v for g in groups for v in g}
    assert all((x in vertices)==(v>0) for x,v in by_vertex.items())
    count=[sum(by_vertex[x] for x in g) for g in groups]
    assert count==[7900076005028858,1923534126318298,8207284438880]
    print('component counts',count,'total',sum(count),
          'Rowley',sum(by_vertex[v] for v in target))
    f={int(i):c for i,c in json.loads((ROOT.parent/'component.json').read_text())['frozen'].items()}
    assert len(f)==145 and set(A)<=f.keys() and all(W[i]==c for i,c in f.items())
    pairs={c:[(i,N-i) for i,ci in sorted(f.items()) if ci==c and i<N-i and f.get(N-i)==c]
           for c in COL}
    assert tuple(map(len,pairs.values()))==(2,8,5,1,4) and pairs[3]==[(12,196)]
    j=E.index((12,196,N,3))
    assert all(D[j][i]==(c,) for i,c in f.items())
    assert len([v for v in vertices if v[0]==j])==1 and (j,0) in target
    assert sum(by_vertex[j,k] for k in range(3))==6098963691356
    print('207-component words with exactly one possible at-most-one-conflict extension:',by_vertex[j,0])


def main():
    if argv[1]=='totals':
        totals(Path(argv[2]))
        return
    if argv[1]=='frozen':
        frozen()
        return
    folder=Path(argv[1])
    folder.mkdir(parents=True,exist_ok=True)
    for j in map(int,argv[2:] or list(range(12))):
        count_input(j,folder/f'count-{j}.in')

if __name__=='__main__':
    main()
