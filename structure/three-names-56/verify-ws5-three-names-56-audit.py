#!/usr/bin/env python3
"""Independent finite arithmetic for the three-name bound at length 208.
Standard library; no inputs. Does not generate Schur colorings.
"""
from itertools import combinations

N, H = 208, 55
K = [2]
for names in range(1,4):
    K.append(2 + names*K[-1])
assert K == [2,4,10,32]
Amax, Bmax, Q = 3*K[2]+1, 67, N-H
# Union of the two positive translates: <= 2 of own name, 2*K[3]
# of the other name, and at most H of the three other names.
rank_loss = 3+2*K[3]+H
assert rank_loss == 122

def pack(lo, hi, lag):
    """Use DP on separate residue chains to avoid differences lag, 2*lag."""
    tracks = [[] for _ in range(lag)]
    for x in range(lo, hi+1):
        tracks[x % lag].append(x)
    result = 0
    for track in tracks:
        f = [0]
        for i,_ in enumerate(track):
            f.append(max(f[-1],1+f[max(0,i-2)]))
        result += f[-1]
    return result

allowed = {d: range(1, min(1+pack(d,N,d),(rank_loss+d+1)//2)+1)
           for d in range(1,Bmax+1)}
assert max(allowed[d][-1] for d in range(1,Amax+1)) == 75
assert max(allowed[d][-1] for d in range(1,Bmax+1)) == 82
cases = {}
for m in range(1,Amax+1):
    for n in range(m+1,Bmax+1):
        if n==2*m:
            continue
        for a in allowed[m]:
            b=Q-a
            if b not in allowed[n]:
                continue
            for ra in range(max(1,2*a-rank_loss),m+2):
                for rb in range(max(1,2*b-rank_loss),n+2):
                    if ra+rb>2*n-m+1:
                        continue
                    left,right=max(n,2*m+1),2*n
                    # Count missing B-sites below the suffix's right endpoint:
                    # either by B's own rank in [n,2n] or by both ranks in [m,2n].
                    possible_holes = min(n+1-rb,2*n-m+1-ra-rb)
                    cases[m,n]=max(cases.get((m,n),0),possible_holes)
assert cases=={(19,41):0,(19,42):1,(24,43):1,(25,43):0,(27,44):0}
rows=[]
tested=0
for (m,n), holes in cases.items():
    u,v=max(n,2*m+1),2*n
    lo,hi=2*u+3,2*v-3
    assert 2*m<lo<=hi<=N and m-1<lo
    # Test literal distinct-site sums after every allowed singleton removal.
    physical=list(range(u,v+1))
    for missing in [None]+(physical if holes else []):
        sums={a+b for a,b in combinations([x for x in physical if x!=missing],2)}
        assert set(range(lo,hi+1))<=sums
        tested += 1
    rows.append((m,n,lo,hi,pack(lo,hi,m),m-1+(hi-lo+1)-pack(lo,hi,m)))
assert [r[-1] for r in rows]==[57,59,68,64,60]
print('K:',K,'; pair to hole bound:',cases)
print('rows (m,n,Ilo,Ihi,A capacity,h floor):',rows)
print('direct distinct-sums cases including singleton removals:',tested)
