from tens207 import *
A=json.load(open('out/tens207.json'));Q=list(range(36,73,4))
X=range(2,111,4);Y=list(range(11,56,4))+list(range(65,110,4))
assert sorted(A)==sorted([[[0,x,y],[1,0,4],Q] if x<y else [[0,y,x],[1,4,0],Q] for x in X for y in Y])
for i in range(1,208):print(sum(1<<c for c in domain[i]),normal[i])
