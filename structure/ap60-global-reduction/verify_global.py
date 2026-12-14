from itertools import combinations,product
def d3patterns(a):
    assert a in (22,23)
    r=a%3;p=a-3;k=3-r
    A=set(range(a,a+180,3));N=a+177
    for b in range(p-k,2*a+1,3):
        T={t for t in range(r,p,3)if t>b-a}
        pairs=[(u,v)for u,v in combinations(sorted(T),2)if u+v==b]
        free=T-{z for pair in pairs for z in pair}
        for choice in product(*pairs):
            X={b}|free|set(choice)
            if b==p-k:X.add(k)
            C=A|X
            assert all(x+y not in C for x,y in combinations(C,2))
            yield tuple(sorted(X)),set(range(1,N+1))-C
def supports66(words):
    assert len(words)==len(set(words))==29931
    assert all(len(w)==66 and set(w)==set('0123') for w in words)
    return {3*i:sum(1<<int(c)for c in set(v))for i,v in enumerate(zip(*words),1)}
def test3(D):
    print(''.join(hex(x)[2:] for x in D.values()))
    for a in (22,23):
        P=list(d3patterns(a));assert len(P)==25
        total=0;mx=0
        for X,S in P:
            t,r=induced(S,D,cap=100000)
            assert r is False
            total+=t;mx=max(mx,t)
        print('d3',a,len(P),total,mx,flush=True)

def induced(S,domains,cap=10000,order=0):
    n=max(S)
    O=sum(1<<i for i in S);C=[0]*4;R=[0]*4;B=[sum(1<<i for i,t in domains.items()if not (t>>k)&1)for k in range(4)];tick=0
    K=sum(1<<x for x in S if x not in domains)
    def dfs(O):
        nonlocal tick
        tick+=1
        if tick>cap:raise TimeoutError
        if not O:return True
        a,b,c,d=B;h=a&b;j=c&d
        if h&j&O:return False
        Z=((h&(c|d))|(j&(a|b)))&O
        T=O&K or O
        if not Z:Z=(h|j|((a|b)&(c|d)))&T or (a|b|c|d)&T or T
        x=Z.bit_length()-1 if order else (Z&-Z).bit_length()-1
        u=1<<x;v=1<<(n-x)
        for k in range(4):
            if B[k]&u:continue
            old=B[k];B[k]|=C[k]<<x|C[k]>>x|R[k]>>(n-x)
            C[k]|=u;R[k]|=v
            if dfs(O^u):return True
            C[k]^=u;R[k]^=v;B[k]=old
        return False
    try:ok=dfs(O)
    except TimeoutError:return tick,None
    if not ok:return tick,False
    return tick,{x:k for k in range(4)for x in S if C[k]>>x&1}

def main3():
    from pathlib import Path
    import gzip,hashlib
    raw=Path('even-66-catalogue.txt.gz').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='b654f21ab8c3ddb0ff58099f7746c39ef7b8a511e3498566e73eb3d1f528adf7'
    test3(supports66(gzip.decompress(raw).decode('ascii').splitlines()))

