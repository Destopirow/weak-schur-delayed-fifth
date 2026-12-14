import ctypes
def z3eval(code):
    lib=ctypes.CDLL("libz3.so.4")
    p=ctypes.c_void_p;s=ctypes.c_char_p
    def f(name,ret,*args):
        fun=getattr(lib,'Z3_'+name);fun.restype=ret;fun.argtypes=args;return fun
    cfg=f("mk_config",p)()
    f('set_param_value',None,p,s,s)(cfg,b'proof',b'true')
    ctx=f("mk_context",p,p)(cfg)
    f("del_config",None,p)(cfg)
    try:
        answer=f("eval_smtlib2_string",s,p,s)(ctx,code.encode('ascii')).decode()
    finally:
        f("del_context",None,p)(ctx)
    return answer
from pathlib import Path
import hashlib
raw=Path('group62').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='035e7a7f92c419575020bc4f1dca59cb06ac7365154e31b894534749027f0bd5'
groups={62:raw.decode('ascii')}
def rows(m):
    groups0=[(int(k),z) for k,z in (L.split() for L in groups[m].splitlines())]
    assert all(len(z)==m for k,z in groups0)
    return [{4*i:int(c,16) for i,c in enumerate(z,1)} for k,z in groups0]
def union(domains):return {x:__import__('functools').reduce(int.__or__,(d[x] for d in domains),0) for x in domains[0]}
from itertools import combinations
def mirror_cnf(m,G=None,miss=None):
    F=[]
    def w(i,c):return 4*i-3+c
    def v(i,c):return w(m+i,c)
    for i in range(1,m+61):
        Z=[w(i,c)for c in range(4)]
        F.append(Z)
        for a,b in combinations(Z,2):F.append([-a,-b])
    for i in range(1,m+1):
        for c in range(4):
            if c:F.append([-w(i,c)]+[w(j,c-1) for j in range(1,i)])
            if G and not G[4*i]>>c&1:F.append([-w(i,c)])
    for c in range(4):
        for i,j in combinations(range(1,m+1),2):
            if i+j<=m:F.append([-w(i,c),-w(j,c),-w(i+j,c)])
        for i,j in combinations(range(1,61),2):
            if j-i<=m:F.append([-v(i,c),-v(j,c),-w(j-i,c)])
    h=4*(m+60)
    if miss is None:
        F.append([h+1,h+2,h+3,h+4])
        for c in range(4):
            for i in range(1,31):F.append([-h-c-1,-v(i,c),-v(61-i,c)])
        h+=4
    else:
        for i in range(1,31):F.append([-v(i,miss),-v(61-i,miss)])
    return h,F
def z3cnf(n,F,timeout=180,stat=False):
    code=['(set-option :produce-proofs true)',f'(set-option :timeout {timeout})','(set-logic QF_UF)']
    code.extend(f'(declare-fun z{v} () Bool)' for v in range(1,n+1))
    L={v:f'z{v}' if v>0 else f'(not z{-v})'for v in range(-n,n+1)}
    code.extend('(assert (or '+' '.join(L[t] for t in row)+'))' for row in F)
    code.extend(['(check-sat-using smt)','(get-proof)'])
    if stat:code.append('(get-info :all-statistics)')
    return z3eval('\n'.join(code))
import re
def replay_z3(trace,clauses):
    if not __debug__: raise RuntimeError('Assertions required even when imported')
    # Ignore prover heuristics: only elementary sequents, checked against
    # the regenerated input clauses, may lead to an empty theorem.
    T={frozenset(c) for c in clauses};emp=frozenset()
    done=object();env={'false':emp};stack=[[]];steps=0;lemmas=[]
    def proof(p):
        assert type(p) is tuple and len(p)==2 and all(type(x) is frozenset for x in p)
        return p
    def form(p):
        assert type(p) is frozenset and all(type(x) is int and x for x in p)
        return p
    def simplify(a):
        nonlocal steps
        op=a[0]
        if op is None:
            assert all(x is None for x in a);return None
        if op=='let':
            assert len(a)==3 and a[1] is None
            return a[2]
        if op=='proof':
            assert len(a)==2 and proof(a[1])==(emp,emp)
            return done
        if op=='set-logic':return None
        if not isinstance(op,str):raise ValueError(str(a)[:110])
        if op[0] in '@$':
            assert len(a)==2 and op not in env
            env[op]=a[1]
            return None
        if op=='not':
            assert len(a)==2 and len(form(a[1]))==1
            return frozenset([-next(iter(a[1]))])
        if op=='or':return emp.union(*(form(c) for c in a[1:]))
        if op=='=':
            assert len(a)==3 and form(a[1])==form(a[2])
            return 'equality'
        if op=='rewrite':
            assert a[1:] == ['equality'];return 'identity'
        steps+=1
        if op=='mp':
            assert len(a)==4 and a[2]=='identity' and proof(a[1])[1]==form(a[3])
            return a[1]
        if op=='hypothesis':
            assert len(a)==2 and len(form(a[1]))==1
            return a[1],a[1]
        if op=='asserted':
            assert len(a)==2 and form(a[1]) in T
            return emp,a[1]
        if op=='unit-resolution':
            H,C=proof(a[1]);q=form(a[-1]);extra=set();need=set(C-q)
            for p in a[2:-1]:
                h,c=proof(p);assert len(c)==1
                extra.update(h);need.discard(-next(iter(c)))
            assert not need
            return H|extra,q
        if op=='lemma':
            assert len(a)==3
            h,c=proof(a[1]);q=form(a[2])
            assert c<=q
            remain=h.difference(-k for k in q)
            lemmas.append((remain,q))
            return remain,q
        raise ValueError(op)
    for t in re.finditer(r'\(|\)|[^()\s]+',trace):
        tok=t.group()
        if tok=='(':stack.append([]);continue
        if tok==')':
            a=stack.pop()
            if len(a)==2 and a[0] is None and a[1] is done:
                return steps,len(lemmas),sum(not h for h,c in lemmas)
            stack[-1].append(simplify(a));continue
        z=env.get(tok)
        if z is None:
            if tok.startswith('z') and tok[1:].isdigit():
                i=int(tok[1:]);assert i>0
                z=env[tok]=frozenset([i])
            else:z=tok
        stack[-1].append(z)
    raise ValueError('no final empty theorem')
