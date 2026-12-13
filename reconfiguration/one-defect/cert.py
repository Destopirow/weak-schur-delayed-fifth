"""Deterministic pure-Python DIMACS construction for the supplied RUP proofs."""
from itertools import combinations
from pathlib import Path
import argparse
import json

ROOT=Path(__file__).resolve().parent
N=208
COL=tuple(range(5))
T=tuple((x,y,x+y) for x in range(1,N) for y in range(x+1,N+1-x))
doc=json.loads((ROOT/'data/defect-domain.json').read_text())
A=tuple(doc['anchors'])
E=tuple(map(tuple,doc['conflicts']))
D=[{int(i):tuple(cs) for i,cs in q['domains'].items()}
   for q in json.loads((ROOT/'data/fibres.json').read_text())]
R=tuple(map(int,''.join((ROOT.parent/'data/rowley-207.txt').read_text().split())))
W=(-1,*R,3)
def vicenzi():
    q=[-1]*N
    for c,part in enumerate(json.loads((ROOT.parent/'data/vicenzi-207.json').read_text())['partition']):
        for i in part:
            assert 1<=i<N and q[i]==-1
            q[i]=c
    assert all(c in COL for c in q[1:])
    return (*q,3)
def defects(word):
    assert len(word)==N+1 and all(c in COL for c in word[1:])
    return [(a,b,c,word[a]) for a,b,c in T if word[a]==word[b]==word[c]]
def validate():
    assert len(W)==N+1 and len(A)==len(set(A))==77
    assert set(A)<=set(range(1,N+1))
    assert len(E)==len(set(E))==len(D)==12
    assert all(t[:3] in T and t[3] in COL for t in E)
    assert all(set(q)==set(range(1,N+1)) and all(cs and set(cs)<=set(COL) for cs in q.values()) for q in D)
    assert all(all(D[j][i]==(W[i],) for i in A) and
               all(D[j][i]==(e[3],) for i in e[:3]) for j,e in enumerate(E))
    for word in (W,):
        assert all(word[i]==W[i] for i in A)
        assert defects(word)==[(12,196,208,3)]
def refined():
    rows=[{int(i):tuple(cs) for i,cs in q['domains'].items()}
          for q in json.loads((ROOT/'data/main-domains.json').read_text())]
    assert len(rows)==len(D)
    for j,d in enumerate(rows):
        assert d.keys()==D[j].keys()
        assert all(d[i] and set(d[i])<=set(cs) for i,cs in D[j].items())
        assert all(d[i]==(W[i],) for i in (*A,18))
        assert all(d[i]==(E[j][3],) for i in E[j][:3])
    return rows

def compact(mode, anchors=A, domains=D):
    f=[]
    m=5*N
    def v(x,c):return 5*(x-1)+c+1
    for i in range(1,N+1):
        f.append([v(i,c) for c in COL])
        f.extend([-v(i,c),-v(i,d)] for c,d in combinations(COL,2))
    for j,t in enumerate(T,1):
        a=m+j;p=a+len(T)
        f.extend([-v(i,c) for i in t]+[a] for c in COL)
        f.append([-a,p])
        if j>1:
            f.extend([[1-p,p],[1-p,-a]])
    if mode=='escape':
        f.append([-v(i,W[i]) for i in anchors])
        f.extend([v(i,W[i]),v(j,W[j])] for i,j in combinations(anchors,2))
    else:
        f.extend([v(i,W[i])] for i in anchors)
        for e,q in zip(E,domains):
            f.append([-v(i,e[3]) for i in e[:3]]+
                     [v(i,c) for i in range(1,N+1) for c in COL if c not in q[i]])
    return f, m+2*len(T)
def independent(mode):
    def v(i,c):return c*N+i
    f=[]
    m=5*N
    for i in range(1,N+1):
        f.append([v(i,c) for c in COL])
        f.extend([-v(i,c),-v(i,d)] for c,d in combinations(COL,2))
    if mode=='escape':
        from pysat.card import CardEnc,EncType
        f.extend([-v(i,c) for i in t]+[m+j] for j,t in enumerate(T,1) for c in COL)
        # Use the independent PySAT cardinality encoder, not the hand sequential counter.
        q=CardEnc.atmost(list(range(m+1,m+1+len(T))),1,m+len(T),encoding=EncType.seqcounter)
        f.extend(q.clauses)
        a=CardEnc.equals([-v(i,W[i]) for i in A],1,q.nv,encoding=EncType.seqcounter)
        f.extend(a.clauses)
        return f,a.nv
    assert mode=='zero'
    f.extend([-v(i,c) for i in t] for t in T for c in COL)
    f.extend([v(i,W[i])] for i in A)
    return f,m

def emit(f,n,p):
    with p.open('w') as out:
        print('p cnf',n,len(f),file=out)
        for c in f:
            print(*c,0,file=out)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('escape','fibre','main','independent-escape','independent-zero'))
    p.add_argument('out',type=Path)
    a=p.parse_args()
    validate()
    if a.mode=='main':
        f,n=compact('fibre',(*A,18),refined())
    else:
        f,n=independent(a.mode[12:]) if a.mode.startswith('independent-') else compact(a.mode)
    emit(f,n,a.out)
if __name__=='__main__':
    main()
