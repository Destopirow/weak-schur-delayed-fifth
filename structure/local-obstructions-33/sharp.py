"""Check small explicit sharp instances for fixed interval/anchor size."""
from itertools import combinations
def test(A,C,k,n):
    B=set(A)
    assert sorted(B)==A and sorted(set(C))==C
    assert all(1<=x<=n for x in B|set(C))
    T=[(x,y,x+y) for x,y in combinations(sorted(B|set(C)),2) if x+y in B|set(C)]
    assert all(not set(t)<=B and not set(t)<=set(C) for t in T)
    def survives(D):
        E=[set(t)-D for t in T if set(t)<=B|D]
        return any(all(set(s)&e for e in E) for s in combinations(B,k))
    assert not survives(set(C))
    for x in C:assert survives(set(C)-{x})
    print('n',n,'anchors',len(B),'k',k,'obstruction',C,'triples',T)
if __name__=='__main__':
 if not __debug__: raise RuntimeError('Do not use -O for verification.')
 test([4,7,10,16]+list(range(55,146,3)),[11,14,17,20,23,26],2,145)
