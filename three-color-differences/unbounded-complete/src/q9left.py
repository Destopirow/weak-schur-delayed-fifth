"""Verify complete 30-position survivors having the translated
packet on the left. Orient at the right for q9right.check()."""
from q9right import check
import sys
def left(row):
 r,a,b,*V=row
 assert len(V)==len(set(V))==30 and 0==min(V)==V[0] and max(V)==V[1]
 return check([r//10000,a,b,V[0],V[1],*(V[1]-x for x in V[2:])])
if __name__=='__main__':
 n=s=m=0
 for l in open(sys.argv[1]):
  v=left(list(map(int,l.split())))
  n+=1;s+=v;m=max(m,v)
  if n%100==0:print(n,s,m,flush=True)
 print(n,s,m,flush=True)
