"""Count every C++ enumerator record and verify the analytic uniform filter."""
from collections import Counter
from pathlib import Path
from sys import argv
from hashlib import sha256

source,prefix=map(Path,argv[1:3])
F=prefix.with_suffix('.fixed')
P=prefix.with_suffix('.pencil')
h=sha256()
stats=Counter()
with source.open('rb') as source,F.open('wb') as f,P.open('wb') as p:
    for row in source:
        assert row.endswith(b'\n')
        h.update(row)
        fields=row.split()
        if fields[0]!=b'F':
            assert len(fields)==33
            f.write(row)
            stats['fixed']+=1
            continue
        r,s,mode,left,rank,*arms=map(int,fields[1:])
        assert 0<=r<=s<=1 and 0<=mode<=3 and left in (0,2)
        assert len(arms)%4==0
        links=list(zip(arms[::4],arms[1::4],arms[2::4],arms[3::4]))
        if mode==0 and left==0 and len(links)==9 and all(i<9<=j<18 for i,j,a,b in links):
            assert len({i for i,j,a,b in links})==len({j for i,j,a,b in links})==9
            ab={(a,b) for i,j,a,b in links}
            if len(ab)==1 and ab.pop() in ((0,2),(1,1),(2,0)):
                stats['uniform']+=1
                continue
        assert rank==3,(r,s,mode,left,rank,arms)
        p.write(row)
        stats['line']+=1
print(dict(stats),'input',h.hexdigest())
for target in (F,P):print(target.name,sha256(target.read_bytes()).hexdigest())
