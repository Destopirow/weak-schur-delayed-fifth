"""Replay the delayed-fifth-colour certificate. Python 3, a C++17 compiler,
and optionally drat-trim. No SAT solver or Python package is needed."""
from pathlib import Path
import argparse, gzip, json, os, shutil, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from functools import reduce

def check(s,n):
    if len(s)!=n or set(s)-set('01234'):
        raise ValueError('bad witness length or palette')
    for i in range(1,n+1):
        for j in range(i+1,n+1-i):
            if s[i-1]==s[j-1]==s[i+j-1]:
                raise ValueError((i,j,i+j))

def regress():
    check('00101110',8)
    check('00101110220222222212101',23)
    w=Path('data/w196.txt').read_text().strip()
    check(w,196)
    if '4' in w[:66]:raise ValueError('not a delayed witness')
    print('Witnesses valid: 8, 23, delayed 196.',flush=True)

def clauses(mask,pairs,next_colour):
    def v(i,c):return (i-1)*5+c+1
    for z in range(1,198):
        yield [v(z,c) for c in range(5)]
        for c in range(5):
            for d in range(c):yield [-v(z,c),-v(z,d)]
        for x in range(1,(z+1)//2):
            for c in range(5):yield [-v(x,c),-v(z-x,c),-v(z,c)]
    for i,m in enumerate(mask,1):
        for c in range(5):
            if not (int(m,16)>>c&1):yield [-v(i,c)]
    if pairs:
        for line in pairs.read_text().splitlines():
            a,b=map(int,line.split());yield [-a,-b]
    if next_colour:yield [v(len(mask)+1,4)]

def prove(tmp,options,job):
    stem,mask,pairs,next_colour=job
    gz=Path('out',stem+'.core.gz')
    maskfile=tmp/(stem+'.mask')
    maskfile.write_text(mask+'\n')
    print('VERIFY',stem,flush=True)
    if options.drat:
        formula=list(clauses(mask,pairs,next_colour))
        fname=tmp/(stem+'.cnf')
        with fname.open('w') as f:
            print('p cnf 985',len(formula),file=f)
            for clause in formula:print(*clause,0,file=f)
        cmd=[options.drat,str(fname),'-I','-w','-U']
    else:
        cmd=[str(tmp/'rup'),'197',str(maskfile),str(pairs or '-')]
        if next_colour:cmd.append('next')
    with gzip.open(gz,'rb') as inp,subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) as proc:
        try:
            shutil.copyfileobj(inp,proc.stdin)
            proc.stdin.close()
        except BrokenPipeError:
            pass  # RUP may stop as soon as the permanent clauses conflict.
        log=proc.stdout.read()
        status=proc.wait()
    if status or (b's VERIFIED' if options.drat else b'VERIFIED n=197') not in log:
        raise RuntimeError((stem,status,log[-800:]))
    print('PASS',stem,log[-120:].decode().strip().replace('\r','').replace('\n',' '),flush=True)

def selected(p):
    if p==64:return [('p',0,0)]
    if p==63:
        return ([('p',8,i) for i in range(9) if i!=1]+
                [('p',11,2)]+[('p',16,i) for i in range(2,8)]+
                [('bq',16,i) for i in (8,9)])
    if p==62:
        return ([('p',8,i) for i in range(14) if i!=1]+
                [('lq' if i in (15,16,18,19,23) else 'bq',16,i) for i in range(9,24)])
    raise ValueError('no manifest for '+str(p))

def collect(tmp,p):
    d=tmp/str(p);d.mkdir()
    cmd=[str(tmp/'catalog'),str(p),'16']
    if p<=63:cmd.append(str(d))
    res=subprocess.check_output(cmd,text=True)
    if p==62:
        ld=tmp/'look62';ld.mkdir()
        look=subprocess.check_output([str(tmp/'look'),'62','16',str(ld)],text=True)
        if res!=look:raise ValueError('enhanced catalogue differs')
    rows=[r.split()[1] for r in res.splitlines()]
    if len(rows)!={64:11,63:35,62:51}[p]:raise ValueError('group count mismatch')
    seen=set();jobs=[]
    for tag,t,i in selected(p):
        # The strings begin with 16 singleton masks, in sorted canonical order.
        keys=sorted(set(row[:t] for row in rows));key=keys[i]
        block=[j for j,row in enumerate(rows) if row[:t]==key]
        if not block or seen.intersection(block):raise ValueError('bad cover')
        seen.update(block)
        mask=''.join(format(reduce(int.__or__,(int(rows[j][u],16) for j in block)),'x') for u in range(p))
        if tag in ('bq','lq') and (p not in (62,63) or block!=[i]):raise ValueError('bad pair group')
        pairfile=None
        if tag=='bq':pairfile=d/f'{i}.pairs'
        if tag=='lq':pairfile=ld/f'{i}.pairs'
        jobs.append((f'{tag}197-{p}-{t}-{i}',mask,pairfile,tag.endswith('q')))
    if len(seen)!=len(rows):raise ValueError('incomplete cover')
    print('FULL COVER p=',p,'orbits=',sum(int(r.split()[0]) for r in res.splitlines()),'jobs=',len(jobs),flush=True)
    return jobs

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prefix',type=int,choices=[62,63,64],default=64)
    ap.add_argument('--jobs',type=int,default=1)
    ap.add_argument('--drat',help='path to external drat-trim executable; otherwise use bundled RUP checker')
    args=ap.parse_args()
    regress()
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        programs=['catalog'] if args.drat else ['catalog','rup']
        if args.prefix==62:programs.append('look')
        for program in programs:
            subprocess.check_call([os.environ.get('CXX','g++'),'-O3','-std=c++17',f'src/{program}.cc','-o',str(tmp/program)])
        jobs=[]
        for p in range(64,args.prefix-1,-1):jobs.extend(collect(tmp,p))
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(lambda job:prove(tmp,args,job),jobs))
    print('VERIFIED: maximum length with at most four colours on the first',args.prefix,'positions equals 196.')
if __name__=='__main__':main()