"""Public inputs only: no central-gap lemma, no SAT solver or file inputs."""
def bits(T):return sum(1<<x for x in T)
def placement(a,d,lower=0):
    p=a-d;N=a+59*d;n=max(lower,N);P=N+d
    A=set(range(a,N+1,d));U=set(range(1,n+1))
    old=set(range(d,60*d,d))|set(range(2*a+d,min(2*a+118*d,n+1),d))|{p,P}
    # Conditional closure under the neighbours of shifted length-60 tracks
    # with no self-opposite residue and no repeated summand.
    def seed(q):
        S={q};todo=[q]
        while todo:
            v=todo.pop()
            if v in old:return None
            if n>=N+v and v not in A and (a+v)%d:
                for u in (p+v,P+v):
                    if 1<=u<=n and u not in S:S.add(u);todo.append(u)
            if (2*(v-a))%d==0 or 2*v in A or (v%2==0 and v//2 in A):continue
            for u in (abs(v-p),P-v):
                if 1<=u<=n and u not in S:S.add(u);todo.append(u)
        S-=A
        # Check weak triples of A union S, and collect sites which cannot
        # be added. The old set already covers all sums/differences in A.
        B=set();C=A|S
        for x in S:
            for y in C:
                if y==x:continue
                if x+y in C:return None
                B.add(x+y)
                if x!=2*y and y!=2*x:
                    if abs(x-y) in C:return None
                    B.add(abs(x-y))
        if B&(A|S):return None
        return bits(S),bits(B&U)
    R={}
    for q in U-A-old:
        z=seed(q)
        if z is not None:R[q]=z
    # Each demand (mask,k) requires at least k c-coloured sites.
    F=[]
    for h in range(1,n//108+1):
        F.append((bits(range(h,109*h,h)),2))
        if 197*h<=n:F.append((bits(range(h,63*h,h)),1))
        if 191*h<=n:F.append((bits(range(2*h,131*h,2*h)),1))
    for r in range(1,(d+1)//2):
        T=[abs(j*d+r) for j in range(-((n+r)//d),(n-r)//d+1)]
        for i in range(len(T)-60):F.append((bits(T[i:i+61]),1))
        if n>=60*d:
            for i in range(len(T)-119):F.append((bits(T[i:i+59]+T[i+61:i+120]+[60*d]),1))
    H=bits(A)
    F=[(m,k) for m,k in F if (m&H).bit_count()<k]
    def fails(M):return any((m&M).bit_count()<k for m,k in F)
    roundno=0
    while True:
        L=bits(A|R.keys())
        if fails(L):return roundno
        bad=[q for q,(req,forbid) in R.items() if req&~L or fails(L&~forbid)]
        if not bad:return sorted(R),R,F
        for q in bad:del R[q]
        roundno+=1

def families(a,d,lower=0):
    out=placement(a,d,lower)
    if not isinstance(out,tuple):
        assert isinstance(out,int) and out>=0
        return []
    Z,R,F=out;assert len(Z)<=24
    A=set(range(a,a+60*d,d));H=bits(A);ans=[]
    def go(S,T):
        if any((m&(H|S|T)).bit_count()<k for m,k in F):return
        if not T:
            X={x for x in Z if 1<<x&S}
            C=A|X;assert all(x+y not in C for x,y in combinations(C,2))
            ans.append(S);return
        b=T&-T;q=b.bit_length()-1
        go(S,T^b)
        new,ban=R[q]
        if new&~(S|T) or S&ban:return
        U=S|new
        for x in Z:
            if (1<<x)&U:ban|=R[x][1]
        if ban&U:return
        W=[x for x in Z if 1<<x&U]
        for x,y in combinations(W,2):
            ban|=1<<(x+y)
            if y!=2*x:ban|=1<<(y-x)
        if ban&U:return
        go(U,T&~(U|ban))
    go(0,bits(Z))
    return sorted(tuple(q for q in Z if 1<<q&S) for S in ans if not any(S!=T and S&T==S for T in ans))

from collections import Counter
from itertools import combinations
def test_bands():
    data={}
    for d,starts,bound in ((4,[2,3],241),(5,range(1,50),309),(7,range(1,70),430),(8,[6],479),(9,range(1,90),0)):
        C=Counter();t=0
        for a in starts:
            if not a%d:continue
            N=a+59*d
            L=families(a,d)
            if L:
                assert bound>N
                data[d,a]=L;t+=len(L)
                print('open',d,a,N,L,flush=True)
                assert not families(a,d,bound)
            C[len(L)]+=1
        print('step',d,'counts',sorted(C.items()),'terminals',t,flush=True)
    assert {d:sum(len(z)for (h,a),z in data.items()if h==d) for d in (4,5,7,8,9)}=={4:4,5:16,7:21,8:1,9:0}
    assert data[4,3]==[(2,6)] and data[8,6]==[(4,9,11,12,475,477)]
    return data

if __name__ == '__main__':
    assert __debug__, 'run without -O'
    main3()
    test_bands()
