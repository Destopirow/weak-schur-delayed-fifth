"""Stand-alone verifier of the final leaves. Does not read any adaptive-search logs."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import re,hashlib,subprocess,sys,os,tempfile,gzip
ROOT=Path(__file__).resolve().parent
def cases():
 rows=(ROOT/'except.in').read_text().splitlines()
 assert int(rows[0])==len(rows)-1==135
 fam=[]
 for line in rows[1:]:
    n,*z=map(int,line.split())
    assert n==len(z) and sorted(set(z))==z and min(z)>0 and max(z)<=207
    fam.append(set(z))
 return fam
sets=cases()
all_sites=set(range(1,208))
common=all_sites-set.union(*sets)
assert len(common)==142
def checkcover(leaves):
    def tree(a,S):
        assert S and all(b[:len(a)]==a for b in S)
        if a in S:
            assert S==[a];return
        picks={b[len(a)] for b in S}
        x,={v//10 for v in picks}
        assert x in common and x not in {v//10 for v in a}
        z=max((v%10 for v in a),default=-1)
        assert {v%10 for v in picks}==set(range(min(4,z+2)))
        for p in sorted(picks):tree(a+(p,),[b for b in S if b[len(a)]==p])
    tree((),leaves)
def code(A):
    return hashlib.sha256((' '.join(map(str,A))+'\n').encode('ascii')).hexdigest()[:24]
def build(A):
    # Rebuild literal by literal, using the fixed order in which the RUP was found.
    # An unused variable identifier at a site causes no additional clause.
    U=sorted(set.union(*[all_sites-s for s in sets]))
    avail={x:([5*x-4,5*x-3,5*x-2,5*x-1] + ([] if x in common else [5*x])) for x in U}
    head=[1036+j for j in range(len(sets))]
    yield head
    for x,jj in avail.items():
        yield jj
        for a,b in combinations(jj,2):yield [-a,-b]
        if x not in common:
            for sel,S in zip(head,sets):
                yield [-sel,5*x if x in S else -5*x]
    for i in U:
        for j in U:
            if j<=i or i+j not in avail:continue
            for h in range(4):yield [-avail[t][h] for t in (i,j,i+j)]
    for p in A:yield [avail[p//10][p%10]]
def runrup(A,p):
    assert p.is_file()
    with tempfile.TemporaryDirectory() as d:
        dest=Path(d)/'case.cnf';rows=list(build(A))
        with dest.open('w') as f:
            print('p cnf',1170,len(rows),file=f)
            for row in rows:print(*row,0,file=f)
        with subprocess.Popen(['gzip','-dc',str(p)],stdout=subprocess.PIPE) as inp:
            z=subprocess.run([os.getenv('DRAT','../ws5-audit/drat-trim'),str(dest),'-w','-I','-U'],stdin=inp.stdout,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            assert inp.wait()==0 and z.returncode==0 and b's VERIFIED' in z.stdout
def runnative(A,k):
    assert 1<=k<=60000000
    cmd=[os.environ.get('ORBIT_EXE','./orbit4'),'207','11',str(k),'0',*map(str,A)]
    z=subprocess.run(cmd,input=(ROOT/'except.in').read_text(),text=True,capture_output=True,check=True,env={**os.environ,'ORBIT_TRACE':'0','ORBIT_BAL':'2'})
    match=re.fullmatch(r'n 207 family 135 common (\d+) k 11 bal 2 result 0 ticks (\d+) cuts (\d+) reviews (\d+) splits (\d+) cpu ([\d.]+)\n',z.stdout)
    assert match and 142 <= int(match[1]) <= 207 and int(match[2])==k,(A,z.stdout)
def parse(path):
    rows=[]
    for l in path.read_text().splitlines():
        kind,size,*p=l.split()
        assert kind in ('N','R')
        a=tuple(map(int,p));assert (kind=='N' and 0<int(size)<=60000000) or (kind=='R' and size==code(a))
        rows.append((kind,size,a))
    checkcover([a for _,_,a in rows])
    return rows
if __name__=='__main__':
    rows=parse(ROOT/'branches.tsv')
    print('complete cover',len(rows),Counter(t for t,_,_ in rows),flush=True)
    for j,(kind,size,a) in enumerate(rows):
        if kind=='N':runnative(a,int(size))
        else:runrup(a,ROOT/'certificates'/(size+'.rup.gz'))
        print('pass',j,kind,size,flush=True)
    print('B33_COVER_REPLAY_VERIFIED')
