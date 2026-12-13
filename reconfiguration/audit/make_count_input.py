"""Rebuild the projected colored-hypergraph count instance."""
import argparse
import json
from pathlib import Path

parser=argparse.ArgumentParser()
parser.add_argument('--pair',choices=('22','23','32','33'))
args=parser.parse_args()
d=json.loads((Path(__file__).resolve().parents[1]/'component.json').read_text())
F={int(i):v for i,v in d['frozen'].items()}
D={int(i):set(v) for i,v in d['movable'].items()}
allD=D|{i:{c} for i,c in F.items()}
order=sorted(D)
pos={i:a for a,i in enumerate(order)}
terms=set()
for a in range(1,208):
    for b in range(a+1,208-a):
        trip=(a,b,a+b)
        for c in set.intersection(*(allD[i] for i in trip)):
            t=tuple((pos[i],c) for i in trip if i in D)
            if len(t)<2:raise ValueError(t)
            terms.add(t)
print(len(D),len(terms))
override={} if not args.pair else {192:int(args.pair[0]),204:int(args.pair[1])}
print(' '.join(str(1<<override[i] if i in override else sum(1<<c for c in D[i])) for i in order))
for t in sorted(terms):
    print(str(len(t))+' '+' '.join(f"{i} {c}" for i,c in t))

if args.pair:
    normal=d['normal']
    print(' '.join(str(-1 if i in override else int(normal[i-1])) for i in order))
