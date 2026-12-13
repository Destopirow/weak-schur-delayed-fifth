"""Independent verification of the thirty-point end cases of the singleton proof."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,permutations
from math import lcm
import sys

E=(tuple(range(9,19)),(9,10,12,13,14,15,16,17,18,20))
scale=3<<30
def palettes(k):
    a={1,2,4,8}|({11} if k else set())
    b={3,5,6,7}
    t=E[k]
    d={y-x for x,y in combinations(t,2)}
    return [set(t)|d-a-b,a,b]

def complete(row):
    tag,u,v,*S=row
    assert len(S)==len(set(S))==30 and min(S)==0 and max(S)==S[1]
    a,b=divmod(tag,10)
    assert tag in (11,12,21,22) and u>0 and v>0
    left,right=u*scale,v*scale
    assert all(x*left in S for x in E[a-1])
    assert all(S[1]-x*right in S for x in E[b-1])
    Y=sorted(S)
    D=sorted({y-x for x,y in combinations(Y,2)})
    look={d:i for i,d in enumerate(D)}
    adj=[[] for d in D]
    for x,y in combinations(D,2):
        z=x+y
        if z in look:
            i,j,k=look[x],look[y],look[z]
            adj[i].append((j,k));adj[j].append((i,k));adj[k].append((i,j))
    calls=0
    def check(c, todo):
        nonlocal calls
        calls+=1
        p=0
        while p<len(todo):
            i=todo[p];p+=1
            d=c[i]
            for j,k in adj[i]:
                if c[j]==d and c[k]&d:
                    c[k]&=~d
                    if c[k]==0:return False
                    if c[k].bit_count()==1:todo.append(k)
                elif c[k]==d and c[j]&d:
                    c[j]&=~d
                    if c[j]==0:return False
                    if c[j].bit_count()==1:todo.append(j)
        choices=[u for u,m in enumerate(c) if m.bit_count()>1]
        if not choices:return True
        i=min(choices,key=lambda j:(c[j].bit_count(),-len(adj[j]),j))
        for colour in (1,2,4):
            if c[i]&colour:
                d=c[:];d[i]=colour
                if check(d,[i]):return True
        return False
    for order in permutations(range(3)):
        g=[7]*len(D)
        for c,group in enumerate(palettes(a-1)):
            for x in group:g[look[x*left]]&=1<<c
        for c,group in zip(order,palettes(b-1)):
            for x in group:g[look[x*right]]&=1<<c
        if 0 not in g:
            assert not check(g,[i for i,e in enumerate(g) if e.bit_count()==1])
    return calls

def AP(X,idx=None):
    if idx is None:idx=range(len(X))
    idx=list(idx)
    index={(a*2,b*2):i for i in idx for a,b in [X[i]]}
    edges=set()
    for i,j in combinations(idx,2):
        a,b=X[i];c,d=X[j]
        k=index.get((a+c,b+d))
        if k is not None:
            assert i!=k and j!=k
            edges.add(tuple(sorted((i,j,k))))
    return edges

def independent(edges):
    remaining=set(range(30))
    H=set(edges)
    while H and len(remaining)>17:
        i=Counter(k for t in H for k in t).most_common(1)[0][0]
        remaining.remove(i)
        H={s for s in H if i not in s}
    if not H:return sorted(remaining)[:17]
    def rec(H,remaining):
        if not H:return sorted(remaining)[:17]
        if len(remaining)==17:return []
        counts=Counter(i for e in H for i in e)
        pick=max(H,key=lambda e:sum(counts[i] for i in e))
        for i in sorted(pick,key=counts.get,reverse=True):
            s=rec({e for e in H if i not in e},remaining-{i})
            if s:return s
        return []
    return rec(set(edges),set(range(30)))

def arm(n, phase):
    a,b=Q(0),Q(1)
    for i in range(n):
        a,b=(a+phase)/2,b/2
        yield a,b
        phase^=1

def partial(row):
    n,*X=row
    assert n==len(X)==len(set(X)) and n==13 and min(X)==0 and max(X)==X[1]
    base=[(Q(x,max(X)),Q(0)) for x in X]
    stats=[0,0]
    for cycle in (False,True):
        fixed=base+([(Q(1,3),Q(0)),(Q(2,3),Q(0))] if cycle else [])
        if len(set(fixed))!=len(fixed):continue
        path_edges=29-len(fixed)
        for l in range(path_edges+1):
            expr=fixed+[(Q(0),Q(1))]+list(arm(l,0))+list(arm(path_edges-l,1))
            u=lcm(*(x.denominator for p in expr for x in p))
            B=[(int(a*u),int(b*u)) for a,b in expr]
            assert len(B)==len(set(B))==30
            I=independent(AP(B));assert len(I)==17
            assert not AP(B,I)
            roots=set()
            for i,j in combinations(I,2):
                for k in I:
                    if k in (i,j):continue
                    a=2*B[k][0]-B[i][0]-B[j][0]
                    b=2*B[k][1]-B[i][1]-B[j][1]
                    if b and 0<Q(-a,b)<1:roots.add(Q(-a,b))
            stats[0]+=1
            for t in roots:
                T=[(a*t.denominator+b*t.numerator,0) for a,b in B]
                if len(set(T))<30:continue
                witness=independent(AP(T))
                assert len(witness)==17 and not AP(T,witness)
                stats[1]+=1
    return stats
if __name__=='__main__':
    a=p=steps=0
    for line in open(sys.argv[1]):
        if line.startswith('P '):
            result=partial(list(map(int,line.split()[1:])))
            print('partial affine families and valid special parameters',*result,flush=True)
            assert result[0]==17
            p+=1
        else:
            steps+=complete(list(map(int,line.split())))
            a+=1
    assert a==17 and p==2
    print('verified final complete and partial records',a,p,'colour-search nodes',steps)
