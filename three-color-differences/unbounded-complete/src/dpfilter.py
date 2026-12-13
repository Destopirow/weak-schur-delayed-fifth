"""Remove the uniform nine-cross-path obstruction, retaining
all other affine families and all complete geometries."""
from collections import Counter
import sys
def uniform(L):
 if len(L)!=42 or L[3:5]!=['0','0']:return False
 i,j,a,b=(list(map(int,L[z::4])) for z in range(6,10))
 return (sorted(i)==list(range(9)) and sorted(j)==list(range(9,18))
         and min(a)==max(a) and min(b)==max(b) and a[0]+b[0]==2)
if __name__=='__main__':
 T=Counter();limit=int(sys.argv[3]) if len(sys.argv)>3 else 100000000
 with open(sys.argv[2]+'.fixed','w') as R,open(sys.argv[2]+'.pencil','w') as P:
  for z,l in enumerate(open(sys.argv[1])):
   if z>=limit:break
   assert l.endswith('\n')
   L=l.split()
   if L[0]=='F':
    if uniform(L):T['uniform']+=1;continue
    T['rank'+L[5]]+=1;P.write(l)
   else:
    assert len(L)==33
    T['fixed']+=1;R.write(l)
 print(T)
