"""Extract only the primitive 5/7/9 rays; other forms built in q30full.cc."""
from pathlib import Path
import json,math,collections
from itertools import combinations
A=json.loads(Path('out/nearpack.json').read_text())
assert sum(n for _,n,_ in A)==192817
R=[]
cnt=collections.Counter()
for packet,n,w in A:
 cnt[tuple(map(len,packet))]+=n
 if len(packet)==1:
  if packet==[[1]]:continue
  S=packet[0]
  assert S==sorted(set(S)) and S[0]>0 and math.gcd(*S)==1 and len(S) in (5,7,9)
  R.append(S)
 elif len(packet)==9:
  assert packet==[[1]]*9 and '0' not in w
 elif len(packet)==2:
  assert packet==[[1],[4,8,10,16,21,32]]
 else:assert packet==[]
print(cnt)
assert len(R)==1892
Path('out/pack-rays').write_text(''.join(' '.join(map(str,[len(S)]+S))+'\n' for S in R))