def boxmirror(m,ids=None,miss=None):
    G=rows(m)
    if ids is None:ids=range(len(G))
    G=[G[j]for j in ids]
    n,F=mirror_cnf(m,union(G),miss)
    if len(G)>1:
        F.append([n+i+1 for i in range(len(G))])
        for j,g in enumerate(G):
            for i in range(1,m+1):
                for k in range(4):
                    if not (g[4*i]>>k)&1:F.append([-n-j-1,-4*i+3-k])
        n+=len(G)
    return n,F
def tryjob(m,ids,miss,timeout=1200):
    import time
    n,F=boxmirror(m,ids,miss)
    t=time.time()
    s=z3cnf(n,F,timeout=timeout)
    print('raw',m,ids,miss,n,len(F),len(s),s.count('(lemma'),round(time.time()-t,3),flush=True)
    a=replay_z3(s,F);print('pass',m,ids,miss,a,round(time.time()-t,3),flush=True)
    return a
cuts=[0,9,17,24,35,51]
def dimhash(n,F):
    return hashlib.sha256((f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,row))+' 0\n' for row in F)).encode()).hexdigest()
EXPECTED=[tuple(x) for x in [[501,13517,"e5d7025d978b5d3a9e45c01b11b42a7c20da2f562409bf25db27d06023575cf2"],[500,13093,"ad44addfc33572929d19cc0b36ab2f9b1aba73c0ed62452632a48925028ddffd"],[499,12857,"d482fe502ac1854bfb570ece38352fae67b4a769037378f6f54747a3be76c0f7"],[503,13581,"698041d5c8997a1044299f42eb739de4d6f04173917e43beee5b072234219043"],[508,14822,"7c1896a67a021dd5c41732e46893cf66a89597e6908f189e704a8cc4e5c86fc8"]]]

def validated(j):
    if not __debug__: raise RuntimeError('Assertions required')
    assert len(rows(62))==51 and 0<=j<5
    w=[3*i for i in range(1,63)]; v=[4+3*i for i in range(60)]
    S=set(w+v+[185])
    expected={(x,y,x+y) for x,y in combinations(w,2) if x+y in w}
    expected.update(tuple(sorted((v[i],v[k],w[k-i-1]))) for i,k in combinations(range(60),2))
    expected.update((v[i],v[59-i],185) for i in range(30))
    assert len(S)==123 and max(S)==186 and len(expected)==2730
    assert expected=={(x,y,x+y) for x,y in combinations(sorted(S),2) if x+y in S}
    ids=list(range(cuts[j],cuts[j+1]))
    n,F=boxmirror(62,ids,None)
    assert (n,len(F),dimhash(n,F))==EXPECTED[j]
    return n,F

if __name__=='__main__':
    import argparse,sys
    cli=argparse.ArgumentParser(description='Verify the five order-62 mirror proofs.')
    cli.add_argument('branch',type=int,choices=range(5))
    cli.add_argument('--timeout-ms',type=int,default=5000)
    opts=cli.add_mutually_exclusive_group()
    opts.add_argument('--proof',type=Path,help='Check a previously produced Z3 proof, without using Z3')
    opts.add_argument('--dimacs',action='store_true',help='Print the regenerated CNF only')
    args=cli.parse_args()
    n,F=validated(args.branch)
    if args.dimacs:
        sys.stdout.write(f'p cnf {n} {len(F)}\n'+''.join(' '.join(map(str,row))+' 0\n' for row in F))
    else:
        trace=args.proof.read_text(encoding='ascii') if args.proof else z3cnf(n,F,timeout=args.timeout_ms)
        print('branch',args.branch,'input',EXPECTED[args.branch],'proof check',replay_z3(trace,F))
