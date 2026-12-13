"""Canonical positive-vertex types of matched ten-packets."""
from itertools import permutations,combinations,product
from collections import Counter
from matchpack import classify
from pathlib import Path
def types():
 E=list(combinations(range(10),2));counts=Counter();fail=Counter()
 for line in open('logs/tenfull'):
  if not line.startswith('candidate'): continue
  w=line.split()[-1]
  c=dict(zip(E,map(int,w)))
  if any(c[i,j]==c[i,k]==c[j,k] for i,j,k in combinations(range(10),3)):
   g=classify(w)
   assert not g or g in [((9,10,11,12,13,14,15,16,17,18),),((9,10,12,13,14,15,16,17,18,20),)]
   fail[g]+=1;continue
  t={i:j for (i,j),x in c.items() if not x}
  K=[]
  for i in range(10):
   if i in t.values():continue
   loc=[i]
   while loc[-1] in t:loc.append(t[loc[-1]])
   assert len(loc)%2==0
   K.append(tuple(loc))
  vals=[];order=sorted(map(len,K))
  for p in permutations(K):
   if list(map(len,p))!=order:continue
   a=sum(p,())
   v=''.join(str(c[tuple(sorted((a[i],a[j])))]) for i,j in E)
   vals.append(v)
   vals.append(v.translate(str.maketrans('12','21')))
  counts[tuple(order),min(vals)]+=1
 print('canonical types',len(counts),sum(counts.values()),fail,flush=True)
 return counts
def inspect(L,w):
 edges=[(i,j,int(c)) for (i,j),c in zip(combinations(range(10),2),w)]
 words=[]
 for a in product(range(3),repeat=10):
  if all(a[i]!=c or a[j]!=c for i,j,c in edges):
   words.append(tuple(sum(1<<i for i,t in enumerate(a) if t==c) for c in range(3)))
 if not words:print(*L,0);return words
 print(*L,len(words),[min(m[k].bit_count() for m in words) for k in range(3)],[max(m[k].bit_count() for m in words) for k in range(3)])
 return words
if __name__=='__main__':
 T=types()
 with open('out/ten-types','w') as f:
  for (L,w),n in sorted(T.items()):
   print(','.join(map(str,L)),w,n,file=f)
   inspect(L,w)
