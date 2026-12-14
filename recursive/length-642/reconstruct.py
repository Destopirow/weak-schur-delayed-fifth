#!/usr/bin/env python3
"""Second construction of the extended projected clauses and existing base."""
from pathlib import Path
import json, sys
from audit_ledger import check,events_solved,N,L

# The already audited Peak library supplies the old endpoint base, variable
# book, counters and two-anchor checks. This file does not import canopy_cert.
from peak_cert import Peak

def add_projected(f,P,h,ig,requested,w):
    _,k=check(P,h,ig,requested,w)
    guards=[-f.v(abs(x-h),c) for x,c in P]
    alternatives=[f.v(x,c) for x,c in sorted(set(map(tuple,w)))]
    deficit=[]
    for c,m in requested:
        minimum=min(0,h)
        Q=tuple(sorted([(x-minimum,t) for x,t in P]+[(h-minimum,c)]))
        deficit.append(-f.hole(Q,m))
    z=f.hole(P,k)
    f.f.append(guards+alternatives+deficit+([z] if z is not None else []))

if __name__=='__main__':
    d=json.loads(Path(sys.argv[1]).read_text())
    assert (d['N'],d['L'])==(N,L)
    f=Peak(N,L)
    for row in d['pairs']:
        f.test(row)
    for P,h,ig,requested,w in d['tests']:
        P=tuple(map(tuple,P))
        if w is None:
            check(P,h,ig,requested,w)
            f.add(P,h,ig,requested)
        else:
            add_projected(f,P,h,ig,requested,w)
    assert f.top==401932 and len(f.f)==1416807
    f.dimacs(sys.argv[2])
    print("INDEPENDENT_EXTENDED_CNF_REBUILT",f.top,len(f.f))
