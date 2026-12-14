from itertools import combinations as pairs
from hashlib import sha256

def tracks(s):
    p=4*s-2;N=p+240;M=(N-2)//4
    E=set(range(2,N+1,4)); A=set(range(p+4,N+1,4))
    O=list(range(1,N,2))
    tt=[abs(4*j+1) for j in range(-M,M+1)]
    compat={x:{y for y in O if y>x and y-x not in A and y+x not in A} for x in O}
    req={x:({abs(x-p),N+4-x}&set(O) if 2*x not in A else set()) for x in O}
    valid=set(O)
    for x in O:
        R={x}
        while not all(req[y]<=R for y in R):
            R.update(set.union(*(req[y] for y in R)))
        if any(abs(a-b) in A or a+b in A for a,b in pairs(R,2)):valid.remove(x)
    def allsets(cand,Q):
        yield Q
        for x in sorted(cand):
            C=cand&compat[x];R=Q|{x}
            if all(req[y]<=R|C for y in R):yield from allsets(C,R)
    def passwin(Q):
        cidx=[i for i,x in enumerate(tt) if x in Q]
        if cidx[0]>60 or len(tt)-1-cidx[-1]>60 or any(j-i>61 for i,j in zip(cidx,cidx[1:])):return False
        for a in range(len(tt)-119):
            if not any(a<=i<a+120 and i not in (a+59,a+60) for i in cidx):return False
        for a in range(len(tt)-122):
            h=[i-a-61 for i in cidx if a<=i<a+123]
            if len(h)!=2:continue
            for b,k in [(-h[0],h[1]),(h[1],-h[0])]:
                for t in range(1,7):
                    Z=range(4*t+2,4*t+243,4)
                    if min(b,k)>=t and b+k<=61 and 8*b-2 in Z and 8*k+2 in Z and abs(4*(b-k)-2) not in Z:
                        return False
        return True
    def sat(Q):
        out={p}
        for x,y in pairs(Q,2):out.add(x+y);out.add(abs(x-y))
        R=frozenset(Q|(E-out))
        assert A<=R and not any(x+y in R for x,y in pairs(R,2))
        return R
    C=set();stats=[0]*4
    for Q in allsets(valid,set()):
        stats[0]+=1
        if not Q or not all(req[x]<=Q for x in Q):continue
        stats[1]+=1
        if not passwin(Q):continue
        stats[2]+=1;C.add(sat(Q))
    maxes={R for R in C if not any(R<T for T in C)}
    if s==1:
        P=[{j,j+2} for j in range(3,120,2)]+[{121,123,125}]
    else:
        P=[{1,3,p-3,p-1},{1,p-1,p+1},{5,11} if s==2 else {3,p-3,p+3}]
        for x in range(123-2*s,122,2):P.append({x,244-x,p+x,p+244-x})
    T={sat(Q) for Q in P}
    stats[3]=len(maxes)
    print('s,all / propagated / projections / maximal / candidate / diff',s,stats,len(T),len(T-maxes),len(maxes-T))
    assert all(any(R<=U for U in T) for R in C)
    assert T==maxes and len(P)==len(T)==[60,5,6,7,8,9,10][s-1]
    assert stats[2]==len(C)==[61,7,12,15,18,21,24][s-1]
    return maxes

expect=[["910","35187","475aa3c1899659405acd093af9bc3bd35d35ff546410f4443ef9b2392fb6b5d1"],["874","29889","f2e431289d05ba14e6c6f4c10b21eab9ac69fd51f2d1c829f1e66c0fd38ac487"],["894","31461","e159a09df0f121b52d214d6a439760a533ec384b1da457d1c7d4d29cc640ac89"],["914","33075","d1866c47bd99b23eb5fd53734f21719cb59cb206b283ae3f2ab6acc90458f960"],["934","34727","c8fe2c9151baae909451a70e35367e16911a68ab45f86688237e2e424ebced77"],["954","36421","807e6684ccee694d2d7ccc12a59f2b4b27dd6cedef10eee42541db969d56bf1a"],["974","38153","f96ae66ed19d4b8887d20d0d5896d593b43ea10ce8c6fb8da810dfa9f8f89def"]]
def audit(s):
    m=59+s; n=4*m+2
    W=list(range(4,n+1,4))
    V=[abs(4*i+1) for i in range(-m,m+1)]
    Y=list(range(2,4*s,4));sites=W+V+Y
    Q=sorted(tracks(s),key=lambda K:[j for j,x in enumerate(V) if x in K])
    U=set(range(1,n+1))
    A=set(range(4*s+2,n+1,4))
    assert set(sites)==U-A
    # Build blockers using literal old triples, and order their variables in the author's row order
    def triples(L):return {(x,y,x+y) for x,y in pairs(sorted(L),2) if x+y in L}
    alltr=triples(set(sites)); ww=sorted(triples(W))
    rest=[]
    for x,y,z in alltr-set(ww):
        tri=[x,y,z]; odds=sorted((t for t in tri if t%2),key=V.index)
        if odds:
            f,g=odds; h=x+y+z-f-g; key=(0,V.index(f),V.index(g),int(h%4!=0))
        else:
            f,g=sorted(t for t in tri if t%4); h=x+y+z-f-g
            key=(1,f,g,int(h==g+f))
        rest.append((key,[f,g,h]))
    assert len(set(k for k,r in rest))==len(rest)
    for C in Q:
        assert triples(U-C)=={t for t in alltr if not C.intersection(t)}
    var={};top=0;F=[]
    for t in sites:
        width=4+int(t not in W);var[t]=list(range(top+1,top+width+1));top+=width
    def exact(t):
        F.append(var[t])
        for x,y in pairs(var[t],2):F.append([-x,-y])
    def forbid(t):
        for c in range(4):F.append([-var[x][c] for x in t])
    for i,x in enumerate(W):
        exact(x)
        for c in range(1,4):F.append([-var[x][c]]+[var[y][c-1] for y in W[:i]])
    for t in ww:forbid(t)
    for x in V+Y:exact(x)
    for _,t in sorted(rest):forbid(t)
    L=list(range(top+1,top+len(Q)+1));F.append(L)
    for j,K in zip(L,Q):
        for x in V+Y:F.append([-j,(1 if x in K else -1)*var[x][4]])
    for x in V+Y:
        for t in [True,False]:
            F.append([(-1 if t else 1)*var[x][4]]+[j for j,K in zip(L,Q) if (x in K)==t])
    h=sha256(('p cnf %d %d\n'%(L[-1],len(F))+''.join(' '.join(map(str,C))+' 0\n' for C in F)).encode()).hexdigest()
    r=[str(L[-1]),str(len(F)),h]
    print(s,len(alltr),r,r==expect[s-1])
    assert r==expect[s-1]
    return len(Q)
if not __debug__:raise RuntimeError("Assertions must be enabled")
count=sum(audit(s) for s in range(1,8))
assert count==105
