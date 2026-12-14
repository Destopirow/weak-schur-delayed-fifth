"""Rebuild the exact 104-line terminal manifest from Refinement 1."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from export_tests import instances

def terminal_manifest():
    rows=[]
    for r in instances():
        d,a,n=r['step'],r['start'],r['length']
        if 248<=n<=259: continue
        normal=d==4 and a>=6 and a%4==2
        C=r['fifth_colour']
        O=r['induced_old_vertices']
        progression=set(range(a,n+1,d))
        P=tuple(x for x in C if (x%2 if normal else x not in progression))
        B=[x for x in O if x%4==2] if normal else []
        rows.append((not normal,d,a,n,P,B,O))
    rows.sort()
    assert Counter(d for _,d,*x in rows)=={4:69,5:14,7:21}
    assert len({tuple(o) for *_,o in rows})==104
    def f(y): return ','.join(map(str,y)) or '-'
    payload=''.join(f'{d} {a} {n} {f(q)} {f(b)} {f(o)}\n' for _,d,a,n,q,b,o in rows)
    assert len(payload)==85725 and sha256(payload.encode('ascii')).hexdigest()=='01c5ef9ef2e871f8551b2d4c7b1717cc766b053fad22990dcb68662709539568'
    return payload

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    saved=Path(__file__).with_name('terminal-tests-104.txt').read_bytes()
    payload=terminal_manifest()
    assert saved==payload.encode('ascii')
    print(payload,end='')
