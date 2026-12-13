from packetrank import *
from tenchain import clique
def analyze(i,L,w):
 A,P,U,R=single(L,w)
 F={a:set() for a,t in U};E=defaultdict(list)
 for (a,z),(b,y) in combinations(U,2):
  C=set()
  if check(A,P,[z,y],C):
   F[a].add(b);F[b].add(a)
  else:
   for t in C:E[t].append((a,b))
 K=len(clique(F,F));S=sorted(set(R)|set(E));hard=[];top=K
 dist=Counter()
 for t in S:
  if len(L)==2 and not single(L,w,(abs(t[1]),abs(t[0])),set())[0]:continue
  F1={a:v.copy() for a,v in F.items()}
  for a,b in E[t]:
   F1[a].add(b);F1[b].add(a)
  k=len(clique(F1,F1))+len(R[t]);dist[k]+=1
  if k>=15:hard.append(t)
  top=max(top,k)
 print(i,len(U),K,len(S),len(hard),top,dist.most_common(4),flush=True)
 return U,R,F,E,hard
def numeric(L,w,t,allowed=None):
 A,P,U,R=single(L,w,(abs(t[1]),abs(t[0])),allowed)
 if len(U)<15:return len(U)
 F={a:set() for a,z in U}
 for (a,z),(b,y) in combinations(U,2):
  if check(A,P,[z,y],None): F[a].add(b);F[b].add(a)
 return len(clique(F,F))
if __name__=='__main__':
 st=monotonic()
 for i,L,w in rows():
  if len(L)<2:continue
  U,R,F,E,hard=analyze(i,L,w)
  if len(L)==2:
   V=set(a for a,z in U)
   print('cases',i,Counter(numeric(L,w,t,V|set(R[t])) for t in hard),round(monotonic()-st,3),flush=True)
