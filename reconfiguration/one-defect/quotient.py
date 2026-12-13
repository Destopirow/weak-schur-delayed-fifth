"""Enumerate and verify the exact components in the protected region.
Prerequisite: replay escape and fibre RUP certificates with cert.py.
Standard library only. Kernel traversal is not a SAT search.
"""
from collections import defaultdict, deque
from itertools import combinations, product
from cert import A, COL, D, E, N, ROOT, T, W, defects, validate, vicenzi
import json

def connected(items, neighbors):
    label={}
    groups=[]
    for start in sorted(set(items)):
        if start in label:continue
        label[start]=len(groups)
        current=[start]
        q=deque([start])
        while q:
            x=q.popleft()
            for y in neighbors(x):
                if y not in label:
                    label[y]=label[start]
                    current.append(y)
                    q.append(y)
        groups.append(current)
    return groups,label

def fibre(j):
    target=E[j][:3]
    d={i:set(a) for i,a in D[j].items()}
    # Simultaneously discover safely recolorable sites. Applying the
    # choices one at a time cannot create a new common domain color.
    while True:
        unsafe=defaultdict(set)
        for t in T:
            if t==target:continue
            common=set.intersection(*(d[i] for i in t))
            for i in t:
                unsafe[i].update(common)
        trim={i:min(s-unsafe[i]) for i,s in d.items() if len(s)>1 and s-unsafe[i]}
        if not trim:break
        for i,c in trim.items():
            d[i]={c}
    K=tuple(i for i in sorted(d) if len(d[i])>1)
    idx={i:k for k,i in enumerate(K)}
    forbid=set()
    for t in T:
        if t==target:continue
        common=set.intersection(*(d[i] for i in t))
        if common:
            p=tuple(idx[i] for i in t if i in idx)
            assert len(p)>=2
            forbid.update((p,c) for c in common)
    incidence=defaultdict(list)
    for p,c in forbid:
        for i in p:
            incidence[i].append((tuple(k for k in p if k!=i),c))
    todo=tuple(sorted(range(len(K)),key=lambda i:(len(d[K[i]]),-len(incidence[i]),i)))
    states=set()
    state=[-1]*len(K)
    def dfs(depth):
        if depth==len(K):
            states.add(tuple(state))
            return
        i=todo[depth]
        for c in sorted(d[K[i]]):
            if any(c==v and all(state[k]==c for k in s) for s,v in incidence[i]):continue
            state[i]=c
            dfs(depth+1)
            state[i]=-1
    dfs(0)
    assert states
    def neighbors(s):
        for i,x in enumerate(K):
            for c in sorted(d[x]):
                if c!=s[i]:
                    q=s[:i]+(c,)+s[i+1:]
                    if q in states:
                        yield q
    groups,labels=connected(states,neighbors)
    print('fibre',j,'kernel',len(K),'states',len(states),'components',list(map(len,groups)))
    return K,labels

def projected_candidates(parts):
    poss=set()
    for j,k in combinations(range(len(E)),2):
        e,f=E[j],E[k]
        common=set(e[:3])&set(f[:3])
        if e[3]==f[3] or len(common)!=1:continue
        x=common.pop()
        if x in A:continue
        both={i:set(D[j][i])&set(D[k][i]) for i in range(1,N+1) if i!=x}
        if not all(both.values()):continue
        left,right=parts[j][0],parts[k][0]
        assert x not in left and x not in right # defect coordinates are fixed in each fibre
        shared=tuple(sorted(set(left)&set(right)))
        def table(m):
            order,labels=parts[m]
            index={y:i for i,y in enumerate(order)}
            out=defaultdict(set)
            for s,r in labels.items():
                if all(c in both[y] for y,c in zip(order,s)):
                    out[tuple(s[index[y]] for y in shared)].add(r)
            return out
        l,r=table(j),table(k)
        for key in l.keys()&r.keys():
            poss.update(((j,a),(k,b),x) for a,b in product(l[key],r[key]))
    return poss

def main():
    validate()
    parts=[fibre(j) for j in range(len(E))]
    needed=projected_candidates(parts)
    assert len(needed)==17
    def project(j,w):
        K,L=parts[j]
        return j,L[tuple(w[x] for x in K)]
    vertices={(j,t) for j,(_,labels) in enumerate(parts) for t in labels.values()}
    adj={u:set() for u in vertices}
    for item in json.loads((ROOT/'data/defect-cross.json').read_text()):
        j,k,x=item['i'],item['j'],item['x']
        u=(-1,*map(int,item['w']))
        v=(*u[:x],E[k][3],*u[x+1:])
        assert u[x]!=v[x] and all(u[i]==v[i]==W[i] for i in A)
        assert defects(u)==[E[j]] and defects(v)==[E[k]]
        a,b=project(j,u),project(k,v)
        assert a==(j,item['r']) and b==(k,item['s'])
        needed.remove((a,b,x))
        adj[a].add(b);adj[b].add(a)
    assert not needed
    groups,label=connected(vertices,lambda a:adj[a])
    start=project(E.index((12,196,208,3)),W)
    main=groups[label[start]]
    counts=sorted(map(len,groups))
    assert (len(vertices),sum(map(len,adj.values()))//2,counts)==(16,17,[1,3,12])
    assert {j for j,_ in main}==set(range(len(E))) and len(main)==12
    v=vicenzi()
    assert defects(v)==[(12,196,208,3),(74,134,208,3)]
    for i in [74,134]:
        repaired=(*v[:i],0,*v[i+1:])
        assert defects(repaired)==[(12,196,208,3)] and all(repaired[x]==W[x] for x in A)
        assert label[project(10,repaired)]==label[start]
    print('quotient vertices',len(vertices),'edges',sum(map(len,adj.values()))//2,
          'component sizes',counts,'seed component',sorted(main))
    print('Both one-site Vicenzi repairs are in the Rowley component; the direct Vicenzi extension has two defects.')

    return groups, main

if __name__=='__main__':
    main()
