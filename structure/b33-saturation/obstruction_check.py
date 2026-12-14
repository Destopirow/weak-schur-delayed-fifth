"""Independent dual check for the obstruction list, with arbitrary cardinalities.
All branches use exact resolution or exhaustive Boolean splitting."""
from pathlib import Path
from itertools import combinations
from collections import Counter
def parse(path,skip):
    lines=Path(path).read_text().splitlines()
    if skip:assert int(lines.pop(0))==len(lines)==136
    rows=[]
    for line in lines:
        L=list(map(int,line.split()))
        if skip:assert L.pop(0)==len(L)
        assert L==sorted(set(L)) and 1<=L[0]<=L[-1]<=207
        rows.append(frozenset(L))
    assert len(rows)==len(set(rows));return rows
S=parse('all.in',True)
obs=parse('minimal-obstructions.txt',False)
for e in obs:
    assert all(a+b not in e for a,b in combinations(e,2))
    assert not any(e<=s for s in S)
    for x in e:assert any(e-{x}<=s for s in S)
V=set(range(1,208));K=set.intersection(*(set(s) for s in S))
single={next(iter(e)) for e in obs if len(e)==1}
assert single==V-set().union(*S)
T=V-K-single
# The first block below consists of all the clauses of a monotone CNF:
# positives demand noncontainment in any S, negatives forbid triples and
# all listed nonsingleton obstructions. Core K can be dropped without
# affecting noncontainment, and cannot introduce a new conflict.
pos={sum(1<<x for x in T-s) for s in S}
neg={sum(1<<x for x in e) for e in obs if len(e)>1}
neg|={sum(1<<x for x in (a,b,a+b)) for a,b in combinations(T,2) if a+b in T}
calls=0
def prove(p,q):
    global calls
    calls+=1
    if 0 in p or 0 in q:return True
    assert p and q
    a=min(p,key=int.bit_count);b=min(q,key=int.bit_count)
    if a.bit_count()==1:x=a
    elif b.bit_count()==1:x=b
    else:
        x=max((z for z in T if (a|b)>>z&1),key=lambda z:sum(w>>z&1 for w in p)*sum(w>>z&1 for w in q))
        x=1<<x
    return prove({w for w in p if not w&x},{w&~x for w in q}) and prove({w&~x for w in p},{w for w in q if not w&x})
if __name__=='__main__':
 print('supports',len(T),'required',len(pos),'forbidden',len(neg),flush=True)
 assert prove(pos,neg)
 print('MINIMAL_OBSTRUCTION_TABLE_VERIFIED',sorted(Counter(map(len,obs)).items()),'calls',calls,flush=True)
