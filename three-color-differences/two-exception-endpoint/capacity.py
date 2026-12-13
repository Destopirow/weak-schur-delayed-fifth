"""Check lower bounds for old-colour connections to the middle positions."""
from itertools import combinations,product
from verify import E,C,F

for k,(points,new) in enumerate(zip(E,C)):
    def colour(d):
        return 1 if d in new else 2 if d in F else 0
    critical=tuple(range(10,18)) if k==0 else tuple(range(12,18))
    region=[points.index(i) for i in critical]
    edges=[(i,j,colour(points[j]-points[i])) for i,j in combinations(range(10),2)]
    rows=[r for r in product(range(3),repeat=10)
          if all(r[i]!=c or r[j]!=c for i,j,c in edges)]
    lo=min(sum(r[j]==0 for j in region) for r in rows)
    assert (len(region),lo)==((8,4),(6,3))[k]
    print(k,len(rows),len(region),lo)
