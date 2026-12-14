"""Truncate the verified W66/V60 pair and check every resulting full word."""
from itertools import combinations
W='001011102202222022121013033333033331013333303333301112220222220111'
V='011122222222201113033330333111330333333330311102222220220110'
assert len(W)==66 and len(V)==60 and set(W)==set(V)==set('0123')
for p in range(58,67):
    A=W[:p]
    assert not any(A[i-1]==A[j-1]==A[i+j-1] for i,j in combinations(range(1,p+1),2) if i+j<=p)
    assert not any(V[i]==V[j]==A[j-i-1] for i,j in combinations(range(60),2) if j-i<=p)
    X=A+'4'*(p+2)+V
    assert len(X)==2*(p+1)+60
    assert not any(X[i-1]==X[j-1]==X[i+j-1] for j in range(2,len(X)) for i in range(1,min(j,len(X)+1-j)))
    print('CHECKED',p,len(X),X)
