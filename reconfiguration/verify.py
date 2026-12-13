"""Connected component containing Rowley's and Vicenzi et al.'s 207 examples.
All positions in this script are 1-based; colours 0,...,4. No SAT calls.
The proposed frozen subset is checked, not assumed to be maximal."""
import itertools,json,functools,time
from pathlib import Path
from collections import Counter
N=207
ROOT=Path(__file__).resolve().parent
M=[2,3,42,46,50,52,57,58,62,63,67,70,71,74,75,78,79,82,83,86,87,90,91,94,95,98,99,102,103,106,107,111,117,121,122,125,126,129,130,133,134,137,138,141,142,145,146,149,150,153,154,157,158,161,165,166,171,176,179,180,192,204]
F=sorted(set(range(1,N+1))-set(M))
R=[-1]+list(map(int,''.join((ROOT/'data/rowley-207.txt').read_text().split())))
V=[-1]*(N+1)
for i,C in enumerate(json.loads((ROOT/'data/vicenzi-207.json').read_text())['partition']):
 for x in C:V[x]=i
edges=[(i,j,i+j) for i in range(1,N+1) for j in range(i+1,N+1-i)]
LINK=[[] for _ in range(N+1)]
for i,j,k in edges:
 for x,y,z in [(i,j,k),(j,k,i),(k,i,j)]:LINK[x].append((y,z))
def vertices(bits):
 while bits:
  b=bits&-bits
  yield b.bit_length()-1
  bits^=b
def valid(w):
 return len(w)==N+1 and all(0<=c<5 for c in w[1:]) and all(not (w[i]==w[j]==w[k]) for i,j,k in edges)
def initial(x=0):
 D=[0]+[31]*N
 for i in F:D[i]=(31^(1<<R[i])) if i==x else (1<<R[i])
 return D
def propagate(D,units):
 while units:
  x=units.pop();a=D[x]
  for y,z in LINK[x]:
   if not(a&D[y]&D[z]):continue
   if D[y]!=a and D[z]!=a:continue
   t=z if D[y]==a else y
   D[t]^=a
   if not D[t]:return False
   if D[t].bit_count()==1:units.append(t)
 return True
nodes=0
def feasible(D,units):
 global nodes
 nodes+=1
 if not propagate(D,units):return None
 undecided=[i for i in range(1,N+1) if D[i].bit_count()>=2]
 if not undecided:return [-1]+[d.bit_length()-1 for d in D[1:]]
 x=min(undecided,key=lambda j:(D[j].bit_count(),j))
 for c in vertices(D[x]):
  E=D[:];E[x]=1<<c
  q=feasible(E,[x])
  if q:return q
 return None
def support():
 global nodes
 assert valid(R) and valid(V) and all(R[x]==V[x] for x in F)
 nodes=0;boundary={}
 for x in F:
  old=nodes
  assert not feasible(initial(x),[i for i in F if i!=x])
  boundary[x]=nodes-old
 print('No one-site escape on frozen coordinates. Nodes',nodes,'largest case',max(boundary.values()),flush=True)
 D=initial()
 assert propagate(D,F[:])
 print('Domains after direct propagation',Counter(x.bit_count() for x in D[1:]),flush=True)
 nodes=0;witness={}
 for x in M:
  for c in vertices(D[x]):
   E=D[:];E[x]=1<<c
   q=feasible(E,[x])
   if q:
    assert valid(q) and all(q[i]==R[i] for i in F)
    witness[(x,c)]=q
   else:D[x]^=1<<c
 assert all(D[x].bit_count()>=2 for x in M)
 print('Exact supports',Counter(x.bit_count() for x in D[1:]),'nodes',nodes,flush=True)
 return D,boundary,witness
def normalize(D):
 D=D[:];layers=[]
 while any(d.bit_count()>1 for d in D):
  forbid=[0]*(N+1)
  for i,j,k in edges:
   bad=D[i]&D[j]&D[k]
   for x in (i,j,k):forbid[x]|=bad
  layer=[]
  for x in M:
   if D[x].bit_count()>1 and D[x]&~forbid[x]:
    c=next(vertices(D[x]&~forbid[x]));D[x]=1<<c;layer.append((x,c))
  assert layer
  layers.append(layer)
 w=[d.bit_length()-1 for d in D]
 assert valid(w)
 print('Normal form in layers of sizes',list(map(len,layers)),flush=True)
 return layers,w
def compress(D):
 # A bit per mutable position. An edge (mask,c) forbids setting
 # all the variables in mask to c.  Domains are transposed into bitsets.
 B=[0]*5;I={x:1<<i for i,x in enumerate(M)}
 for x in M:
  for c in vertices(D[x]):B[c]|=I[x]
 E=set()
 for i,j,k in edges:
  m=I.get(i,0)|I.get(j,0)|I.get(k,0)
  for c in vertices(D[i]&D[j]&D[k]):
   assert m.bit_count()>=2;E.add((m,c))
 return tuple(B),tuple(sorted(E))
@functools.lru_cache(None)
def count(B,E):
 # B is restricted to currently present vertices, E is canonical,
 # active and duplicate-free. Isolated variables are independent.
 U=0
 for t in B:U|=t
 if not U:return 1
 connected=0
 for m,c in E:connected|=m
 ans=1
 if connected!=U:
  for x in vertices(U^connected):
   ans*=sum(t>>x&1 for t in B)
  if not connected:return ans
  return ans*count(tuple(t&connected for t in B),E)
 S=U&-U
 while True:
  old=S
  for m,c in E:
   if S&m:S|=m
  if S==old:break
 if S!=U:
  for T in (S,U^S):
   ans*=count(tuple(t&T for t in B),tuple((m,c) for m,c in E if T&m))
  return ans
 degree=[0]*len(M)
 for m,c in E:
  for i in vertices(m):degree[i]+=4-m.bit_count()
 x=1<<degree.index(max(degree))
 ans=0
 for colour,avail in enumerate(B):
  if not avail&x:continue
  b=[t&~x for t in B];e=set();ok=True
  for m,c in E:
   if m&x:
    if colour!=c:continue
    m^=x
    if not m:ok=False;break
    if m.bit_count()==1:
     b[c]&=~m
     if not any(t&m for t in b):ok=False;break
     continue
   e.add((m,c))
  if ok:
   e=tuple(sorted((m,c) for m,c in e if m&b[c]==m))
   ans+=count(tuple(b),e)
 return ans
def main():
 t=time.time();D,boundary,witness=support();layers,w=normalize(D)
 blocked={c:[[i,208-i] for i in F if i<104 and 208-i in F and R[i]==R[208-i]==c] for c in range(5)}
 assert all(blocked.values())
 B,E=compress(D)
 print('Reduced constraints',Counter(m.bit_count() for m,c in E),flush=True)
 result=count(B,E);print('Exact count',result,count.cache_info(),'time',time.time()-t,flush=True)
 cert=dict(frozen={x:R[x] for x in F},movable={x:list(vertices(D[x])) for x in M},layers=layers,normal=''.join(map(str,w[1:])),blocked_208=blocked,count=result,escape_nodes=boundary)
 if json.loads(json.dumps(cert))!=json.loads((ROOT/'component.json').read_text()):
  raise ValueError('reconstructed certificate differs')
 print('VERIFIED: component.json',flush=True)
if __name__=='__main__':main()
