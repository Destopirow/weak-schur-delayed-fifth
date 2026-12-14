"""Replay the length-260 exclusions and check the step-five packet holes."""
from hashlib import sha256
from pathlib import Path
from verify_global import families, induced
from export_tests import d4q

def test_d5():
    a,d=12,5
    A=set(range(a,a+60*d,d))
    expected={(2,3,4,11):(-1,2),(3,4,6):(-1,1)}
    F=families(a,d)
    assert set(F)==set(expected)
    for X in F:
        C=A|set(X)
        assert not any(d*i in C for i in range(1,62))
        assert max(abs(5*j+1) for j in range(-61,62))<=a+59*d
        left,right=tuple(j for j in range(-61,62) if abs(5*j+1) in C)
        assert (left,right)==expected[X]
        if (left,right)==(-1,2):
            left,right=-right,-left
        x,y=-4*left-1,4*right+1
        A4=range(6,247,4)
        assert (x,y) in {(7,5),(3,5)} and 2*x in A4 and 2*y in A4
        assert abs(x-y)==2 and abs(x-y) not in A4
    print("step-five packets excluded:",len(F))

def test_260(path='groups65.txt'):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()=='aa6ea04ff4fe861f6d6622416d881bd647002b61d5556c7321448b7a683c5434'
    rows=[(int(n),Z) for n,Z in (L.split() for L in raw.decode('ascii').splitlines())]
    assert len(rows)==7 and sum(n for n,Z in rows)==574939
    G=[{4*i:int(c,16) for i,c in enumerate(Z,1)} for n,Z in rows]
    X=set(range(4,261,4))|set(range(1,260,2))
    total=mx=cnt=0
    for s in range(1,8):
        for q in d4q(s):
            if s<=4 and max(q)<123:continue
            for g in G:
                t,ok=induced(X-q,g,30000)
                assert ok is False
                total+=t;mx=max(mx,t);cnt+=1
    print('W65-260',cnt,total,mx)
    assert (cnt,total,mx)==(259,1136912,19102)

if __name__=="__main__":
    assert __debug__, "run without -O"
    test_d5()
    test_260()
