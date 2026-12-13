"""Combine weighted independent-set polynomials and verify six-spine distances."""
import json
from pathlib import Path
from collections import Counter
def one(mode):
 R={}
 for w in Path(f'out/middleweight{mode}').read_text().splitlines():
  label,lo,hi,*coeff=w.split();lo=int(lo);hi=int(hi);coeff=list(map(int,coeff))
  assert len(coeff)==hi-lo+1 and coeff[0]>0 and coeff[-1]>0 and min(coeff)>=0
  R[label]=Counter(dict(zip(range(lo,hi+1),coeff)))
 return R
def calc():
 data=json.loads(Path('out/middlepoly.json').read_text())
 N=data['normal'];S=data['S'];P=['00110','02110','02100','02101','02001','12001']
 assert len(N)==197 and all(sum(x!=y for x,y in zip(p,q))==abs(i-j) for i,p in enumerate(P) for j,q in enumerate(P))
 H=one(5);B={p:sum(H[p].values()) for p in P}
 assert set(H)==set(P) and sum(B.values())==5811834458136097782
 print('order',P);print('fibres',list(B.values()))
 ans=dict(special=S,spine=P,sizes=B,labels={},distance={})
 for c in range(5):
  Z=one(c);T=Counter()
  for p in P:
   assert sum(Z[p].values())==B[p]
   h=sum(v==c for i,v in enumerate(N) if i not in S)+p.count(str(c))
   for k,m in Z[p].items():T[h+k]+=m
  assert min(T.values())>0 and len(T)==max(T)-min(T)+1
  print('label',c,min(T),max(T),T[min(T)],T[max(T)])
  ans['labels'][c]=dict(sorted(T.items()))
 for i,p in enumerate(P):
  T=Counter()
  for j,q in enumerate(P):
   for k,m in H[q].items():T[k+abs(i-j)]+=m
  assert T[0]==1 and min(T.values())>0 and len(T)==max(T)+1
  print('ecc',p,max(T),'far',T[max(T)],'sum distance',sum(k*m for k,m in T.items()))
  ans['distance'][p]=dict(sorted(T.items()))
 Path('out/middledist.json').write_text(json.dumps(ans,indent=1)+'\n')
if __name__=='__main__':calc()
