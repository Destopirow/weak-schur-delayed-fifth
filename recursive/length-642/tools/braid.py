"""Resumable packing of untrusted LRAT hints and strict independent checking.
  python -B src/braid.py build <cnf> <rup.gz> <dir> [workers] [batch] [age] [level]
  python -B src/braid.py check <cnf> <dir>
  python -B src/braid.py emit  <cnf> <dir>  # untrusted ASCII LRAT to stdout
Only a complete successful 'check' establishes that the fixed CNF is UNSAT.
"""
import concurrent.futures as futures
from collections import deque
from pathlib import Path
import hashlib,json,os,shutil,subprocess as sp,sys,time
WAVE=os.environ.get('WAVE','out/wave')
THREAD=os.environ.get('RETHREAD','out/rethread')
CHECK=os.environ.get('CERT_CHECK','src/strict_cake.sh')
START=time.monotonic()
def report(*a):
 print(*a,'seconds',round(time.monotonic()-START,2),file=sys.stderr,flush=True)
def need(ok,what):
 if not ok:raise RuntimeError(what)
def sha(f):
 with open(f,'rb') as src:return hashlib.file_digest(src,'sha256').hexdigest()
def read(f):
 return json.loads(f.read_text())
def commit(f,d):
 tmp=f.with_suffix('.writing')
 tmp.write_text(json.dumps(d,sort_keys=True,indent=1)+'\n')
 tmp.replace(f)
def resources(folder):
 # No best-effort deletion, even of partial spools. Only start another
 # worker if physical memory and permanent disk have comfortable headroom.
 avail=Path('/proc/meminfo')
 if avail.exists():
  val=next(int(x.split()[1]) for x in avail.read_text().splitlines() if x.startswith('MemAvailable:'))
  need(val>=750*1024,('memory',val))
 need(shutil.disk_usage(folder).free>=int(os.environ.get('BRAID_MIN_DISK','1536'))*2**20,'disk headroom')
 need(sum(f.stat().st_size for f in folder.glob('*.cel'))<int(os.environ.get('BRAID_MAX_CEL','2200'))*2**20,'packed archive threshold')
def name(folder,j):
 return folder/('%05d.cel'%j)
def checkpart(folder,j):
 f=name(folder,j);info=read(f.with_suffix('.json'))
 need(info['j']==j and info['bytes']==f.stat().st_size and info['sha256']==sha(f),('part digest',j))
 return info
def build(cnf,proof,folder,workers=2,batch=100000,age=3000,level=5):
 need(1<=workers<=8 and 1<=batch<=1000000 and age>=0 and 1<=level<=16,'parameters')
 root=Path(folder);root.mkdir(exist_ok=True);cfg=root/'job.json'
 details=dict(cnf=sha(cnf),proof=sha(proof),batch=batch,age=age,level=level,
              wave=sha(WAVE),rethread=sha(THREAD),version=1)
 if cfg.exists():need(details==read(cfg),'configuration changed; start a fresh directory')
 else:commit(cfg,details)
 report('CONFIG',details)
 def worker(j):
  f=name(root,j);meta=f.with_suffix('.json')
  if meta.is_file():
   done=checkpart(root,j);report('resumed',j);return done
  resources(root)
  partial=f.with_suffix('.part')
  # A stale .part never counts; the first j*batch claims are used for
  # context only and consume the same global clause IDs in every worker.
  with partial.open('wb') as out,sp.Popen(['gzip','-dc',proof],stdout=sp.PIPE) as src:
   with sp.Popen([WAVE,cnf,str(j*batch),str(batch),str(age)],stdin=src.stdout,stdout=sp.PIPE,stderr=sp.PIPE) as gen:
    src.stdout.close()
    with sp.Popen([THREAD,'part',cnf,str(j*batch),str(batch),str(level)],stdin=gen.stdout,stdout=out,stderr=sp.PIPE) as pack:
     gen.stdout.close()
     gs=gen.stderr.read();gr=gen.wait()
     ps=pack.stderr.read();pr=pack.wait()
   zr=src.wait()
  f.with_suffix('.log').write_bytes(gs+ps+('status gzip=%d wave=%d pack=%d\n'%(zr,gr,pr)).encode())
  need(gr in (0,4) and pr==0 and zr in ((0,) if gr==0 else (0,-13,141)),(j,zr,gr,pr,gs[-350:],ps[-250:]))
  need((b'LRAT_WRITTEN_NOT_CHECKED' if not gr else b'BATCH_END_NOT_CHECKED') in gs,'worker status')
  need((b'closed=1 ' if not gr else b'closed=0 ') in ps,'archive status')
  size=partial.stat().st_size
  info=dict(j=j,terminal=not gr,sha256=sha(partial),bytes=size)
  partial.replace(f);commit(meta,info)
  report('complete',j,size,gs[-185:],ps.strip())
  return info
 items=[]
 with futures.ThreadPoolExecutor(max_workers=workers) as pool:
  queue=deque(pool.submit(worker,j) for j in range(workers));j=0
  while True:
   info=queue.popleft().result()
   need(info['j']==j,'ordering')
   items.append(info)
   if info['terminal']:break
   queue.append(pool.submit(worker,j+workers));j+=1
 commit(root/'manifest.json',dict(job=details,parts=items))
 report('PACKED_NOT_VERIFIED',len(items),sum(t['bytes'] for t in items))
def replay(cnf,folder,emit=False):
 root=Path(folder);o=read(root/'manifest.json')
 need(sha(cnf)==o['job']['cnf'],'input digest')
 parts=[]
 for j,z in enumerate(o['parts']):
  need(z==checkpart(root,j) and z['terminal']==(j+1==len(o['parts'])),('bad part',j))
  parts.append(name(root,j))
 need(parts,'missing archive')
 args=[THREAD,'trim',cnf,*parts]
 if emit:
  sp.run(args,check=True);return
 report('ARCHIVE',len(parts),sum(p.stat().st_size for p in parts))
 with sp.Popen(args,stdout=sp.PIPE) as trim:
  with sp.Popen([CHECK,cnf],stdin=trim.stdout,stdout=sp.PIPE) as checker:
   trim.stdout.close()
   line=checker.stdout.read();rc=checker.wait()
  tr=trim.wait()
 need(tr==0 and rc==0 and line==b's VERIFIED UNSAT\n',(tr,rc,line))
 report('STRICT_AND_CAKE_OK')
 print(line.decode(),end='',flush=True)
if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='build':build(*sys.argv[2:5],*map(int,sys.argv[5:]))
 elif mode in ('check','emit'):replay(*sys.argv[2:],emit=mode=='emit')
 else:raise ValueError('mode')
