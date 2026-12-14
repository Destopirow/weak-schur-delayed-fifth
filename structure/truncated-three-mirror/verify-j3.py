"""Three-letter truncated distance-code profile and [a,2a] four-colour block counts."""
from itertools import combinations
def short(W):
    return ''.join(map(str,W))
def weak(W):
    return all(W[i-1]!=W[j-1] or W[i+j-1]!=W[i-1] for i,j in combinations(range(1,len(W)+1),2) if i+j<=len(W))
def weak3(m,X=(),used=0):
    y=len(X)+1
    if y>m:
        yield X
        return
    forbidden={X[i-1] for i in range(1,(y+1)//2) if X[i-1]==X[y-i-1]}
    for c in range(min(3,used+1)):
        if c not in forbidden:yield from weak3(m,X+(c,),max(used,c+1))
def solutions(W,v):
    # At each free site, three colours; assigning k bans k at the
    # surrounding positions at W-lags of colour k. Counts all, no budget.
    n=len(W)
    adj=[[sum(1<<j for j in range(v) if i!=j and abs(i-j)<=n and W[abs(i-j)-1]==k)
           for i in range(v)] for k in range(3)]
    B=[0]*3;Z=[-1]*v
    def go(T):
        if not T:
            yield tuple(Z)
            return
        a,b,c=B
        if a&b&c&T:return
        U=((a&b)|(b&c)|(c&a))&T or (a|b|c)&T or T
        u=U&-U;i=u.bit_length()-1
        for k in range(3):
            if B[k]&u:continue
            save=B[k];B[k]|=adj[k][i];Z[i]=k
            yield from go(T^u)
            B[k]=save;Z[i]=-1
    yield from go((1<<v)-1)
def special10(Q):
    seen={};mx=0
    def go(Z):
        nonlocal mx
        t=len(Z);mx=max(mx,t)
        if t not in seen:seen[t]=[0,short(Z)]
        seen[t][0]+=1
        B={Z[i] for i in range(t//2) if Z[i]==Z[t-1-i]}
        for k in range(4):
            if k not in B:go(Z+(k,))
    for W,V in Q:
        Z=W+(3,)*11+V
        assert len(Z)==39 and weak(Z)
        go(Z)
    print('block10',len(Q),mx,seen[mx][0],sum(v[0]for v in seen.values()),seen[mx][1])
    assert len(Q)==7 and mx==56 and seen[mx][0]==48
    assert sum(v[0] for v in seen.values())==43316
    assert weak(tuple(map(int,seen[mx][1])))
expected = [[9,525,21,2,1,2],[10,920,18,8,3,5],[11,1438,18,10,4,4],[12,2009,18,13,5,4],[13,2603,18,13,5,4],[14,2856,18,23,9,4],[15,2929,18,36,14,4],[16,2452,18,85,33,4],[17,2010,18,92,40,4],[18,1176,18,169,71,4],[19,710,18,187,77,4],[20,357,18,74,36,4],[21,151,18,8,8,1],[22,32,17,650,23,45],[23,3,17,100,3,40]]

def main():
    assert len(list(weak3(24)))==0
    for m in range(9,24):
        v=21 if m==9 else (18 if m<=21 else 17)
        P=list(weak3(m));U=[];Q=[]
        for W in P:
            assert set(W)=={0,1,2} and weak(W)
            for V in solutions(W,v):U.append((W,V))
            if m in (9,10,22):
                assert next(solutions(W,v+1),None) is None
            if m==9:Q.extend((W,V) for V in solutions(W,19))
        assert U
        for W,V in U:
            assert all(V[j]!=V[i] or V[i]!=W[j-i-1] for i,j in combinations(range(v),2) if j-i<=m)
            if v==18:
                mirror=tuple(sum(V[i]==V[17-i]==k for i in range(9)) for k in range(3))
                assert mirror in ((2,3,3),(2,3,4))
                assert W[:8] in ((0,0,1,0,1,1,1,2),(0,0,1,1,1,1,0,2))
            if m>=10:assert weak(W+(3,)*(m+2)+V)
        row=[m,len(P),v,len(U),len(set(W for W,V in U)),len(set(V for W,V in U))]
        assert row==expected[m-9]
        print('profile',*row,flush=True)
        if m in (9,10,11,21,22,23):print('V',m,sorted({short(V)for W,V in U})[:5])
        if m==9:special10(Q)
main()
