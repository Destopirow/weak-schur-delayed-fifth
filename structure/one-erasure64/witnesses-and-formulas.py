from itertools import combinations
import hashlib
G64="78 11212221441441244484182428218818888a8988388828812814654455443261\n36 11212221441442244584182428218818898a8988188828812814a14456443241\n1158009 11212221441444416426a9a898a9b8bbabbbbab9b9b99bbbb33f77555d577733\n2460349 11212221441444447527a9a898b9b9bbabbbbbb9b9b99bbbb33f77555d577733\n21726 1121222144441441443223881889899baeabbabb899998382325755555547323\n79699 1121222144441444443b2ba9988999bbbbbbbbbb99999bbba3757555555e7333\n89679 1121222144444144443b2aa9988999bbabbbbbbb99999bbba3755555555e7333\n8822 1121222144444414442329a81888899bababbb88989999aa2334545555543223\n38319 1121222144444441443223881889899bafbbbbbb899998382325755555547323\n178001 1121222144444444443b2ba9988999bbbbbbbbbb99999bbba3757555555e7333\n120 1121224142124241444841681828682988188a898a8382878784148525242414\n"

groups={64:G64}
def rows(m):
    groups0=[(int(k),z) for k,z in (L.split() for L in groups[m].splitlines())]
    assert all(len(z)==m for k,z in groups0)
    return [{4*i:int(c,16) for i,c in enumerate(z,1)} for k,z in groups0]
def union(domains):return {x:__import__('functools').reduce(int.__or__,(d[x] for d in domains),0) for x in domains[0]}

def wing(m,G=None,j0=-62,j1=61,left=-6,right=6):
    T=list(range(j0,left+1))+list(range(right,j1+1))
    F=[]
    def w(i,c):return 4*i-3+c
    for i in range(1,m+len(T)+1):
        Z=[w(i,c)for c in range(4)]
        F.append(Z)
        for a,b in combinations(Z,2):F.append([-a,-b])
    for i in range(1,m+1):
        for c in range(4):
            if c:F.append([-w(i,c)]+[w(j,c-1)for j in range(1,i)])
            if G and not G[4*i]>>c&1:F.append([-w(i,c)])
    for c in range(4):
        for i,j in combinations(range(1,m+1),2):
            if i+j<=m:F.append([-w(i,c),-w(j,c),-w(i+j,c)])
        for i,j in combinations(range(len(T)),2):
            d=T[j]-T[i]
            if d<=m:F.append([-w(m+i+1,c),-w(m+j+1,c),-w(d,c)])
    return 4*(m+len(T)),F


def erased(m,l,G,lo=1,hi=None):
    if hi is None:hi=(l+1)//2
    # exact V but every removed slot given no colour
    n,F=wing(m,union(G),1,l,l,l+1)
    for x in range(lo,hi+1):
        j=m+x-1
        F[7*j]=F[7*j]+[n+x-lo+1]
    H=list(range(n+1,n+hi-lo+2))
    F.extend([-u,-v]for u,v in combinations(H,2))
    n=H[-1]
    if len(G)>1:
        F.append([n+i+1 for i in range(len(G))])
        for j,g in enumerate(G):
            for i in range(1,m+1):
                for k in range(4):
                    if not (g[4*i]>>k)&1:F.append([-n-j-1,-4*i+3-k])
        n+=len(G)
    return n,F

def dimhash(n,F):
    return hashlib.sha256((f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,row))+' 0\n' for row in F)).encode()).hexdigest()

def formulas():
    assert hashlib.sha256(G64.encode('ascii')).hexdigest()=='62dbb3521885f6875544bd4d1e7576d0eb4ac20ecbf42a34e1b9965ec587c82d'
    assert len(rows(64))==11 and sum(int(t.split()[0])for t in G64.splitlines())==4034838
    for j,(i,k) in enumerate(((0,2),(2,3),(3,4),(4,11))):
        n,F=erased(64,63,rows(64)[i:k])
        assert dimhash(n,F)==(
            '902901e53aa957d44a9b68990267ffc9adc7136ea99cec98b64c21bb474baa7c',
            '7e8fd1bb4c4490cd4379ecdfd02a4c0a116b479c5f9d14cb13e5d182294bdc2b',
            'efe9872c3506b7ad9b901e2b5a944d37285609a34b0fe9c15892f738a70d2716',
            '55fbb2cc48174498a01ccece376eb13210a3a246908856dbdedf5409bd4ac3a7')[j]
        yield j,n,F

def witness():
    w='001011102202222222121013033333303313133333333333301112222202221110'
    v='0111-022222222201113033333333331313333033330311102222222220110'
    assert len(w)==66 and len(v)==62 and v.count('-')==1 and v[4]=='-'
    assert set(w+v)==set('0123-')
    for i,j in combinations(range(1,67),2):
        assert i+j>66 or not w[i-1]==w[j-1]==w[i+j-1]
    for i,j in combinations(range(62),2):
        assert not v[i]==v[j]==w[j-i-1]
    for a in (65,66,67):
        X={i+1:c for i,c in enumerate(w[:a-1]+'4'*(a+1)+v)if c!='-'}
        assert set(X)==set(range(1,2*a+63))-{2*a+5}
        for i,j in combinations(sorted(X),2):
            assert i+j not in X or not X[i]==X[j]==X[i+j]
        print('diagonal',a,2*a+62,2*a+5)
if __name__=='__main__':
    witness()
    for j,n,F in formulas():print(j,n,len(F),dimhash(n,F))
