#!/usr/bin/env python3
"""Direct verification of the eight sharp block constructions and W59/V60.
The W66/V60 witness is the previously established J(4)=60 example.
"""
import sys
if not __debug__: sys.exit('Assertions must remain enabled.')
W='001011102202222022121013033333033331013333303333301112220222220111'
V='011122222222201113033330333111330333333330311102222220220110'
assert len(W)==66 and len(V)==60 and set(W)==set(V)==set('0123')
all_lags=0
for d in range(1,60):
    for i in range(60-d):
        all_lags+=1
        assert W[d-1]!=V[i] or V[i]!=V[i+d]
assert all_lags==1770
checked=0
for j in range(1,59):
    for i in range(min(j,59-j-1)):
        checked+=1
        assert not (W[i]==W[j]==W[i+j+1])
assert checked==841
print('Verified the W59 / V60 witness over all 841 weak Schur triples and 1770 lag pairs.')
for a in range(60,68):
    x=W[:a-1]+('4'*(a+1))+V
    N=2*a+60
    assert len(x)==N
    assert [i for i,ch in enumerate(x,1) if ch=='4']==list(range(a,2*a+1))
    total=0
    for z in range(3,N+1):
        for i in range(1,(z+1)//2):
            j=z-i
            if j<=i: continue
            total+=1
            assert not (x[i-1]==x[j-1]==x[z-1]),(a,i,j,z)
    assert total==(N-1)**2//4
    print(f'[{a},{2*a}] in [1,{N}]: verified all {total} distinct-addend triples.')
