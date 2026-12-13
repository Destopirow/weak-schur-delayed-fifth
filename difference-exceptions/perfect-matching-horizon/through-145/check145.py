"""Independently check the full 145 atlas and both endpoint bounds."""
from hashlib import sha256
from itertools import combinations, accumulate
from pathlib import Path
import subprocess
import sys

def read(path):
    for line in Path(path).read_text().splitlines():
        a,b,*coords=map(int,line.split())
        assert 0<a<b and len(coords)==10 and len(set(coords))==10
        pairs=tuple(sorted(zip(coords[::2],coords[1::2])))
        yield (a,b,pairs)

def audit(base, verifier, baseline):
    keys=set()
    live=[]
    for j, size in enumerate((38908,33976)):
        g=list(read(base/f'matching145-{j}'))
        h=[s.split() for s in (base/f'horizon145-{j}').read_text().splitlines()]
        assert len(g)==len(h)==size
        jobs=[];n0=len(live)
        for idx,((a,b,pairs),row) in enumerate(zip(g,h)):
            assert (a,b,pairs) not in keys
            keys.add((a,b,pairs))
            S=(0,a,b)
            X=sorted(x for pair in pairs for x in pair)
            assert all(0<x<y and y-2*x in S for x,y in pairs)
            old={p+s:c for c,s in enumerate(S,2) for p in X}
            assert len(old)==30
            assert all((y-x not in old) or (y-x==x+S[old[y-x]-2]) for x,y in combinations(X,2))
            fresh={y-x for x,y in combinations(X,2) if y-x not in old}
            i,start,last,dead=map(int,row[:4])
            assert i==idx and start==max(old) and start<=145
            assert dead==last+1 and start<=dead<=147
            if last>=start:
                w=[-1]+list(map(int,row[-1]))
                assert len(w)==last+1 and set(w[1:])==set(range(5))
                assert all(w[p]==c for p,c in old.items())
                assert all(w[t] in (0,1) for t in fresh) and w[min(fresh)]==0
                assert all(w[u]!=w[v] or w[u]!=w[u+v]
                           for u in range(1,last) for v in range(u+1,last+1-u))
                live.append((start,last,a,b,tuple(X),j,idx))
            jobs.append(' '.join(map(str,[a,b]+[x for p in pairs for x in p]+[dead])))
        witness_count=len(live)-n0
        assert witness_count==(52,37)[j]
        ret=subprocess.run([verifier],text=True,input='\n'.join(jobs)+'\n',
                           capture_output=True,check=True).stdout.splitlines()
        assert len(ret)==size
        total=largest=0
        for actual,(a,b,_),orig in zip(ret,g,h):
            n2,a2,b2,count,visited=map(int,actual.split())
            assert (n2,a2,b2,count)==(int(orig[3]),a,b,0) and visited>=1
            largest=max(largest,visited);total+=visited
        print('verified shard',j,'witnesses',witness_count,'impossibilities',size,'nodes',total,'max',largest,flush=True)
    assert len(keys)==72884
    inside125={r for r in keys if r[1]+max(x for p in r[2] for x in p)<=125}
    assert inside125==set(read(baseline))
    hist=[0]*146
    for start,last,*other in live:
        hist[start]=max(hist[start],last)
    M=list(accumulate(hist,max))
    records=[(x,M[x]) for x in range(1,146) if M[x]>M[x-1]]
    assert records==[(80,121),(106,144),(140,146)]
    winners=[r for r in live if r[1]==146];assert len(winners)==1
    assert winners[0][:5]==(140,146,9,12,(17,22,23,43,53,58,59,64,127,128))
    canonical='\n'.join(' '.join(map(str,[a,b]+[x for p in pairs for x in p])) for a,b,pairs in sorted(keys))+'\n'
    print('Canonical sha256:',sha256(canonical.encode()).hexdigest())
    print('Prefix 125 exactly matched. Records:',records,'unique final winner:',winners[0])

if __name__=='__main__':
    root=Path(sys.argv[1])
    audit(root,sys.argv[2],sys.argv[3])
