"""Standalone checker for the restricted Boolean sequent proof dialect."""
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
