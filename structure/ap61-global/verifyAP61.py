"""Standalone reconstruction of the four terminal CNFs from freshly
enumerated tables. No SAT solver, discovery script or pin log is read."""
from pathlib import Path
import hashlib,gzip,sys,os,tempfile,subprocess
from itertools import combinations
from collections import defaultdict
HASH={
 'three1':(985,50630,'6a6e5e88e283ae0dea648193444351f8254671ac9c4db31bcdf95f2716ebfdbf'),
 'three2':(985,50630,'2ebe064682cf4809f46dbbbd2e554e5261f426a2794c3d863157380dcd372fff'),
 'two':(720,26763,'993d99a9c0bcbbb1addb0cbd3640c0370b60160e0ac20a9519f46369dd4e2a28'),
 'four':(859,33474,'58ecbc4c3f8e8574fb56e1be16e9149b8954a97044e995fa4703ccc985acfdd9')}
def wtbl(p):
    avail=defaultdict(int);fail=defaultdict(int)
    last=-1;n=count=m=0
    for line in Path(f'W{p}.tbl').read_text().splitlines():
       typ,*row=line.split()
       if typ=='G':
          code,number,s=row
          assert len(s)==p and int(number)>0 and int(code)>last
          assert sum('1248'.index(x)*4**(15-i) for i,x in enumerate(s[:16]))==int(code)
          g=1<<n;n+=1;count+=int(number);last=int(code)
          for i,x in enumerate(s):
             for a in range(4):
                if int(x,16)&(1<<a):avail[4*i+a+1]|=g
       else:
          assert typ=='P' and n
          u,v=map(int,row)
          assert (u-1)//4<(v-1)//4 and g&avail[u]&avail[v] and not g&fail[u,v]
          fail[u,v]|=g;m+=1
    absent=set(range(1,p*4+1))-avail.keys()
    blocked=[]
    for u,v in combinations(sorted(avail),2):
       if (u-1)//4<(v-1)//4:
          both=avail[u]&avail[v]
          if (both&fail[u,v])==both:blocked.append([-u,-v])
    assert (n,count,m,len(absent),len(blocked))=={
      60:(203,358384560,73855,15,1310),61:(70,163166470,35730,17,3557)}[p]
    return absent,blocked
def values(z):
    yield z
    for a,b in combinations(z,2):yield [-a,-b]
def three(r):
    # drop to the first 197 sites; this includes the whole common part.
    allowed=[set() for j in range(65)];n=0
    for line in Path('group65').read_text().splitlines():
       k,d=line.split()
       assert len(d)==65;n+=int(k)
       for i,t in enumerate(d):
          for c in range(4):
             if int(t,16)&(1<<c):allowed[i].add(c)
    assert n==574939
    TT=[set(a+3*j for j in range(61)) for a in range(1,21) if a%3==r]
    pinned=set.intersection(*TT)
    assert len(pinned)==55
    for i in range(1,198):
        z=[5*i-j for j in range(4,-1,-1)]
        yield from values(z)
        if i%3==0:
           for c,v in enumerate(z):
              if c not in allowed[i//3-1]:yield [-v]
           for c in range(1,4):yield [-z[c]]+[15*h-5+c for h in range(1,i//3)]
        if i in pinned:yield [5*i]
    for i in range(1,99):
       for j in range(i+1,198-i):
          for a in range(4,-1,-1):yield [-5*x+a for x in (i,j,i+j)]
def lag(p):
    absent,blocked=wtbl(p)
    for i in range(1,p+1):
       z=[4*i-a for a in range(3,-1,-1)]
       yield from values(z)
       for a in z:
          if a in absent:yield [-a]
       for a in z[1:]:yield [-a]+list(range((a-2)%4+1,a-1,4))
    for x in range(1,p+1):
       for y in range(x+1,p+1-x):
          for k in range(3,-1,-1):yield [-4*t+k for t in [x,y,x+y]]
    if p==60:
        track={j:[4*(j+p)-k for k in range(3,-1,-1)] for j in range(1,121) if j not in (60,61)}
    else:
        track={j:[4*p+5*(j+p+1)-k for k in range(4,-1,-1)] for j in range(-p,p+1)}
    for z in track.values():yield from values(z)
    for i,j in combinations(track,2):
        if j-i<=p:
           for a in range(4):yield [3-a-4*(j-i),-track[i][a],-track[j][a]]
    if p==61:
        holes=set()
        for t in range(6,27,4):
            A=set(range(t,t+244,4));s=(t-2)//4
            for i in range(-p,-s+1):
               for j in range(s,p+1):
                   x,y=abs(4*i+1),abs(4*j+1)
                   if {2*x,2*y}<=A and abs(x-y) not in A and j-i<=61:holes.add((i,j))
        allowed={a for pair in holes for a in pair}
        print('d4 hole alternatives',len(holes),flush=True)
        for i,z in track.items():
           if i not in allowed:yield [-z[4]]
        yield [z[4] for i,z in track.items() if i<0]
        yield [z[4] for i,z in track.items() if i>0]
        for a,b in combinations(sorted(allowed),2):
           if (a,b) not in holes:yield [-track[a][4],-track[b][4]]
    yield from blocked
def main(tag,build_only):
    nv,nc,digest=HASH[tag]
    rows=list(three(int(tag[-1])) if tag.startswith('three') else lag({'two':60,'four':61}[tag]))
    assert len(rows)==nc and max(abs(a) for row in rows for a in row)==nv
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'instance.cnf'
        with path.open('w') as f:
            print('p cnf',nv,nc,file=f)
            for row in rows:print(*row,0,file=f)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
        print('CNF_REBUILT',tag,nv,nc,digest,flush=True)
        if build_only:return
        pf=Path('ap61-'+tag+'.rup.gz')
        with subprocess.Popen(['gzip','-dc',str(pf)],stdout=subprocess.PIPE) as src:
            v=subprocess.run([os.getenv('DRAT','../ws5-audit/drat-trim'),str(path),'-U','-I','-w'],stdin=src.stdout,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            assert src.wait()==0 and v.returncode==0 and b's VERIFIED' in v.stdout
        print('AP61_RUP_VERIFIED',tag,pf.stat().st_size,flush=True)
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--build-only'])
    for t in HASH:main(t,len(sys.argv)>1)
