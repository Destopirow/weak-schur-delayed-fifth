from itertools import combinations
from hashlib import sha256
from collections import Counter
def AP59(n):
    assert 202<=n<=231
    def row(d,a,X,tag):
        C=set(range(a,a+59*d,d))|X
        return tag,d,a,tuple(sorted(C)),tuple(i for i in range(1,n+1)if i not in C)
    yield row(1,58,set(),'diagonal')
    for a in range(n-118,102):
        yield row(1,a,{59},'low59')
    for a in range(120,n-57):
        if a<=161 and (a%2==0 or a<=130):yield row(1,a,{59,a-60},'pair59')
        if 121<=a:yield row(1,a,{59,60,a-61},'triple59')
    for y in range(65,74):
        X={62,63,y,y+61,y+125}
        yield row(1,y+64,X,'late62')
    yield row(2,61,{118,120,122},'odd61')
def checkmasks(n):
    data=list(AP59(n))
    counts=Counter(q[0]for q in data)
    payload=''
    for tag,d,a,S,T in data:
        C=set(S)
        assert C.isdisjoint(T) and C|set(T)==set(range(1,n+1))
        assert set(range(a,a+59*d,d))<=C
        assert not C&{x+y for x,y in combinations(S,2)}
        bans={z for x,y in combinations(S,2)for z in (x+y,y-x)if z!=x}
        unused=set(T)-bans
        assert not unused,(tag,a,sorted(unused))
        assert min(C)<=62 and len(C&set(range(1,102)))>=2
        assert C&set(range(2,131,2)) and len(C&set(range(2,203,2)))>=2
        assert not any(set(range(b,b+60*e,e))<=C for e in range(1,4)for b in range(1,n+1-59*e))
        for e in (1,2,3):
            D={z//e for z in C if z%e==0}
            if n>=69*e and (not D or min(D)>=60):
                assert len([i for i in D if i<=69])>=2
                if n>=73*e:assert len([i for i in D if i<=73])>=3
        payload+='%s %d %d %s %s\n'%(tag,d,a,','.join(map(str,S)),','.join(map(str,T)))
    assert len(data)==len(set(q[3]for q in data))
    digest=sha256(payload.encode('ascii')).hexdigest()
    if n==208:
        assert counts=={'diagonal':1,'low59':12,'pair59':21,'triple59':30,'late62':9,'odd61':1}
        assert len(payload)==54575 and digest=='50725a7a6927b9ca56c244e6b7419b7d3d94acdd06622ba26b904e6302e1ba9d'
    print(n,len(data),len(payload),digest)
    return payload

if __name__=='__main__':
    for n in range(202,232):checkmasks(n)
