"""Compare all clauses after stable in-row duplicate removal."""
from itertools import zip_longest
from pathlib import Path
import sys
pair=tuple(map(Path,sys.argv[1:]))
with pair[0].open('rb') as native,pair[1].open('rb') as other:
    A=native.readline().split()
    B=other.readline().split()
    assert A==B==[b'p',b'cnf',b'401932',b'1416807'],(A,B)
    num=duplicates=0
    for u,v in zip_longest(native,other):
        assert u and v
        num+=1
        a=u.split();b=v.split()
        assert a[-1]==b[-1]==b'0' and b'0' not in a[:-1] and b'0' not in b[:-1]
        r=list(dict.fromkeys(b))
        assert a==r,(num,a,b,r)
        duplicates+=len(b)-len(r)
    assert num==1416807 and duplicates==1226
    print('INDEPENDENT_CNF_IDENTICAL_AFTER_DUPLICATE_REMOVAL',num,duplicates)
