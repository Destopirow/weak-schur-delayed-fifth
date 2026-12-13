"""Independent finite verification of the eight-point positive difference classification."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json

def normalize(points):
    vals = [Fraction(t - points[0]) for t in points]
    mul = lcm(*(x.denominator for x in vals))
    ints = [int(mul*x) for x in vals]
    divisor = gcd(*ints)
    return tuple(t//divisor for t in ints)

def find(n):
    positions = tuple(range(n))
    edges = tuple(combinations(positions, 2))
    triples = tuple(combinations(positions, 3))
    # x[0]=0. Monochromatic triangle means x[i]-2*x[j]+x[k]=0.
    @lru_cache(None)
    def impossible(ap1, ap2):
        for sign in (1,-1):
            left = [0]*n
            for indices, c in ((ap1,sign),(ap2,1)):
                for i,z in zip(indices,(1,-2,1)):
                    left[i] += c*z
            prefix = [sum(left[:j]) for j in range(1,n)]
            if any(prefix) and (max(prefix)<=0 or min(prefix)>=0):
                return True
        return False

    def arithmetic(AP,word):
        mat=[]
        for i,j,k in AP:
            row=[0]*n
            row[i],row[j],row[k]=1,-2,1
            mat.append([Fraction(x) for x in row[1:]])
        # Reduce ordinary position coefficients, not consecutive-gap distances.
        pivots=[]
        for c in range(n-1):
            target = next((k for k in range(len(pivots),len(mat)) if mat[k][c]), None)
            if target is None:
                continue
            h = len(pivots)
            mat[h],mat[target]=mat[target],mat[h]
            divider=mat[h][c]
            mat[h]=[x/divider for x in mat[h]]
            for k in range(len(mat)):
                if k!=h and mat[k][c]:
                    fac=mat[k][c]
                    mat[k]=[x-fac*y for x,y in zip(mat[k],mat[h])]
            pivots.append(c)
        free = [c for c in range(n-1) if c not in pivots]
        coeffs = [(Fraction(0),)*len(free)] + [None]*(n-1)
        for i,p in enumerate(pivots):
            coeffs[p+1]=tuple(-mat[i][c] for c in free)
        for j,c in enumerate(free):
            coeffs[c+1]=tuple(Fraction(j==i) for i in range(len(free)))
        known={}
        for (i,j), colour in zip(edges,word):
            delta=tuple(a-b for a,b in zip(coeffs[j],coeffs[i]))
            if not any(delta):
                return "zero", None
            if known.get(delta,colour)!=colour:
                return "different colour",None
            known[delta]=colour
        assert len(free)==1, (AP,word,free)
        arr=normalize(tuple(c[0]*(-1 if coeffs[1][0]<0 else 1) for c in coeffs))
        if tuple(sorted(arr))!=arr:
            return "order",None
        mapping={arr[j]-arr[i]:c for (i,j),c in zip(edges,word)}
        if any(mapping[a]==mapping[b]==mapping.get(a+b) for a,b in combinations(mapping,2)):
            return "sum",None
        return "ok", (arr,tuple(sorted(k for k,v in mapping.items() if v==0)))

    # Start at both extremes, then add the interior in an order different from the first verifier.
    chain = (0, n-1, 1, n-2, 2, n-3, 3, n-4) if n==8 else (0, n-1, 1, n-2, 2, n-3, 3, n-4,4)
    selected={chain[0],chain[1]}
    colours={(0,n-1):0}
    AP=[]
    stats=Counter(); accepted=set()
    degrees=Counter({(0,1,0):1,(n-1,-1,0):1})
    def solve(p):
        if p==n:
            word=tuple(colours[e] for e in edges)
            status, yes=arithmetic(AP,word)
            stats[status]+=1
            if yes:
                arr,z=yes
                all_dist={arr[j]-arr[i] for (i,j) in edges}
                if arr[1] not in z: z=tuple(sorted(all_dist-set(z)))
                accepted.add((arr,z))
            return
        v=chain[p]; neighbours=sorted(selected)
        incident=[tuple(sorted((i,v))) for i in neighbours]
        tri=[tuple(sorted((i,j,v))) for i,j in combinations(neighbours,2)]
        selected.add(v)
        for bits in product([0,1],repeat=p):
            tests=Counter()
            for i,c in zip(neighbours,bits):
                s=1 if i<v else -1
                tests[i,s,c]+=1
                tests[v,-s,c]+=1
            if any(degrees[k]+z>4 for k,z in tests.items()):
                continue
            colours.update(zip(incident,bits))
            extra=[(i,j,k) for i,j,k in tri if colours[i,j]==colours[j,k]==colours[i,k]]
            if any(impossible(a,b) for a,b in combinations(extra,2)) or any(impossible(a,b) for a in extra for b in AP):
                continue
            degrees.update(tests); AP.extend(extra)
            solve(p+1)
            if extra: del AP[-len(extra):]
            degrees.subtract(tests)
        selected.remove(v)
    solve(2)
    return stats,accepted

if __name__=="__main__":
    for k in (8,9):
        stats,maps=find(k)
        print(k,stats, "coloured",len(maps),"uncoloured",len({a for a,c in maps}),flush=True)
        Path(f"{k}-tables.json").write_text(json.dumps(sorted(maps))+"\n")
