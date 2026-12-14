"""Verify the exact spectrum and two non-nesting phenomena, stdlib only."""
import json
from pathlib import Path
from itertools import combinations
d=json.loads(Path('component.json').read_text())
F={int(i):c for i,c in d['frozen'].items()}
D={i:{c} for i,c in F.items()}|{int(i):set(t) for i,t in d['movable'].items()}
W=[-1]+[int(c) for c in d['normal']]
proof=json.loads(Path('witnesses.json').read_text())
def ap(a,g,k):return tuple(range(a,a+g*k,g))
def runs(k):
 for g in range(1,206//(k-1)+1):
  for a in range(1,208-(k-1)*g):
   I=ap(a,g,k)
   for c in set.intersection(*(D[x] for x in I)):yield I,c
def mono(w,I):return len({w[i] for i in I})==1
def check(w):
 assert all(w[x] in D[x] for x in range(1,208))
 assert all(w[i]!=w[j] or w[i]!=w[i+j] for i in range(1,208) for j in range(i+1,208-i))
def value(w):
 for k in range(37,10,-1):
  if any(mono(w,I) for I,c in runs(k)):return k
 raise AssertionError
def word(edits):
 w=W[:]
 for i,c in edits:
  assert i not in F and w[i]==W[i] and c!=W[i];w[i]=c
 check(w);return w
def cube(edits):
 for k in range(len(edits)+1):
  for subset in combinations(edits,k):word(subset)
def path(edits):
 cube(edits);return [value(word(edits[:i])) for i in range(len(edits)+1)]
A,B,C=ap(38,4,37),ap(47,4,21),ap(101,4,21)
assert all(F[i]==3 for i in range(193,204))
assert not list(runs(38)) and list(runs(37))==[(A,0)]
assert list(runs(36))==[(A[:-1],0),(A[1:],0)] and F[38]==F[182]==0
assert value(W)==37
def packing(k,pairs):
 S=[ap(a,g,k) for a,g in pairs]
 assert all(mono(W,I) for I in S)
 assert len(set().union(*S))==k*len(S)
packing(12,[(134,4),(125,4),(86,4),(47,4),(38,4),(99,2)])
packing(14,[(129,4),(94,4),(47,4),(38,4),(101,2)])
packing(21,[(101,4),(47,4),(38,4)])
T=[A[:20],A[-20:],ap(38,8,20)]
assert all(mono(W,I) and set(I).isdisjoint(B+C) for I in T)
assert not (set.intersection(*(set(I) for I in T))-F.keys())
assert set(map(int,proof))==set(range(11,38))-{36}
for k in range(11,38):
 if k==36:continue
 L=[(int(i),c) for i,c in proof[str(k)].items()]
 assert len(L)==(6 if k==11 else 5 if k<=13 else 4 if k<=19 else 3 if k==20 else 1 if k<=35 else 0)
 cube(L);assert value(word(L))==k
print('spectrum and exact edit distances verified')
S=path([(102,2),(87,2),(125,3),(138,2),(58,2)])
T=path([(82,2),(134,3),(87,2),(141,2),(111,2),(86,3),(138,2)])
assert S[3:]==[20,16,14] and T[5:]==[12,12,11]
print('two tight detour paths',S,T)
