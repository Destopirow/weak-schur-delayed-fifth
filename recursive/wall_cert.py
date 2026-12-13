"""Independent, pure Python endpoint bound formula builder.
Only sound implication needed: any genuine N-colouring extends to this formula.
The SAT choices for auxiliary bits may be non-canonical.  Give them the
intended truthful values in the extension argument.
"""
from pathlib import Path
from itertools import combinations
import json,sys
C=range(5)
class CNF:
 def __init__(self,N,L,shape=None):
  if not (1<=L and 4*L<N<=650):raise ValueError('window')
  self.N=N;self.L=L;self.V=V=[*range(1,2*L+1),*range(N-L+1,N+1)]
  self.top=0;self.f=[];self.names={};self.rows=set();self.pairset=set()
  def v(x,c):return self.v(x,c)
  for x in V:
   self.f.append([v(x,c) for c in C])
   for c,e in combinations(C,2):self.f.append([-v(x,c),-v(x,e)])
   if x<=2*L:
    for c in range(1,5):self.f.append([-v(x,c)]+[v(y,c-1) for y in range(1,x)])
   for y in V:
    if x<y and x+y in V:
     for c in C:self.f.append([-v(x,c),-v(y,c),-v(x+y,c)])
  B=650-N
  # At most B deficit tokens over all five colours. A solution with true
  # counts 130-d_c chooses exactly d_c tokens in row c.
  self.tokens=[[self.new() for _ in range(B)] for _ in C]
  all_tokens=[]
  for a in self.tokens:
   all_tokens.extend(a)
   for e,g in zip(a,a[1:]):self.f.append([e,-g])
  self.atleast([],[-e for e in all_tokens],4*B)
  if shape is not None:
   if len(shape)!=5 or any(d<0 for d in shape) or sum(shape)!=B:raise ValueError('deficits')
   for c in C:
    for j,t in enumerate(self.tokens[c]):self.f.append([t if j<shape[c] else -t])
 def new(self):
  self.top+=1;return self.top
 def id(self,key):
  if key not in self.names:self.names[key]=self.new()
  return self.names[key]
 def v(self,x,c):
  if c not in C or x not in self.V:raise ValueError(('off window',x,c))
  return self.id(('v',x,c))
 def pair(self,x,d,a,b):
  k=(x,d,a,b)
  z=self.id(('pair',)+k)
  if k not in self.pairset:
   self.pairset.add(k)
   self.f.extend([[-z,self.v(x,a)],[-z,self.v(x+d,b)]])
  return z
 def atleast(self,guards,bits,k):
  if k<=0:return
  if k>len(bits):self.f.append([-x for x in guards]);return
  # one-way recurrence "at least j of first i" -> (at least j of
  # first i-1) OR (ith and at least j-1 of first i-1).
  prev=[]
  for x in bits:
   row=[]
   for j in range(min(len(prev)+1,k)):
    z=self.new();row.append(z)
    start=[-z]+([prev[j]] if j<len(prev) else [])
    self.f.append(start+[x])
    if j:self.f.append(start+[prev[j-1]])
   prev=row
  self.f.append([-x for x in guards]+[prev[k-1]])
 def holes(self,d,c,right,r):
  return [self.id(('hole',d,c,right,r,j)) for j in range(2)]
 def row(self,d,c,right):
  k=(d,c,right)
  if k in self.rows:return
  if d not in range(1,self.L+1) or c not in C or right not in (0,1):raise ValueError('row')
  self.rows.add(k)
  h=[-z for r in C if r!=c for z in self.holes(d,c,right,r)]
  beta=[self.v(2*d,c)]+[self.v(self.N+1-i if right else i,c) for i in range(1,d+1)]
  # beta + D(c) >= 2 + sum of selected holes at this row.
  self.atleast([self.v(d,c)],beta+self.tokens[c]+h,2+len(h))
 def test(self,t):
  d,c,right,r,h=t
  self.row(d,c,right)
  if r not in C or r==c or h in (0,d) or not (d-self.L<=h<=self.L):raise ValueError(('test',t))
  a,b=(c,r) if right else (r,c)
  # For x in P={x: chi(x)=a, chi(x+d)=b}, examine chi(x+h).
  # With chi(|h|)=a,chi(|h-d|)=b it avoids a,b except at
  # x = |h|-min(0,h), |h-d|-min(d,h), respectively.
  E=set(range(1,1-h))|set(range(self.N+1-h,self.N+1-d))
  E.update([abs(h)-min(0,h),abs(h-d)-min(d,h)])
  exceptions=[self.pair(x,d,a,b) for x in sorted(E) if 1<=x<=self.N-d]
  g=[self.v(d,c),self.v(abs(h),a),self.v(abs(h-d),b)]
  self.atleast(g,self.holes(d,c,right,r)+exceptions,2)
 def allrows(self):
  for d in range(1,self.L+1):
   for c in C:
    for i in (0,1):self.row(d,c,i)
 def dimacs(self,path):
  with Path(path).open('w') as f:
   print('p cnf',self.top,len(self.f),file=f)
   for cl in self.f:print(*cl,0,file=f)
def read(path):
 doc=json.loads(Path(path).read_text())
 a=CNF(doc['N'],doc['L'],doc.get('shape'))
 a.allrows()
 for t in doc['tests']:a.test(t)
 return a
if __name__=='__main__':read(sys.argv[1]).dimacs(sys.argv[2])
