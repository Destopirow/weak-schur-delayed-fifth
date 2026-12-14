from itertools import combinations
import hashlib
G65="138916 1121222144144441442421289889989babbbbab9a9b99b9bb33b76555d5567333\n409139 1121222144144444542421289899989babbbbbb9b9b99b9bb33b76555d5567333\n1120 1121222144441441441222881888898aaeaaaaab8988881822214444545441222\n2744 1121222144441444441222881888899aaabbaaab9988881822214444545441222\n8429 1121222144444144441222881888899babbbbaab9988881822214444555443223\n4534 1121222144444441441222881888898bafaabbab8988881822214444555443223\n10057 1121222144444444441222881888899babbbbbab9988881822214444555443223\n"

groups={65:G65}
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
    assert hashlib.sha256(G65.encode('ascii')).hexdigest()=='aa6ea04ff4fe861f6d6622416d881bd647002b61d5556c7321448b7a683c5434'
    assert len(rows(65))==7 and sum(int(t.split()[0])for t in G65.splitlines())==574939
    for j,(i,k) in enumerate(((0,1),(1,2),(2,7))):
        n,F=erased(65,63,rows(65)[i:k])
        assert dimhash(n,F)==(
            '6e12ae127a81af2fd0ed382436c05f5185fcbcfcc1e7db008166831737795fea',
            '7fb33b715c02ec3e33b29afc87c6600b247cf75943cb53cd12d626b625984cb5',
            'd0baf7875007e4ebdff10fc786a8a564f9d34c7106c6ff7d7c1b04beda220f75')[j]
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
    for a in (66,67):
        X={i+1:c for i,c in enumerate(w[:a-1]+'4'*(a+1)+v)if c!='-'}
        assert set(X)==set(range(1,2*a+63))-{2*a+5}
        for i,j in combinations(sorted(X),2):
            assert i+j not in X or not X[i]==X[j]==X[i+j]
        print('diagonal',a,2*a+62,2*a+5)
if __name__=='__main__':
    witness()
    for j,n,F in formulas():print(j,n,len(F),dimhash(n,F))