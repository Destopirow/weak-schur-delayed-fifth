from dyads import *
from functools import lru_cache
def ap(a,b,c):
 return 2*a==b+c or 2*b==a+c or 2*c==a+b
bits=[1<<j for j in range(10)]
mask={b:sum(1<<i for i in range(1024) if not i&b) for b in bits}
def table(M):
 T=[0]*1024
 for m in M:T[m&1023]|=1<<(m>>10)
 for b in bits:
  for x in range(1024):
   if x&b:T[x]|=T[x^b]
 for i,v in enumerate(T):
  for b in bits:v|=(v&mask[b])<<b
  T[i]=v
 return T
def minimal(M):
 T=table(M)
 Z=[]
 for i,v in enumerate(T):
  for b in bits:
   if i&b:v&=~T[i^b]
   v&=~((T[i]&mask[b])<<b)
  while v:
   k=v&-v;v-=k;Z.append(i+((k.bit_length()-1)<<10))
 return Z
@lru_cache(None)
def raw(X,y=0):
 p={d:k for k,L in enumerate(palette(X)) for d in L}
 pairs=[[(j-i,p[x-X[j]]) for j in range(i) if not y or not ap(X[j],x,y)] for i,x in enumerate(X)]
 D=[]
 def rec(i,w,m,t):
  if i==10:D.append((m,t));return
  for c in (0,1,2):
   if any(r==c and w[j]==c for j,r in pairs[i]):continue
   rec(i+1,w+[c],m+((c==0)<<i),t+((c==1)<<i))
 rec(0,[],0,0)
 return D
@lru_cache(None)
def cols(X,b,y):
 K={m:[] for m,t in raw(X,y)}
 for m,t in raw(X,y):K[m].append(t if b==1 else (1023^(m|t)))
 return K
@lru_cache(None)
def data(X,b,y=0):
 D=cols(X,b,y);T=cols(X,b,2*y)
 allow=0 if not y else sum(1<<i for i,x in enumerate(X) if ap(x,y,2*y))
 M=set()
 for m,slots in D.items():
  for n,slots2 in T.items():
   if any(not t&u&~allow for t in slots for u in slots2):M.add(m|(n<<10))
 return tuple(minimal(M))
visits={}
def hit(U,V,R=(0,0,0,0)):
 if id(V) not in visits:visits[id(V)]=(V,table(V))
 T=visits[id(V)][1]
 for t in U:
  x=t&1023;y=t>>10
  if T[1023^(x&~R[0]|y&~R[2])]>>(1023^(x&~R[1]|y&~R[3]))&1:return True
 return False
def area(X):
 C={}
 for i in [1,2]:
  for j in [1,2]:
   for a,b,r in [(i,j,2),(2*i,-j,1),(-i,2*j,1)]:
    for k,x in enumerate(X):
     g=gcd(a,b,r*x)
     L=C.setdefault((a//g,b//g,r*x//g),[0]*4)
     L[2*(i-1)+j-1]|=1<<k
 return C
if __name__=='__main__':
 for X in E:
  for b in (1,2):
   Z=data(X,b)
   C=area(X)
   print(X[-1],b,len(Z),'generic',hit(Z,Z),'crosslines',len(C),[k for k,R in C.items() if hit(Z,Z,R)],flush=True)
   A=[(str(t),len(data(X,b,t))) for t in special(X) if valid(X,b,[t,2*t]) and hit(data(X,b,t),Z)]
   print('special',A,flush=True)
