"""Independent exhaustive projective-line verification from path templates."""
from check_pure_geometries import SHAPES,SCALE,check
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from sys import argv
from math import lcm

def scale(v,k):return tuple(k*x for x in v)
def div(v,k):
    assert all(x%k==0 for x in v)
    return tuple(x//k for x in v)
def add(v,w):return tuple(a+b for a,b in zip(v,w))
def sub(v,w):return add(v,scale(w,-1))
def norm(v):return max(v,scale(v,-1))
def flat(p):
    a,b=p
    return None if not b else -F(a,b)

def independent(W):
    pts=sorted(W)
    slot={p:i for i,p in enumerate(pts)}
    hs=set()
    for a,b in combinations(range(30),2):
        c=slot.get(sub(scale(pts[b],2),pts[a]))
        if c is not None:
            assert a<b<c
            hs.add((a,b,c))
    # An optional finder may supply vertices, never a negative conclusion
    # or progression constraints. The verifier checks its proposed subset.
    try:
        from indep30 import find
    except ModuleNotFoundError:
        find=None
    if find:
        chosen=find(sorted(hs),limit=10000)
        if len(chosen)==17:
            assert len(set(chosen))==17 and all(0<=i<30 for i in chosen)
            assert not any(set(h)<=set(chosen) for h in hs)
            return [pts[i] for i in chosen]
    eq=[sum(1<<i for i in h) for h in hs]
    seen=set()
    def dec(mask,budget):
        if mask in seen or len(seen)>2000:return None
        seen.add(mask)
        active=[h for h in eq if h&mask==0]
        if not active:return [p for i,p in enumerate(pts) if not (mask>>i)&1][:17]
        if budget<=0:return None
        disjoint=used=0
        for h in active:
            if not h&used:
                used|=h;disjoint+=1
        if disjoint>budget:return None
        freq=Counter(i for h in active for i in range(30) if (h>>i)&1)
        edge=max(active,key=lambda h:sum(freq[i] for i in range(30) if (h>>i)&1))
        for i in sorted((i for i in range(30) if (edge>>i)&1),key=freq.get,reverse=True):
            got=dec(mask|(1<<i),budget-1)
            if got:return got
        return None
    removed=set()
    for _ in range(13):
        active=[h for h in hs if not removed.intersection(h)]
        if not active:return [p for i,p in enumerate(pts) if i not in removed][:17]
        cnt=Counter(i for h in active for i in h)
        removed.add(max(cnt,key=cnt.get))
    if not any(not removed.intersection(h) for h in hs):
        return [p for i,p in enumerate(pts) if i not in removed]
    return dec(0,13)

def direct_left(X,d,pairs,r,left,right):
    """Use only assigned left weak-sum triples, not the full formal CSP."""
    other1=[scale(d,k) for k in SHAPES[r][1]]
    other2=[scale(d,k) for k in SHAPES[r][2]]
    P=sorted(pairs)
    roots=set()
    for U in combinations(range(10),5):
        groups=[set(X),set(other1),set(other2)]
        U=set(U)
        for j,pair in enumerate(P):
            groups[1 if j in U else 2].update(pair)
        if any(a&b for a,b in combinations(groups,2)):
            continue
        found=next(((a,b) for data in groups for a,b in combinations(sorted(data),2)
                    if add(a,b) in data),None)
        if found is None:return None
        t=flat(sub(*found))
        if t is not None and left<t<right:roots.add(t)
    return roots

def path(site,D,a,side):
    # Site is in its physical coordinate from the left.
    yield site
    for _ in range(a):
        site=scale(site,2) if side==0 else sub(scale(site,2),D)
        yield site
        side^=1

def parameters(eqs,dimensions=4):
    rows=[list(map(F,r)) for r in eqs]
    pivots=[]
    for j in range(dimensions):
        r=len(pivots)
        cand=next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if cand is None:continue
        rows[r],rows[cand]=rows[cand],rows[r]
        rows[r]=[x/rows[r][j] for x in rows[r]]
        for i in range(len(rows)):
            if i!=r:rows[i]=list(sub(rows[i],scale(rows[r],rows[i][j])))
        pivots.append(j)
    if any(row[dimensions] and not any(row[:dimensions]) for row in rows):return
    free=[i for i in range(dimensions) if i not in pivots]
    assert len(free)==1,(pivots,eqs)
    k=free[0]
    forms=[(F(0),F(1)) if i==k else (F(0),F(0)) for i in range(dimensions)]+[(F(1),F(0))]
    for i,row in zip(pivots,rows):
        forms[i]=-row[dimensions],-row[k]
    return forms

def sites(r,s,mode,unused,edges,forms):
    x,d,y,e,D=forms
    Z=scale(D,0)
    X=[add(x,scale(d,j)) for j in SHAPES[r][0]]
    Y=[sub(D,add(y,scale(e,j))) for j in SHAPES[s][0]]
    P=X+Y+[Z,D]
    W={Z,D}
    partners=set()
    if not mode:
        W.add(div(D,2))
        partners.add((div(D,2),D))
    if unused:
        A,B=div(D,3),scale(div(D,3),2)
        W.update((A,B))
        partners.add((A,B))
    def side(i):return 0 if i<9 or i==18 else 1
    for i,j,a,b in edges:
        one=list(path(P[i],D,a,1-side(i)))
        two=list(path(P[j],D,b,1-side(j)))
        assert one[-1]==two[-1]
        for k,arm in ((i,one),(j,two)):
            neighbors=list(zip(arm,arm[1:]))
            partners.update(neighbors[(side(k)^1)::2])
            W.update(arm)
    return W,X,partners

def candidate(line,stats):
    _,r,s,mode,unused,rank,*tail=line.split()
    r,s,mode,unused,rank=map(int,(r,s,mode,unused,rank))
    assert rank==3
    edges=list(zip(*([iter(map(int,tail))]*4)))
    unit=[tuple(F(i==j) for j in range(5)) for i in range(5)]
    x,d,y,e,D=unit
    Z=scale(D,0)
    X=[add(x,scale(d,j)) for j in SHAPES[r][0]]
    Y=[sub(D,add(y,scale(e,j))) for j in SHAPES[s][0]]
    P=X+Y+[Z,D]
    rows=[sub(X[-1],D)]*(mode&1!=0)+[Y[-1]]*(mode&2!=0)
    def side(i):return 0 if i<9 or i==18 else 1
    for i,j,a,b in edges:
        p=list(path(P[i],D,a,side(i)^1))[-1]
        q=list(path(P[j],D,b,side(j)^1))[-1]
        rows.append(sub(p,q))
    V=parameters(rows)
    assert V
    g=6*lcm(*(a.denominator for w in V for a in w))
    V=[tuple(int(g*a) for a in w) for w in V]
    W,X,pairs=sites(r,s,mode,unused,edges,V)
    assert len(W)<=30
    if len(W)<30:return
    stats['distinct']+=1
    x,d,y,e,D=V;Z=scale(D,0)
    left,right=F(0),F(1)
    for a,b in [x,d,y,e]+list(W-{Z})+[sub(D,v) for v in W-{D}]:
        if b>0:left=max(left,F(-a,b))
        elif b<0:right=min(right,F(-a,b))
        elif a<=0:return
    if left>=right:return
    stats['positive']+=1
    assert len(pairs)==10
    assert {z for p in pairs for z in p}==W-set(X)-{Z}
    owner={b:a for a,b in pairs}
    differences={norm(sub(a,b)) for a,b in combinations(W,2)}
    owner={norm(b):norm(a) for b,a in owner.items()}
    classes={u:owner.get(u,u) for u in differences}
    assert all(a in differences for a in classes.values())
    domains={a:7 for a in classes.values()}
    half=set(owner.values())
    assert len(half)==10
    for a in half:domains[a]&=6
    for values,b in ((X,1),([scale(d,k) for k in SHAPES[r][1]],2),([scale(d,k) for k in SHAPES[r][2]],4)):
        for p in values:domains[classes[norm(p)]]&=b
    if 0 in domains.values():return
    # Choose one concrete weak triple for each quotient constraint. A search
    # conflict can only fail at equality of two of its three distinct labels.
    clauses={}
    roots=set()
    def record(triple):
        for a,b in combinations(triple,2):
            for p in (sub(a,b),add(a,b)):
                t=flat(p)
                if t is not None and left<t<right:roots.add(t)
    def dfs(D):
        stats['generic_nodes']+=1
        while True:
            change=False
            for b in (2,4):
                one=sum(D[a]==b for a in half)
                free=[a for a in half if D[a]==6]
                if not one<=5<=one+len(free):return
                if free and (one==5 or one+len(free)==5):
                    for a in free:D[a]=(6^b) if one==5 else b
                    change=True
            for clause,triple in clauses.items():
                mixed=7
                for a in clause:mixed&=D[a]
                for b in (1,2,4):
                    if not mixed&b:continue
                    maybe=[a for a in clause if D[a]!=b]
                    if len(maybe)>1:continue
                    record(triple)
                    if not maybe:return
                    D[maybe[0]]^=b
                    change=True
            if not change:break
        todo=[a for a,v in D.items() if v.bit_count()>1]
        assert todo,("generic colouring",line)
        adj=Counter(a for c in clauses for a in c)
        a=min(todo,key=lambda a:(D[a].bit_count(),-adj[a],a))
        for b in (1,2,4):
            if D[a]&b:
                new=D.copy()
                new[a]=b
                dfs(new)
    forced=direct_left(X,d,pairs,r,left,right)
    witness=independent(W) if forced is None else None
    if forced is not None:
        stats['direct_families']+=1
        roots.update(forced)
    elif witness:
        assert len(witness)==17
        stats['apfree_families']+=1
        for triple in combinations(witness,3):
            for i in range(3):
                test=sub(scale(triple[i],2),add(triple[(i+1)%3],triple[(i+2)%3]))
                assert any(test)
                t=flat(test)
                if t is not None and left<t<right:roots.add(t)
    else:
        print("formal CSP fallback",line[:100],flush=True)
        for p,q in combinations(sorted(differences),2):
            a,b=classes[p],classes[q]
            for z in (norm(add(p,q)),norm(sub(p,q))):
                if z not in classes or z in (p,q):continue
                c=classes[z]
                if not domains[a]&domains[b]&domains[c]:continue
                clauses.setdefault(tuple(sorted({a,b,c})),(p,q,z))
        dfs(domains)
    stats['candidate_roots']+=len(roots)
    for t in sorted(roots):
        vals=lambda v: v[0]+v[1]*t
        P=sorted({vals(v) for v in W})
        if len(P)!=30:continue
        assert P[0]==0 and P[-1]==vals(D)
        g=lcm(*(v.denominator for v in P+[vals(x),vals(d)]))
        P=[int(v*g)*SCALE for v in P]
        stats['numeric']+=1
        if independent({(j,) for j in P}) is not None:
            stats['numeric_apfree']+=1
            continue
        stats['numeric_nodes']+=check(r,int(vals(x)*g),int(vals(d)*g),[P[0],P[-1],*P[1:-1]])

if __name__=='__main__':
    for fn in argv[1:]:
        stats=Counter()
        for j,line in enumerate(Path(fn).read_text().splitlines(),1):
            candidate(line,stats)
            if j%100==0:print(fn,j,dict(stats),flush=True)
        print(fn,j,dict(stats),flush=True)
