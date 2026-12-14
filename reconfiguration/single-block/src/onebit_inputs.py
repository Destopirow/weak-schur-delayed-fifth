from oneblock import U,D,B
import json
from pathlib import Path
f={int(k):v for k,v in json.loads(Path('out/component.json').read_text())['frozen'].items()}
assert B==tuple(sorted(x for x,c in f.items() if c==1))
for cutoff in [0,4]:
 with open(f'out/onebit-{cutoff}.in','w') as file:
  print(len(U),*U,file=file);print(cutoff,file=file)
  if cutoff:
   for c in [0,2,3,4]:
    a=sorted(x for x in f if f[x]==c);assert set(a)<=set(U)
    print(len(a),*a,file=file)
