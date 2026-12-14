"""Emit the 125 refined terminal instances (146 with --baseline)."""
import argparse, contextlib, io, json
from collections import Counter
from itertools import combinations
from verify_global import test_bands
def d4q(s):
    p=4*s-2
    if s==1:
        return [{q,q+2} for q in range(3,120,2)]+[{121,123,125}]
    return [{1,3,p-3,p-1},{1,p-1,p+1},{5,11} if s==2 else {3,p-3,p+3}]+[
        {x,244-x,x+p,244-x+p} for x in range(123-2*s,122,2)]
def make(d,a,extra=(),Q=None):
    n=a+59*d
    A=set(range(a,n+1,d))
    if Q is None:
        C=A|set(extra)
    else:
        B={a-4}
        for x,y in combinations(sorted(Q),2):
            B.update((x+y,y-x))
        C=Q|(set(range(2,n+1,4))-B)
        assert A<=C
    assert not any(x+y in C for x,y in combinations(sorted(C),2))
    return {"step":d,"start":a,"length":n,"fifth_colour":sorted(C),
            "induced_old_vertices":sorted(set(range(1,n+1))-C)}
def instances(baseline=False):
    out=[make(4,4*s+2,Q=Q) for s in range(1,8) for Q in d4q(s)]
    assert len(out)==105
    with contextlib.redirect_stdout(io.StringIO()):
        survivors=test_bands()
    for (d,a),L in survivors.items():
        if d!=8: out.extend(make(d,a,X) for X in L)
    assert len(out)==146
    assert len({(r["step"],r["start"],tuple(r["fifth_colour"])) for r in out})==146
    if not baseline:
        out=[r for r in out if not ((r["step"],r["start"]) in {(4,26),(4,30),(5,12)})]
        assert Counter(r["step"] for r in out)=={4:90,5:14,7:21}
    return out

if __name__=="__main__":
    assert __debug__, "run without -O"
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline",action="store_true")
    print(json.dumps(instances(p.parse_args().baseline),indent=2))
