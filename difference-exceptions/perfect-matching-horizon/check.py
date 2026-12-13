"""Verify existence and nonextension for each archived matching geometry."""
import subprocess
import sys
from itertools import combinations

def check(geometry, table, executable):
    coordinates=[list(map(int,line.split())) for line in open(geometry)]
    records=[line.split() for line in open(table)]
    assert len(records)==len(coordinates)==5884
    statuses=[]
    jobs=[]
    for i, (g, rec) in enumerate(zip(coordinates, records)):
        a,b,*Y=g
        x=sorted(Y)
        assert 0<a<b and len(x)==len(set(x))==10 and all(t>0 for t in x)
        for lo,hi in zip(Y[::2],Y[1::2]):
            assert hi-2*lo in (0,a,b)
        old={p+s:c for c,s in enumerate((0,a,b),2) for p in x}
        assert len(old)==30
        fresh={y-x for x,y in combinations(x,2)}-old.keys()
        assert all((y-x not in old) or (y-x==x+(0,a,b)[old[y-x]-2]) for x,y in combinations(x,2))
        row,floor,limit,dead=map(int,rec[:4])
        assert row==i and floor==b+x[-1] and floor<=125
        assert dead==limit+1 and floor<=dead and dead<=150
        if floor<=limit:
            w=[-1]+list(map(int,rec[-1]))
            assert len(w)==limit+1 and set(w[1:])==set(range(5))
            assert all(w[p]==c for p,c in old.items())
            assert all(w[p]<2 for p in fresh) and w[min(fresh)]==0
            assert all(w[u]!=w[v] or w[u]!=w[u+v] for u in range(1,limit) for v in range(u+1,limit+1-u))
            statuses.append((floor,limit,a,b,tuple(x),i))
        jobs.append(" ".join(map(str,g+[dead])))
    proc=subprocess.run([executable],check=True,text=True,input="\n".join(jobs)+"\n",capture_output=True)
    checks=[tuple(map(int,row.split())) for row in proc.stdout.splitlines()]
    assert len(checks)==len(records)
    for (n,a,b,result,nodes),g,rec in zip(checks,coordinates,records):
        assert (a,b)==tuple(g[:2]) and n==int(rec[3]) and result==0 and nodes>=1
    print("exact nonextension checks",len(checks),"nodes",sum(c[-1] for c in checks),"max",max(c[-1] for c in checks))
    assert len(statuses)==80
    best=lambda h:max((L for n,L,*_ in statuses if n<=h),default=0)
    record=[(i,best(i)) for i in range(12,126) if best(i)>best(i-1)]
    assert record==[(80,121),(106,144)],record
    last=[r for r in statuses if r[1]==144]
    assert len(last)==1
    print("records",record,"unique final shape",last)
if __name__ == "__main__": check(*sys.argv[1:])
