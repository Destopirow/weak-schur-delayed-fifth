"""Reconstruct an entire W58/Vm split from fresh W58.tbl. Python 3.10+.
python3 -B verify58.py 79 A B C00 C01 C10 C11
Each proof is S58/<tag>-<m>-0/proof.rup.gz. No solver or solver status
is used. No assumptions from a parent truncation are needed."""
from collections import defaultdict
from pathlib import Path
from itertools import combinations
import sys,os,subprocess,tempfile,hashlib
def groups():
    G=[];last=-1;alln=cnt=0;allow=defaultdict(int);bad=defaultdict(int)
    for row in Path('W58.tbl').read_text().splitlines():
       kind,*v=row.split()
       if kind=='G':
           h,n,s=v;n=int(n);h=int(h)
           assert len(s)==58 and h>last and n>0
           assert h==sum('1248'.index(x)*4**(15-i) for i,x in enumerate(s[:16]))
           last=h;g=1<<len(G);alln+=n;G.append((s,n))
           for i,z in enumerate(s):
               for k in range(4):
                  if int(z,16)&(1<<k):allow[4*i+k+1]|=g
       else:
           assert kind=='P' and G
           a,b=map(int,v)
           assert (a-1)//4<(b-1)//4 and allow[a]&allow[b]&g and not bad[a,b]&g
           bad[a,b]|=g;cnt+=1
    assert (len(G),alln,cnt)==(733,1471030278,219701)
    return G,allow,bad
def ranges(G,tag):
    root=tag[:1];digits=tag[1:]
    assert root in ('A','B','C') and set(digits)<=set('01')
    R=[i for i,(s,n) in enumerate(G) if root==('A' if s[:8]=='11212221' else ('B' if s[:5]=='11212' else 'C'))]
    for k in digits:
        assert len(R)>=2
        lo=len(R)//2
        R=R[lo:] if k=='1' else R[:lo]
    return set(R)
def formula(t,M,allow,bad):
    old=[i for i in range(1,233) if allow[i]&M]
    for i in range(58+t):
        q=list(range(4*i+1,4*i+5))
        yield q
        for u,v in combinations(q,2):yield [-u,-v]
        if i<58:
            for a in q:
                if not allow[a]&M:yield [-a]
            for a in q[1:]:yield [-a]+list(range((a-2)%4+1,a-1,4))
    for a in range(1,59):
        for b in range(a+1,59-a):
            for k in range(3,-1,-1):yield [k-4*i for i in (a,b,a+b)]
    for a in range(59,59+t):
        for b in range(a+1,min(a+59,59+t)):
            for k in range(3,-1,-1):yield [k-4*i for i in (b-a,a,b)]
    for x,y in combinations(old,2):
        if (x-1)//4==(y-1)//4:continue
        active=M&allow[x]&allow[y]
        if active==active&bad[x,y]:yield [-x,-y]
def main(t,names,dry):
    G,allow,bad=groups();I=set();rows=[];gb=0
    for tag in names:
        z=ranges(G,tag)
        assert z and not (z&I);I|=z;rows.append((tag,z))
    assert I==set(range(733))
    print('ALL_733_GROUPS_COVERED',t,names,flush=True)
    for name,z in rows:
        d=Path('S58')/f'{name}-{t}-0'
        clauses=list(formula(t,sum(1<<i for i in z),allow,bad))
        with tempfile.TemporaryDirectory() as tmp:
           dest=Path(tmp)/'instance.cnf'
           with dest.open('w') as f:
              print('p cnf',4*(58+t),len(clauses),file=f)
              for row in clauses:print(*row,0,file=f)
           h=hashlib.sha256(dest.read_bytes()).hexdigest()
           if (d/'lag.cnf').exists():assert dest.read_bytes()==(d/'lag.cnf').read_bytes()
           pf=d/'proof.rup.gz'
           gb+=pf.stat().st_size
           print('REBUILT',name,len(z),sum(G[i][1] for i in z),len(clauses),pf.stat().st_size,h,flush=True)
           if dry:continue
           with subprocess.Popen(['gzip','-dc',str(pf)],stdout=subprocess.PIPE) as src:
              v=subprocess.run([os.getenv('DRAT','../ws5-audit/drat-trim'),str(dest),'-I','-U','-w'],stdin=src.stdout,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
              assert src.wait()==0 and v.returncode==0 and b's VERIFIED' in v.stdout
           print('VERIFIED',name,flush=True)
    print('BUILT_ONLY' if dry else 'VERIFIED_ALL_W58',t,len(names),gb,flush=True)
if __name__=='__main__':
    arg=sys.argv[1:];limit=arg[-1]=='--build-only'
    main(int(arg[0]),arg[1:-1] if limit else arg[1:],limit)
