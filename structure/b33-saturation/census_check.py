"""Independent exhaustive maximal-class census on [207], without using a formula for pair blocking."""
from itertools import combinations
from collections import Counter
from pathlib import Path
B=set((6,10,14,18,36,40,41,44,45,48,49,53,56,60,61,64,65,68,69,72,73,155,156,159,160,163,164,167,168,172,175,183,184,187,188))
W=set(range(1,208))
D=B|{2,52,57,171,176,179,180}
triples=[(i,j,i+j) for i in range(1,104) for j in range(i+1,208-i)]
assert len(triples)==10609
def choices(k):
    # Bit z in m[i] says the i-th point is selected by subset z.
    full=(1<<(1<<k))-1
    M=[]
    for i in range(k):
        p=((1<<(1<<i))-1)<<(1<<i)
        for j in range(i+1,k):p|=p<<(1<<j)
        M.append(p)
    return full,M
def compute():
    sets=set();n=0;counts=Counter();pre={}
    for h in combinations(sorted(B),2):
        A=B-set(h)
        bad={z for t in triples if sum(i in A for i in t)==2 for z in t if z not in A}
        assert A.isdisjoint(bad)
        T=sorted(W-A-bad);r=len(T)
        n+=1<<r;counts[r]+=1
        if r not in pre:pre[r]=choices(r)
        full,M=pre[r]
        d={x:i for i,x in enumerate(T)}
        legal=full
        for t in triples:
            if any(x in bad for x in t):continue
            short=[d[x] for x in t if x not in A]
            assert len(short)>=2
            edge=M[short[0]] & M[short[1]]
            if len(short)==3:edge &= M[short[2]]
            legal &= ~edge
        maximal=legal
        for i in range(r):
            # subset z with bit i currently zero and legal immediate successor is not maximal.
            maximal &= ~( (legal & M[i]) >> (1<<i) )
        while maximal:
            z=(maximal&-maximal).bit_length()-1
            S=A|{x for i,x in enumerate(T) if z>>i&1}
            assert not any(all(x in S for x in t) for t in triples)
            assert {z for t in triples if sum(x in S for x in t)==2 for z in t if z not in S}==W-S
            sets.add(frozenset(S));maximal &= maximal-1
    print('tested',n,'per-size',dict(sorted(counts.items())))
    assert n==8075776
    return sets
def check():
 S=compute()
 print('maximal',len(S),'dropouts',dict(sorted(Counter(len(B-s) for s in S).items())))
 assert len(S)==136 and D in S
 assert all(any(208-x in s and 2*x!=208 for x in s) for s in S)
 def read(name):
    rows=Path(name+'.in').read_text().strip().splitlines()
    assert int(rows[0])==len(rows)-1
    fam=[]
    for row in rows[1:]:
        r,*L=map(int,row.split())
        assert len(L)==r and L==sorted(set(L))
        fam.append(frozenset(L))
    assert len(set(fam))==len(fam)
    return set(fam)
 assert read('except')==S-{frozenset(D)}
 assert read('all')==S
 V0=W-set().union(*S)
 print('mandatory 207',len(V0),'common fifth class',sorted(set.intersection(*(set(s) for s in S))))
 assert len(V0)==142
 X=(W-D)-{37,76,77,80,151,152,191,192,206}
 Q={s for s in S if s&X}
 assert Q==read('halo') and len(Q)==72
 print('post-Halo',len(Q),'distinct missing pairs',len({tuple(sorted(B-s)) for s in Q}))
 assert len({tuple(sorted(B-s)) for s in Q})==39
 print('MAXIMAL_33_CHECK_OK')
if __name__=='__main__':check()
