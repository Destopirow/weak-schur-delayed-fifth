from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib,json,sys

d=json.loads(Path(sys.argv[1]).read_text())
N,L=d["N"],d["L"]
assert N==643 and L==37
V=set(range(1,2*L+1)) | set(range(N-L+1,N+1))
caps={1:130,2:32,3:10,4:4,5:2}
@lru_cache(None)
def natural_events(P,h):
    by_start=set()
    for x in range(1,N+1-P[-1][0]):
        base=tuple((x+i,c) for i,c in P)
        if not 1<=x+h<=N:
            by_start.add(base)
            continue
        for i,c in P:
            # The projected location and existing occurrence differ by
            # the guard distance; same colour allowed only for equal addends.
            a,b=sorted((x+h,x+i))
            if b==2*a:
                by_start.add(tuple(sorted((*base,(x+h,c)))))
    return tuple(sorted(by_start))

def check(rows):
    ct=Counter()
    for P,h,ignore,includes,w in rows:
        P=tuple(map(tuple,P))
        assert len(P) in caps and P[0][0]==0 and P==tuple(sorted(P))
        assert len(set(i for i,c in P))==len(set(c for i,c in P))==len(P)
        assert h not in {i for i,c in P}
        assert all(abs(i-h) in V and 0<=c<5 for i,c in P)
        assert all(c not in {t for i,t in P} and 0<=c<5 and 0<m<=caps[len(P)+1] for c,m in includes)
        assert len(set(c for c,m in includes))==len(includes)
        E=natural_events(P,h)
        assert len(set(ignore))==len(ignore) and set(ignore)<=set(range(len(E)))
        if w is not None:
            assert len(P)>1
            W=set(map(tuple,w));assert all(x in V and c in range(5) for x,c in W)
            assert all(W.intersection(Q) for i,Q in enumerate(E) if i not in ignore)
        ct[(len(P),w is not None)]+=1
    return ct

def pairs(rows):
    c1=Counter()
    for d,c,r,rcol,h in rows:
        assert 1<=d<=L and c in range(5) and rcol in range(5) and c!=rcol and r in (0,1)
        P=((0,c),(d,rcol)) if r else ((0,rcol),(d,c))
        assert h not in (0,d) and d-L<=h<=L
        E=natural_events(P,h)
        # Peak excludes the one known boundary event when h<0.
        if h<0:
            mandatory=tuple((i-h,t) for i,t in P)
            assert mandatory in E
        assert all(x in V for Q in E for x,t in Q)
        c1['negative' if h<0 else 'positive']+=1
    return c1

print('pairs',pairs(d['pairs']))
print('tests',check(d['tests']))
print('independent event cache',natural_events.cache_info())
print(hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest(),sys.argv[1])
