from itertools import combinations

def induced(S,domains,cap=10000,order=0):
    n=max(S);V=(1<<(n+1))-1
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

def mirror65(path='groups65.txt'):
    from pathlib import Path
    import hashlib
    data=Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()=='aa6ea04ff4fe861f6d6622416d881bd647002b61d5556c7321448b7a683c5434'
    rows=[(int(n),z) for n,z in (l.split() for l in data.decode('ascii').splitlines())]
    assert len(rows)==7 and sum(n for n,z in rows)==574939
    W={j:5*j for j in range(1,66)}
    V={i:abs(5*(i-30)+1) for i in range(1,61)}
    D=7
    S=set(W.values())|set(V.values())|{D};assert len(S)==126
    E=[(W[x],W[y],W[x+y]) for x,y in combinations(W,2) if x+y<=65]
    E.extend((V[i],V[j],W[j-i]) for i,j in combinations(V,2))
    E.extend((V[i],V[61-i],D) for i in range(1,31))
    assert len(E)==2824
    assert {tuple(sorted(e)) for e in E}=={(x,y,x+y)for x,y in combinations(sorted(S),2)if x+y in S}
    cnt=mx=0
    for i,(n,z) in enumerate(rows):
        assert len(z)==65
        found=[]
        for c in range(4):
            G={5*j:int(t,16)for j,t in enumerate(z,1)}
            G[D]=1<<c
            t,r=induced(S,G,700000)
            assert r is False
            cnt+=t;mx=max(mx,t);found.append(t)
        print(i,*found,flush=True)
    assert (cnt,mx)==(2142504,634015)
    print('W65 centre',cnt,mx)
def mirror_lower():
    W='001011102202222022121013033333033331013333303333301112220222220111'
    V='011122222222201113033330333111330333333330311102222220220110'
    assert (len(W),len(V))==(66,60)
    assert all(W[i-1]!=W[j-1] or W[i-1]!=W[i+j-1] for i,j in combinations(range(1,67),2) if i+j<=66)
    assert all(V[i]!=V[j] or V[i]!=W[j-i-1] for i,j in combinations(range(60),2))
    Z=V[:59]
    assert {Z[i]for i in range(29) if Z[i]==Z[58-i]}==set('123')


def literal195():
    W={j:3*j for j in range(1,66)}
    V={i:8+3*(i-1) for i in range(1,61)}
    D=193
    S=set(W.values())|set(V.values())|{D}
    E=[(W[x],W[y],W[x+y]) for x,y in combinations(W,2)if x+y<=65]
    E.extend((V[i],V[j],W[j-i]) for i,j in combinations(V,2))
    E.extend((V[i],V[61-i],D) for i in range(1,31))
    assert max(S)==195 and len(S)==126 and len(E)==2824
    assert {tuple(sorted(e))for e in E}=={(x,y,x+y)for x,y in combinations(sorted(S),2)if x+y in S}
    return S


if __name__=='__main__':
    assert __debug__, 'run without -O'
    literal195()
    mirror_lower()
    mirror65()
