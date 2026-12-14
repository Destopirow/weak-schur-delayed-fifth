"""Redundancy certificates on the exact 104-line AP60 manifest.
Run as: python3 -B check81.py
Line numbers are one-based. No search, imports beyond the standard library,
or assumed SAT/UNSAT answers on any of the 104 instances.
"""
from itertools import combinations
from collections import Counter
from hashlib import sha256
import sys
import argparse
from pathlib import Path

# deleted source row: (retained row, b, epsilon)
MAP={
 67:(68,1,-1),
 74:(68,1,+1),76:(68,1,-1),78:(68,1,+1),79:(66,2,+1),
 86:(68,5,+1),87:(66,1,+1),88:(68,1,+1),89:(68,3,+1),
 90:(66,1,+1),91:(66,2,+1),92:(68,1,-1),93:(68,1,+1),
 94:(66,2,+1),95:(68,2,+1),96:(68,1,+1),97:(68,2,+1),
 98:(68,1,+1),99:(66,1,+1),100:(68,1,-1),101:(68,1,-1),
 102:(68,1,+1),103:(66,3,+1)
}

def parse(line):
    d,a,n,q,b,s=line.split()
    return int(d),int(a),int(n),tuple(map(int,q.split(b','))),set(map(int,s.split(b',')))

def check81(payload, verbose=True):
    if not __debug__:raise RuntimeError('Assertions required')
    assert sha256(payload).hexdigest()=='01c5ef9ef2e871f8551b2d4c7b1717cc766b053fad22990dcb68662709539568'
    lines=payload.splitlines(keepends=True)
    rows={j:parse(line)for j,line in enumerate(lines,1)}
    assert len(lines)==104 and len(MAP)==23
    assert {j for j,b,e in MAP.values()}=={66,68}
    assert not {66,68}&MAP.keys()
    count=Counter()
    for source,(target,b,eps) in MAP.items():
        d,a,n,Q,S=rows[source]
        e,c,m,R,T=rows[target]
        assert (e,c,m)==(4,2,238)
        H={0} if target==66 else {1,59}
        assert R==((1,)if target==66 else(5,237))
        assert d in (4,5,7) and eps in (-1,1)
        assert (2*b)%d
        f={4*k:d*k for k in range(1,60)}
        f.update({abs(4*i+1):abs(b+eps*d*i)for i in range(-59,60)if i not in H})
        assert set(f)==T and set(f.values())<=S and len(set(f.values()))==len(f)
        lost=[(i,abs(b+eps*d*i))for i in range(-59,60)if abs(b+eps*d*i)not in S]
        assert {i for i,x in lost}<=H
        assert all(x in Q or x>n for i,x in lost)
        edges=0
        for x,y in combinations(sorted(T),2):
            if x+y not in T:continue
            u,v,w=sorted((f[x],f[y],f[x+y]))
            assert 0<u<v<w<=n and u+v==w
            edges+=1
        count[target]+=1
        if verbose: print(source,'->',target,'step',d,'offset',b,'sign',eps,'lost',lost,'edges',edges)
    kept=b''.join(line for j,line in enumerate(lines,1)if j not in MAP)
    assert 81==len(kept.splitlines())==len(rows)-len(MAP)
    assert Counter(row[0]for j,row in rows.items()if j not in MAP)=={4:68,5:10,7:3}
    assert count=={68:16,66:7}
    assert len(kept)==57393 and sha256(kept).hexdigest()=='09c311fa2af55ff9b0b68e97cd045a5f8b85a8f689a0e10c0834c1d6454f4f7c'
    if verbose: print('pulled',count,'retained',len(kept.splitlines()),len(kept),sha256(kept).hexdigest())
    return kept

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest',type=Path,nargs='?',default=Path(__file__).with_name('terminal-tests-104.txt'))
    p.add_argument('--emit',action='store_true')
    args=p.parse_args()
    kept=check81(args.manifest.read_bytes(),not args.emit)
    if args.emit:sys.stdout.buffer.write(kept)
