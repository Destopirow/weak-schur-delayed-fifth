#!/usr/bin/env python3
"""Independent bitset census of fixed old-colour cores at length 190."""
import argparse
from pathlib import Path
from itertools import combinations

def verify(W,G,out):
    seed=W.read_text().splitlines()
    odd=G.read_text().splitlines()
    assert len(seed)==len(set(seed))==29931
    assert len(odd)==len(set(odd))==9084
    assert all(len(w)==66 and set(w)==set('0123') for w in seed)
    assert all(len(w)==60 and set(w)<=set('0123') for w in odd)
    # Build bit subsets by coordinate of the even prefixes. Colour is
    # already normalized by first appearance in each given even word.
    masks=[[0]*4 for _ in range(67)]
    for k,w in enumerate(seed):
        bit=1<<k
        for i,c in enumerate(w,1):
            masks[i][int(c)] |= bit
    universe=(1<<len(seed))-1
    even68=[universe]*4
    for a in range(2,34):
        for c in range(4):
            even68[c]&=~(masks[a][c]&masks[68-a][c])
    bases=0;distance_total=0;odd_survivors=0;code_words=0;support=0;ex=None
    with out.open('w',encoding='ascii') as f:
        for v in odd:
            by={c:[i for i,s in enumerate(v,36) if s==str(c)] for c in range(4)}
            common=universe
            for c,X in by.items():
                for d in {j-i for i,j in combinations(X,2)}:
                    common &= ~masks[d][c]
            distance_total+=common.bit_count()
            code_words+=bool(common)
            support|=common
            if common and ex is None: ex=(seed[(common&-common).bit_length()-1],v)
            exact=0
            for a in range(4):
                keep=common
                for j in by[a]:
                    keep &= ~masks[j-33][a]
                for b in range(4):
                    if a==b==int(v[0]): # O33 + O36 = W68
                        continue
                    subset=keep&even68[b]
                    if subset:
                        assert (a,b)==(0,0)
                    exact |= subset
            if exact:
                odd_survivors+=1
            bases+=exact.bit_count()
            while exact:
                bit=exact&-exact
                print(bit.bit_length()-1,v,file=f)
                exact^=bit
    assert (distance_total,bases,odd_survivors)==(32714496,573008,1112)
    assert (code_words,support.bit_count())==(4584,19704)
    print('DISTANCE_CODES',code_words,'SUPPORTING_EVEN_WORDS',support.bit_count(),
          'DISTANCE_PAIRS',distance_total,'FULL_FIXED_CORES',bases,'ODD_SUFFIXES',odd_survivors)
    W,V=ex
    E=W+'4'*(94-66)
    O='4'*34+V
    w=''.join(x+y for x,y in zip(O,E))
    assert len(w)==188 and all(not(w[i-1]==w[j-1]==w[i+j-1])
         for i,j in combinations(range(1,189),2) if i+j<=188)
    print('PARITY_WITNESS',len(w))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('seeds','gap_codes','output'):p.add_argument(a,type=Path)
    x=p.parse_args()
    verify(x.seeds,x.gap_codes,x.output)
