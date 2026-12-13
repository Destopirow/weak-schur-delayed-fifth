from itertools import combinations
from pathlib import Path
from satradius import mins, domain, D
w=[-1]+list(map(int,Path(__file__).with_name('witness.txt').read_text().strip()))
assert len(w)==208
assert all(w[x] in domain[x] for x in range(1,208))
assert all(w[int(x)]==c for x,c in D['frozen'].items())
assert all(not w[a]==w[b]==w[a+b] for a,b in combinations(range(1,208),2) if a+b<=207)
h,a,b,t=mins(w)
assert (h,a,b,t)==(1,2,2,26)
print('Same valid extremizer: distances',h+a+b,t)
