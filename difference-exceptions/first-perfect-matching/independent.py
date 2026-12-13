from itertools import combinations
from functools import lru_cache
from pathlib import Path

N=80
W=tuple((x,y,x+y) for x in range(1,N) for y in range(x+1,N+1-x))

def propagate(dom, edges, first=False):
    active={}
    for i,j,k in edges:
        common=dom[i]&dom[j]&dom[k]
        if not common: continue
        mask=tuple(x for x in (i,j,k) if dom[x].bit_count()>1)
        if not mask: return 0
        if len(mask)==1:
            x,=mask
            new=dom[x]&~common
            if not new: return 0
            copy=dom.copy()
            copy[x]=new
            return propagate(copy,edges,first)
        for x in mask: active[x]=active.get(x,0)+1
    if not active:
        value=1
        for d in dom.values(): value*=d.bit_count()
        return value
    x=min(active,key=lambda j:(dom[j].bit_count(),-active[j],j))
    total=0
    for bit in (1,2,4,8,16):
        if dom[x]&bit:
            copy=dom.copy()
            copy[x]=bit
            total+=propagate(copy,edges,first)
            if total and first:return total
    return total

geom=set()
for b in range(2,N-9):
  for a in range(1,b):
    S=(0,a,b)
    @lru_cache(None)
    def check(X):
        P={x+s:c for x in X for c,s in enumerate(S,2)}
        if len(P)!=3*len(X):return False
        for x,y in combinations(X,2):
            d=y-x
            if d in P and d!=x+S[P[d]-2]:return False
        return True
    pairs=sorted(set((x,2*x+s) for s in S for x in range(1,1+(N-b-s)//2) if check((x,2*x+s))))
    flags=[sum(1<<j for j in range(i+1,len(pairs)) if len(set(pairs[i]+pairs[j]))==4 and check(tuple(sorted(pairs[i]+pairs[j])))) for i in range(len(pairs))]
    def collect(M,selected):
        if len(selected)==10:
            geom.add((a,b,selected))
        else:
            need=5-len(selected)//2
            while M.bit_count()>=need:
                flag=M&-M
                M^=flag
                i=flag.bit_length()-1
                T=tuple(sorted(selected+pairs[i]))
                if check(T):collect(M&flags[i],T)
    collect((1<<len(pairs))-1,())
    check.cache_clear()

print('geometries (unique sorted keys)',len(geom),flush=True)
for a,b,X in sorted(geom):
    n=X[-1]+b
    S=(0,a,b)
    old={x+s:1<<c for x in X for c,s in enumerate(S,2)}
    fresh={y-x:3 for x,y in combinations(X,2) if y-x not in old}
    edges=tuple((i,j,k) for i,j,k in W if k<=n)
    fw=tuple((i,j,k) for i,j,k in edges if all(t in fresh for t in (i,j,k)))
    ff=dict(fresh)
    ff[min(ff)]=1
    if not propagate(ff,fw,True):continue
    dom={i:old.get(i,ff.get(i,31)) for i in range(1,n+1)}
    print('fresh-pass',n,a,b,X,flush=True)
    count=propagate(dom,edges)
    print('completions mod fresh-label swap',count,flush=True)
