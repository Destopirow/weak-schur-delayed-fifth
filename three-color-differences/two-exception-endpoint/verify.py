"""Independent verifier of coexistence of scaled endpoint exceptional templates."""
from itertools import combinations, product
from math import gcd

E=(tuple(range(9,19)),(9,10,12,13,14,15,16,17,18,20))
C=(tuple((1,2,4,8)),tuple((1,2,4,8,11)))
F=(3,5,6,7)

def add(P,Q,s=1):
    return P[0]+s*Q[0],P[1]+s*Q[1]

def sign(P):
    return (-P[0],-P[1]) if P<(0,0) else P

def geometry(i,j):
    points=[(0,0)]+[(x,0) for x in E[i]]+[(0,x) for x in E[j]]
    d=sorted({sign(add(x,y,-1)) for x,y in combinations(points,2)})
    lookup={x:z for z,x in enumerate(d)}
    constraints=set()
    for a,b in combinations(d,2):
        for q in (-1,1):
            c=sign(add(a,b,q))
            if c in lookup and a!=c and b!=c:
                constraints.add(tuple(sorted((lookup[a],lookup[b],lookup[c]))))
    return points,d,sorted(constraints)

def exceptional(symbols, relations):
    roots=set()
    def add_root(z):
        a,b=z
        if a*b<0:
            g=gcd(a,b)
            roots.add((abs(b)//g,abs(a)//g))
    for x in symbols:
        add_root(x)
    for triangle in relations:
        for i,j in combinations(triangle,2):
            for s in (-1,1):
                add_root(add(symbols[i],symbols[j],s))
    return roots

def colour_check(i,j,vertices,relations,scalar=None):
    index={x:k for k,x in enumerate(vertices)}
    incidence=[[] for _ in vertices]
    for a,b,c in relations:
        incidence[a].append((b,c));incidence[b].append((a,c));incidence[c].append((a,b))
    nodes=0
    def search(dom, todo):
        nonlocal nodes
        nodes+=1
        pos=0
        while pos<len(todo):
            x=todo[pos];pos+=1
            col=dom[x]
            for y,z in incidence[x]:
                if dom[z]==col and dom[y]&col:
                    dom[y]&=~col
                    if not dom[y]:return False
                    if dom[y].bit_count()==1:todo.append(y)
                if dom[y]==col and dom[z]&col:
                    dom[z]&=~col
                    if not dom[z]:return False
                    if dom[z].bit_count()==1:todo.append(z)
        x=min((u for u in range(len(dom)) if dom[u].bit_count()>1),
              key=lambda u:(dom[u].bit_count(),-len(incidence[u]),u),default=None)
        if x is None:return True
        for bit in (1,2,4):
            if dom[x]&bit:
                d=dom[:]
                d[x]=bit
                if search(d,[x]):return True
        return False
    for pa,pb in product((0,1),repeat=2):
        dom=[7]*len(vertices)
        for t,template,s in [(0,i,pa),(1,j,pb)]:
            def kn(x):
                if scalar is not None:return index[x*scalar[t]]
                return index[(x,0) if t==0 else (0,x)]
            others=[1-t,2]
            for x in E[template]:dom[kn(x)]&=1<<t
            for x in C[template]:dom[kn(x)]&=1<<others[s]
            for x in F:dom[kn(x)]&=1<<others[1-s]
        if 0 not in dom:
            assert not search(dom,[x for x,k in enumerate(dom) if k.bit_count()==1])
    return nodes

def numerical(i,j,points,ratio):
    u,v=ratio
    X=sorted(a*u+b*v for a,b in points)
    if len(set(X))!=len(X):return None
    D=sorted({b-a for a,b in combinations(X,2)})
    I={d:i for i,d in enumerate(D)}
    R=[]
    for a,b in combinations(D,2):
        if a+b in I:
            R.append((I[a],I[b],I[a+b]))
    return colour_check(i,j,D,R,ratio)

def run():
    for index,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        P,D,C=geometry(a,b)
        r=exceptional(D,C)
        n=colour_check(a,b,D,C)
        m=0
        count=0
        for ratio in sorted(r):
            w=numerical(a,b,P,ratio)
            if w is not None:
                count+=1;m+=w
        assert (len(r),count)==((487,402),(495,414),(501,426))[index]
        print(a,b,len(r),count,n,m,flush=True)
if __name__=='__main__':run()
