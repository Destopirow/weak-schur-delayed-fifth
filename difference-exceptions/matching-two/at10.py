"""Ten-point three-anchor geometry, at most two old forest matching edges.
Exploratory discrete test for 8+1 then 8+2 extension types.
"""
from pathlib import Path
import json
from itertools import combinations,product
from collections import Counter
def bases():
 for data,pal in json.loads((Path(__file__).resolve().parent.parent/'8-tables.json').read_text()):
  X=tuple(data);Z=set(pal)
  p={b-a:int(b-a not in Z) for a,b in combinations(X,2)}
  yield (X,tuple(p.values())),p
def stars(X,p):
 for row in product((0,1,2),repeat=len(X)):
  # A monochromatic triangle at t and a,b in X implies t is
  # a midpoint or an exterior continuation. Enforce all of them.
  cand=None
  for i,j in combinations(range(len(X)),2):
   if row[i]<2 and row[i]==row[j]==p[X[j]-X[i]]:
    a,b=X[i],X[j];r={a+b,4*a-2*b,4*b-2*a}
    cand=r if cand is None else cand&r
    if not cand:break
  else:yield row,cand
def valid(X,p,extra):
 # p maps reference fresh differences. extra encodes all other
 # oriented pair columns, with 2 for old (unlabelled).
 Y=sorted(X);D=[set(i for i,v in p.items() if v==c) for c in range(2)]
 S=set()
 for x,y,c in extra:
  if x>y:x,y=y,x
  if c==2:S.add(y-2*x)
  else:D[c].add(y-x)
 if len(S)>3:return
 for s in sorted(S):
  B={x+s for x in Y}
  if min(B)<=0:return
  D.append(B)
 if sum(map(len,D))!=len(set.union(*D)):return
 if any(a+b in A for A in D for a,b in combinations(A,2)):return
 return D
