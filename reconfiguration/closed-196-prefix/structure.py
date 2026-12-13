from itertools import combinations
from pathlib import Path
import sys
Se,Ve,output=map(Path,sys.argv[1:])
seeds=Se.read_text().splitlines();suffixes=Ve.read_text().splitlines()
assert len(seeds)==len(set(seeds))==29931 and len(suffixes)==len(set(suffixes))==9084
all_seeds=(1<<len(seeds))-1
masks=[[0]*4 for _ in range(67)]
for k,w in enumerate(seeds):
    for i,c in enumerate(w,1):masks[i][int(c)]|=1<<k
noleft=[all_seeds]*4
for i in range(3,35):
    for c in range(4):
        noleft[c]&=~(masks[i][c]&masks[69-i][c])
cases=usedw=dist=0; usedV=set()
with output.open('w',encoding='ascii') as f:
    for r,v in enumerate(suffixes):
        places=[[i for i,c in enumerate(v,1) if int(c)==a] for a in range(4)]
        pool=all_seeds
        for c,S in enumerate(places):
            for d in set(j-i for i,j in combinations(S,2)):
                pool&=~masks[d][c]
        dist+=pool.bit_count()
        if not pool:continue
        supported=[]
        for b,S in enumerate(places):
            ok=pool
            for i in S:ok&=~masks[i+1][b]
            supported.append(ok)
        for a in range(4):
            for b in range(4):
                hit=noleft[a]&supported[b]
                if a==b:hit&=~masks[66][a]
                if not hit:continue
                assert a==b==0
                cases+=hit.bit_count()
                usedw|=hit;usedV.add(r)
                while hit:
                    t=hit&-hit;hit^=t
                    print(t.bit_length()-1,r,0,0,file=f)
assert (cases,usedw.bit_count(),len(usedV),dist)==(2306640,3153,1204,32714496)
D=[set() for _ in range(197)]
for i,w in enumerate(seeds):
    if usedw>>i&1:
        for j,c in enumerate(w,1):D[j].add(int(c))
for i in sorted(usedV):
    for j,c in enumerate(suffixes[i],137):D[j].add(int(c))
others=set(range(67,137))-{69,135}
for i in others:D[i].add(4)
for i in (69,135):D[i].add(0)
forced_old={i:next(iter(d)) for i,d in enumerate(D) if len(d)==1 and i not in others}
assert all(sum(j<=66 and D[j]=={c} for j in range(1,67))>=2 for c in range(4))
triples=[(a,b,a+b) for a in range(1,197) for b in range(a+1,197-a)]
layers=[]
R=[x.copy() for x in D]
while True:
    good={i:x.copy() for i,x in enumerate(R) if len(x)>1}
    if not good:break
    for T in triples:
        for i in T:
            if i in good:
                j,k=[x for x in T if x!=i]
                good[i]-=R[j]&R[k]
    layer={i:min(x) for i,x in good.items() if x}
    assert layer
    layers.append(len(layer))
    for i,c in layer.items():R[i]={c}
assert layers==[24,2,2]
# Obtain every safe recolouring barrier using actual integer triples and
# exhaustive assignment of only the tiny list of newly forced-old sites.
from itertools import product
D1={i:set(range(5)) for i in others-{67,136}}
for T in triples:
    if len(set(T)&set(forced_old))>=2:
        for i in T:
            j,k=[x for x in T if x!=i]
            if i in D1 and j in forced_old and k in forced_old and forced_old[j]==forced_old[k]:
                D1[i].discard(forced_old[j])
mandatory={67,136}|{i for i,m in D1.items() if m=={4}}
cases={23:(91,94),24:(91,94),25:(92,113),31:(83,84),36:(84,92,95),
       37:(91,94),38:(91,94),39:(91,94)}
diffs={b-a for a,b in combinations(sorted(mandatory),2)}
assert set(range(1,67))-diffs==set(cases)
for h,S in cases.items():
    assert all({i-h,i+h}&mandatory for i in S)
    for proposed in product(*(D1[i]-{4} for i in S)):
        new=forced_old|dict(zip(S,proposed))
        assert any(T[0] in new and T[1] in new and T[2] in new and new[T[0]]==new[T[1]]==new[T[2]] for T in triples)
print('INDEPENDENT_SKELETONS',2306640,'LAYERS',layers,'ALL_66_BARRIERS_VERIFIED')
