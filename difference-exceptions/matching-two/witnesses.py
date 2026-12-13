"""Check both witnesses directly, including the old-edge matching size."""
from itertools import combinations
from pathlib import Path
import runpy

here=Path(__file__).resolve().parent
rowley=(here.parents[1]/'reconfiguration/data/rowley-207.txt').read_text()
def verify(word,shape,pattern,offsets,old_pairs):
    chi={x:int(c) for x,c in enumerate(''.join(word.split()),1)}
    assert all(not(chi[a]==chi[b]==chi.get(a+b)) for a,b in combinations(chi,2))
    starts=[x for x in chi if tuple(chi.get(x+h) for h in offsets)==pattern]
    assert starts==shape
    pairs=[(x,y) for x,y in combinations(starts,2) if chi[y-x] in pattern]
    assert pairs==old_pairs
    print(len(chi),starts,pairs)
verify(rowley,list(range(36,73,4)),(1,0,4),(0,54,55),[(36,72)])
e2=runpy.run_path(str(here.parent/'witness.py'))
verify(e2['WORD'],list(e2['STARTS']),e2['OLD'],e2['OFFSETS'],[(9,18),(10,20)])
