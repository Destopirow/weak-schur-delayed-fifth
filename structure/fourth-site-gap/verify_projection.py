from pathlib import Path
import itertools
from collections import Counter
d=Path(__file__).resolve().parent
source=d
logs=(source/'reference/punctured-case-4').read_text().splitlines()
bins=[r.split() for r in logs if r.startswith('bin ')]
assert len(bins)==4
for case,r in enumerate(bins):
 q={i:(4 if i==4 else int(t,16).bit_length()-1)
    for i,t in enumerate(r[-1],1) if int(t,16).bit_count()==1 or i==4}
 # Enumerate literal triples directly in [208] and identify odd pairs.
 rows=[]
 for x in range(1,209):
  for y in range(x+1,209-x):
   t=(x,y,x+y);ev=[i//2 for i in t if not i%2];od=[(i+1)//2 for i in t if i%2]
   if len(ev)==1 and ev[0] in q:
    rows.append(tuple(-(5*(i-1)+q[ev[0]]+1) for i in sorted(od)))
 positive=[tuple(range(5*(i-1)+1,5*i+1)) for i in range(1,105)]
 expected=Counter(rows+positive)
 original=(source/'proof'/f'half-4-{case}.cnf').read_text().splitlines()[1:]
 native=Counter(tuple(map(int,x.split()[:-1])) for x in original)
 assert expected==native,(case,len(expected),len(original),len(native))
 print('INDEPENDENT_ODD_PAIR_FORMULA',case,len(original),len(native))
