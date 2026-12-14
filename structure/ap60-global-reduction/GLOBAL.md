# Global AP60, public inputs only: further exact reductions

This is a reduction to an exact finite disjunction. The 146 terminal colouring questions are not settled here.


An **old** site has a colour other than the common colour of the progression. The proof uses $WS(4)=66$ and the existing results [the checked length-642 refutation](../../recursive/length-642/README.md) (two certified replays giving $WS(5)\le641$), [M(62)](../progression-thresholds/README.md), [E(65)](../../parity/even-prefix-equality/README.md), [the one-hole [108] exclusion](../any-single-gap/README.md), [AP61, Late73, two and four](../ap61-global/AP61.md), and [AP60-local including the signed lag exclusion](../ap60-local/README.md). No central-gap or unrecovered SAT trace is used. A second implementation using literal weak triples independently reproduced the short checks and every seed-list line.

## Step 3 at all lengths N ≥ 197

Assume A = a+3[0,59] has colour c. If a is a multiple of 3, write a = 3s and first-pair summation gives s ≥ 59. Write p = a−3 and P = a+180. Choose the first c site q ≤ 62 by M(62), and a second r ≤ 108 by PUNCTURE. Both are nonmultiples by AP differences. For either early x the 60 terms of A−x are all old as 2x is not in A, so W58/V61 forces p−x to have colour c, as well as P−x if x ≥ 3. Equal residues of q and r are impossible because (p−q)+r lies in A with distinct summands (p−q ≥ 112 > r). Opposite residues give 3 | q+r ≤ 170. If r ≥ 3 then (P−r)−q lies in A, impossible. Otherwise 1,2,p−1,p−2 all have colour c, also impossible.

Now a is not a multiple of 3. By the public N ≥ 69d exclusion, assume N ≤ 206 and a ≤ 29. The first 59 multiples of 3 are old. If a = 1 or 2, the 61 sums 2a+3 through 2a+183 in steps of 3 are old and fit, contradicting W58/V61. For 4 ≤ a ≤ 29, each q = 3k in the word with k = 60..67 is old: otherwise the signed 60-track |a+3j−q|, j = 0..59 is old, as neither equal-summand exception is possible. Its preceding site q+3−a is in range, at least 2a+3 since q ≥ 3a, congruent to 2a mod 3, and a distinct sum of two AP members. This would give 61 old sites. Thus N < 201 by WS(4) = 66, and a ≤ 23.

Write a = r+3s with r = 1 or 2. For 1 ≤ s ≤ 6 the progression contains the 55 pins r+3[6,60]. The first 65 multiples are old. These are exactly the hypotheses of the public three1/three2 projections, already verified at https://github.com/Destopirow/weak-schur-delayed-fifth/blob/55807521390cc7496353e501d673966571e15faa/structure/ap61-global/AP61.md (see also verifyAP61.py). In particular the public *formula* only needs these pins; it does not require that the present AP itself have 61 terms.

### The two residual starts

It remains to exclude a = 22 and 23. Restrict to N = a+177, i.e. 199 or 200. All 66 multiples of 3 are old. Put p = a−3, k = 3−r. The predecessor p is old by the public AP61 theorem. Extra c sites are either in T0 = {r,r+3,...,p−3} or in the opposite residue. In the latter residue all sites greater than 2a are old by distinct AP sums. Any c site v < a/2 in that residue other than k forces P−v, P = a+180, to be c by the signed difference track. Indeed v ≥ 3, the shift fits, and both repeated-addend exceptions are absent. But P−v is in the opposite residue above 2a, impossible. If k is c then the predecessor of that track forces p−k to be c. There is at most one opposite-residue c site b ≥ a/2 since two would sum into A. There must be one, since the opposite residue row has 66 or 67 sites and a 61-run of old sites is impossible. Its index in 3i−r must leave at most 60 entries to the right, so b ≥ p−k: 17 for a = 22 (index 6), 19 for a = 23 (index 7). Thus b = p−k, p−k+3, ..., 2a.

For this fixed b the possible c sites of T0 satisfy t > b−a, since otherwise b−t lies in A. Distinct retained t,u cannot sum to b, so among the eligible sites choose one from each disjoint pair of sum b and include all unmatched sites. Also include k if b = p−k; its only possible conflict with b has sum p, which is old. This saturation preserves the original c class as a subset and remains weak, checked explicitly below. The maximal test list has 25 choices for each a. Recolour the newly added sites c; the remaining induced complement would still be four-colourable.

### Short finite test

Use the already certified complete set of normalized weak four-words on [66], public file https://github.com/Destopirow/weak-schur-delayed-fifth/blob/440768cb280cb4aba209155c297cfe7c1e2025b6/parity/two-odd-colours/even-66-catalogue.txt.gz . Gzip SHA-256 b654f21ab8c3ddb0ff58099f7746c39ef7b8a511e3498566e73eb3d1f528adf7, git blob 82df4226bd58e826db5e7187ffda2c722b17f35d. There are 29,931 words. Normalize old names on the 66 multiples of 3 in order of first appearance, and at each multiple permit the union of supported letters. No other information from a catalogue is needed. The resulting support word in bitmask hexadecimal is:

    112122214414444544242128188888998bbabbb988999989832234455555443223

At each recursion reject an empty domain, branch at a singleton if available, else prioritize nonmultiples and sites with two possible labels. Branch on every allowed name. For a mask C of an old letter and R[n−x] = C[x], assigning x bans C << x, C >> x and R >> (n−x), exactly sums and positive differences on still-free sites. A repeated-addend exception would only target an already assigned site. The search checks all 25 induced tests at each a with no budget hit. Totals and maximum per test: 403,561 and 29,496 at a = 22; 424,072 and 28,015 at a = 23. The complete calculation took about one second in Python without writing to the cloud volume. Positive assignments from an arbitrary induced test should always be rechecked directly.

```python

from itertools import combinations,product
def d3patterns(a):
    assert a in (22,23)
    r=a%3;p=a-3;k=3-r
    A=set(range(a,a+180,3));N=a+177
    for b in range(p-k,2*a+1,3):
        T={t for t in range(r,p,3)if t>b-a}
        pairs=[(u,v)for u,v in combinations(sorted(T),2)if u+v==b]
        free=T-{z for pair in pairs for z in pair}
        for choice in product(*pairs):
            X={b}|free|set(choice)
            if b==p-k:X.add(k)
            C=A|X
            assert all(x+y not in C for x,y in combinations(C,2))
            yield tuple(sorted(X)),set(range(1,N+1))-C
def supports66(words):
    assert len(words)==len(set(words))==29931
    assert all(len(w)==66 and set(w)==set('0123') for w in words)
    return {3*i:sum(1<<int(c)for c in set(v))for i,v in enumerate(zip(*words),1)}
def test3(D):
    print(''.join(hex(x)[2:] for x in D.values()))
    for a in (22,23):
        P=list(d3patterns(a));assert len(P)==25
        total=0;mx=0
        for X,S in P:
            t,r=induced(S,D,cap=100000)
            assert r is False
            total+=t;mx=max(mx,t)
        print('d3',a,len(P),total,mx,flush=True)

def induced(S,domains,cap=10000,order=0):
    n=max(S)
    O=sum(1<<i for i in S);C=[0]*4;R=[0]*4;B=[sum(1<<i for i,t in domains.items()if not (t>>k)&1)for k in range(4)];tick=0
    K=sum(1<<x for x in S if x not in domains)
    def dfs(O):
        nonlocal tick
        tick+=1
        if tick>cap:raise TimeoutError
        if not O:return True
        a,b,c,d=B;h=a&b;j=c&d
        if h&j&O:return False
        Z=((h&(c|d))|(j&(a|b)))&O
        T=O&K or O
        if not Z:Z=(h|j|((a|b)&(c|d)))&T or (a|b|c|d)&T or T
        x=Z.bit_length()-1 if order else (Z&-Z).bit_length()-1
        u=1<<x;v=1<<(n-x)
        for k in range(4):
            if B[k]&u:continue
            old=B[k];B[k]|=C[k]<<x|C[k]>>x|R[k]>>(n-x)
            C[k]|=u;R[k]|=v
            if dfs(O^u):return True
            C[k]^=u;R[k]^=v;B[k]=old
        return False
    try:ok=dfs(O)
    except TimeoutError:return tick,None
    if not ok:return tick,False
    return tick,{x:k for k in range(4)for x in S if C[k]>>x&1}

def main3():
    from pathlib import Path
    import gzip,hashlib
    raw=Path('even-66-catalogue.txt.gz').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='b654f21ab8c3ddb0ff58099f7746c39ef7b8a511e3498566e73eb3d1f528adf7'
    test3(supports66(gzip.decompress(raw).decode('ascii').splitlines()))
```

## The remaining 59 possible lengths and the exact global reduction

Combining the preceding d = 3 check, the hand results below, the independently checked [105 step-four packets](D4-PACKETS.md) and the short seed check gives the following result. With only previously certified public inputs, a monochromatic 60-term AP at length N ≥ 197 is possible only in these five bands:

    N = 238..240   d = 4
    N = 242..267   d = 4
    N = 296..308   d = 5
    N = 414..429   d = 7
    N = 478        d = 8

There are 3+26+13+16+1 = 59 candidate lengths; no attainment is asserted. In particular the conclusion AP ≤ 59 would hold on 197..237, 241, 268..295, 309..413, 430..477, and all N ≥ 479. This is not an upper bound on N. The full question whether any 60-term progression occurs anywhere at length ≥ 197 is equivalent to testing whether at least one of 146 fixed induced hypergraphs is four-colourable (109 from step 4, 16 from step 5, 21 from step 7). The step 8 case reduces to an included step 4 one by dilation. All of these statements avoid the unpreserved central-gap and 493-selector certificates.

### Complete hand case split

The public ceiling N ≤ 641 makes d ≤ 10. The public AP60-local result handles d = 1,2. The preceding section handles d = 3. For any d, write A = a+d[0,59], N0 = a+59d, p = a−d, P = N0+d. The predecessor p and successor P are old whenever in range by the public AP61 theorem.

**Multiple starts.** If d divides a then s = a/d ≥ 59 by adding the first two terms. For d ≥ 6 this exceeds 641 by the end of A. For d = 4 restrict to evens: the resulting step 2 lies in a word of length at least 236 and is excluded. For d = 5 restrict first to N0 = 5s+295, so 59 ≤ s ≤ 69. The first 58 multiples of 5 are old by differences and give W58/V61. For any nonmultiple c site x the signed old track of differences with A forces |x−p| to have colour c. Nonmultiples x < y of colour c in the same residue cannot satisfy y−x = 5k with k ≤ 60: otherwise p+5k in A is either |x−p|+y if x < p, or y−|x−p| if x > p. In the first case equal summands would imply 2x ≡ 0 mod 5, in the second x ≡ 0 mod 5. Thus each nonzero residue contributes at most ceil((s+59)/61) sites of colour c. The multiples contribute at most s+1.

Each individual class of a weak five-word has size at most 130. For completeness: the number of translated occurrences of a pattern whose offsets have distinct prescribed colours is at most B_f, where f is the number of remaining names, B_0 = 2, B_f = 2+f B_(f−1). For the least start b and later start x, the colour of x−b can equal the old name at offset i only when x−b = b+i, the equal-summand loophole. Two such exceptional starts for offsets i,j would require distinct colours at the identical site x+j = y+i. Partition the other starts by the fresh name on offset −b and apply induction (translate offsets to normalize if desired). Then B_4 = 130. Hence N0 ≤ 520+s+1+4 ceil((s+59)/61). This is impossible: the ceiling is 2 for s ≤ 63 and 3 thereafter.

**Even d not dividing 2a.** Use the following signed-track argument: apply PUNCTURE to the first 108 multiples of h = d/2. Their two c sites q < r are both odd multiples of h as d[59] is old. The signed difference track with q is old: 2q cannot be in A, q cannot be twice an interior AP site by summing its neighbours, nor twice the last, nor twice a because then r is an AP sum. Thus z = |q−p| must be c. The site p+(r−q) is in A. If q < p this is z+r with distinct summands; otherwise r = z + p+(r−q) forces r = 2z since equal summands are the only exception. We obtain 2a ≡ h mod d, hence r ≤ 2a by the AP sums. The public local theorem lets us assume a < 10d. If q ≥ d then P−q is also c, but P−q−r lies in A since q+r is a positive multiple of d less than 40d; this contradicts the distinct summands r and P−q−r. Hence q = h, r = 3d−2a. The bounds q < r ≤ 2a and the congruence give a = 3d/4. This leaves only (d,a) = (4,3), (8,6). The first has a forced class at 239 and cannot reach 241 as in [the step-four notes](D4-PACKETS.md). The second restricts on its evens to the first, and is separately cut at length 479 by the small seed check.

**Even d dividing 2a but not a.** Write a = (s+1/2)d. For d = 4, s = 0 gives a = 2 separately tested at 238 and cut at 241 below. [The step-four packet proof](D4-PACKETS.md) handles s = 1..7 by 105 exact packets and N ≤ 267 via the 67 old multiples of 4 if N ≥ 268. For s = 8..29 the old 4-multiple indices [59] and [2s+2,s+59] cover [67]. For s = 30 they miss at most two late sites in [73], impossible by Late73. For s = 31..38 the [large-start proof](D4-LARGE.md) using the first 118 even sites and odd lag-61 windows excludes the case. For s ≥ 39 the event is excluded on evens by the step-2 theorem.

For d = 6,8,10 call x generic if x is not a multiple of d/2 and 2x is not congruent to a modulo d. This includes all x congruent to ±1 modulo d. For d = 8 it includes precisely the odd x; for d = 6,10 the second test is automatic. If x is a generic c site, |a+dj−x| for 0 ≤ j ≤ 59 is old; no equal-summand issue is possible and the track is not self-opposite. Thus |p−x| and P−x are c whenever present; both are again generic. For p ≥ 0 the same distance argument as for d = 5 gives two rules. Generic c sites x < y cannot have y−x = kd, 1 ≤ k ≤ 60: equal-summand exceptions would give 2x ≡ a or x ≡ 0. Nor can two generic c sites have x+y = kd in the same k range if y ≥ d, since P−y would be c and (P−y)−x in A.

At s = 0 a generic c site x exists among |1+jd|, −30 ≤ j ≤ 30. Two applications of the first neighbour rule force x+d/2 and x+d to be c, contradicting a = d/2. At s = 1 a generic c site x > d would force x−d/2, x−d c, against the distance rule. Thus the track |1+jd| for −60 ≤ j ≤ 59 has holes only at −1,0, and W60 is old by differences and sums, contrary to the public **two**. At 2 ≤ s ≤ 30 a generic c site x > p forces |x−2p| c; this contradicts one of the two spacing rules since 2p = (2s−1)d and x ≥ d. All generic c sites are then less than p. None can be at least d since P−x > p would be c. The one-sided 61 terms 1+jd for 1 ≤ j ≤ 61 all fit and are old, impossible.

For d = 8 and 10 the ceiling precludes s > 30. For d = 6 and s ≥ 31 the public E(65) and PUNCTURE on even sites give two even c sites x < y with x ≤ 130, y ≤ 216. They are nonmultiples of 6 by differences and hence generic, in residues 2 or 4. Equal residues are impossible by the distance rule. Opposite residues give x+y ≤ 346 < 360, impossible by the sum rule unless x,y = 2,4. In that case p−2 and p−4 are both c, but their difference 2 has colour c as well (p−4 > 2). This replaces the earlier central-gap argument for d = 6.

**Odd d not dividing a, d ≥ 5.** The public result at N ≥ 69d lets us assume 1 ≤ a < 10d. Only d = 5,7,9 remain. The short public-input checker below handles these finite starts. 

### Finite seed test and residual list

Only cases d∤a enter the following code. Initially old sites include the first 59 d-multiples by differences, the distinct sums of A in range, and p,P in range. For any additional c site v, if d∤2(v−a), 2v is not in A and v is not twice a member of A, the signed 60-track of differences with A is old. Therefore |v−p| and P−v are c when positive and in range. If v is outside A, the full translate A+v fits, and its residue is nonzero, it too is an old one-sided 60-track, giving c on p+v and P+v wherever in range. Take the closure for each proposed v. Discard a seed if a required site is already old or its c closure with A is not weak. Record also which further sites would be forbidden by sums or differences of distinct members of the closure with A (skip the repeated-summand loophole).

Necessary demands are M(62), E(65), and PUNCTURE [108] on their in-range dilations, and the W58/V61 condition on all non-self-opposite signed tracks at step d. A further public rule: if 60d is present, every 120-window of such a track with the central two sites erased must contain c unless 60d does, by the **two** refutation in AP61-global. No four-hole rule is used. Iteratively erase any seed whose own closure is unavailable or whose forbidden sites make a demand impossible. Induction shows no valid c site can be erased. An unsatisfied demand disproves the placement. On the few surviving masks, branch on admitting or omitting the least free site, applying the same requirements, the forced closure, and the sum/difference rules. There is no budget. All leaves are checked as weak sets. The final inclusion-maximal masks suffice: any solution recolours to one of those supersets by moving added points into c. Conversely a four-colouring on a listed complement gives a full valid colouring. For a negative horizon at length n it suffices to test that prefix of any longer word.

Run test_bands() below. Each open (d,a,N0) line lists the sets X in addition to A; the actual four-vertex-colouring question is on the integer set [N0] minus (A union X). The additional length checks are not words of alleged maximum length. They only prove the stated upper exclusions. Output:
 
```text
open 4 2 238 [(1,), (3,), (5, 237)]
open 4 3 239 [(2, 6)]
step 4 counts [(1, 1), (3, 1)] terminals 4
open 5 1 296 [(2,), (3,), (4, 8, 293)]
open 5 2 297 [(1, 4), (3, 6, 296)]
open 5 3 298 [(1, 6), (2, 4), (4, 6), (6, 297)]
open 5 4 299 [(1, 2), (2, 3, 8), (7, 8)]
open 5 9 304 [(1, 3, 7)]
open 5 11 306 [(1, 2, 4, 8)]
open 5 12 307 [(2, 3, 4, 11), (3, 4, 6)]
step 5 counts [(0, 33), (1, 2), (2, 2), (3, 2), (4, 1)] terminals 16
open 7 1 414 [(2, 4), (2, 5, 11, 410), (12, 18, 403, 409)]
open 7 2 415 [(1, 4), (3, 4, 8, 414), (10, 15, 407, 412)]
open 7 3 416 [(1, 5), (2, 6), (5, 6), (8, 12, 411, 415)]
open 7 4 417 [(1, 2, 8), (1, 6, 9, 415), (2, 5, 8, 416), (6, 8, 9, 415), (8, 9, 415, 416)]
open 7 5 418 [(1, 3, 10), (3, 4, 6), (3, 6, 10), (8, 10, 415, 417)]
open 7 6 419 [(2, 3, 12), (3, 4, 5, 12)]
step 7 counts [(0, 54), (2, 1), (3, 2), (4, 2), (5, 1)] terminals 21
open 8 6 478 [(4, 9, 11, 12, 475, 477)]
step 8 counts [(1, 1)] terminals 1
step 9 counts [(0, 80)] terminals 0
```

The sole d = 8 candidate induces the d = 4, a = 3 test on even sites, so is redundant for the disjunction over all lengths. Together with the 105 hand packets there are 105+4+16+21 = 146 exact tests. The full AP60-global conjecture is equivalent to their simultaneous negative answers, not a consequence of the case list alone.

```python

"""Public inputs only: no central-gap lemma, no SAT solver or file inputs."""
def bits(T):return sum(1<<x for x in T)
def placement(a,d,lower=0):
    p=a-d;N=a+59*d;n=max(lower,N);P=N+d
    A=set(range(a,N+1,d));U=set(range(1,n+1))
    old=set(range(d,60*d,d))|set(range(2*a+d,min(2*a+118*d,n+1),d))|{p,P}
    # Conditional closure under the neighbours of shifted length-60 tracks
    # with no self-opposite residue and no repeated summand.
    def seed(q):
        S={q};todo=[q]
        while todo:
            v=todo.pop()
            if v in old:return None
            if n>=N+v and v not in A and (a+v)%d:
                for u in (p+v,P+v):
                    if 1<=u<=n and u not in S:S.add(u);todo.append(u)
            if (2*(v-a))%d==0 or 2*v in A or (v%2==0 and v//2 in A):continue
            for u in (abs(v-p),P-v):
                if 1<=u<=n and u not in S:S.add(u);todo.append(u)
        S-=A
        # Check weak triples of A union S, and collect sites which cannot
        # be added. The old set already covers all sums/differences in A.
        B=set();C=A|S
        for x in S:
            for y in C:
                if y==x:continue
                if x+y in C:return None
                B.add(x+y)
                if x!=2*y and y!=2*x:
                    if abs(x-y) in C:return None
                    B.add(abs(x-y))
        if B&(A|S):return None
        return bits(S),bits(B&U)
    R={}
    for q in U-A-old:
        z=seed(q)
        if z is not None:R[q]=z
    # Each demand (mask,k) requires at least k c-coloured sites.
    F=[]
    for h in range(1,n//108+1):
        F.append((bits(range(h,109*h,h)),2))
        if 197*h<=n:F.append((bits(range(h,63*h,h)),1))
        if 191*h<=n:F.append((bits(range(2*h,131*h,2*h)),1))
    for r in range(1,(d+1)//2):
        T=[abs(j*d+r) for j in range(-((n+r)//d),(n-r)//d+1)]
        for i in range(len(T)-60):F.append((bits(T[i:i+61]),1))
        if n>=60*d:
            for i in range(len(T)-119):F.append((bits(T[i:i+59]+T[i+61:i+120]+[60*d]),1))
    H=bits(A)
    F=[(m,k) for m,k in F if (m&H).bit_count()<k]
    def fails(M):return any((m&M).bit_count()<k for m,k in F)
    roundno=0
    while True:
        L=bits(A|R.keys())
        if fails(L):return roundno
        bad=[q for q,(req,forbid) in R.items() if req&~L or fails(L&~forbid)]
        if not bad:return sorted(R),R,F
        for q in bad:del R[q]
        roundno+=1

def families(a,d,lower=0):
    out=placement(a,d,lower)
    if not isinstance(out,tuple):
        assert isinstance(out,int) and out>=0
        return []
    Z,R,F=out;assert len(Z)<=24
    A=set(range(a,a+60*d,d));H=bits(A);ans=[]
    def go(S,T):
        if any((m&(H|S|T)).bit_count()<k for m,k in F):return
        if not T:
            X={x for x in Z if 1<<x&S}
            C=A|X;assert all(x+y not in C for x,y in combinations(C,2))
            ans.append(S);return
        b=T&-T;q=b.bit_length()-1
        go(S,T^b)
        new,ban=R[q]
        if new&~(S|T) or S&ban:return
        U=S|new
        for x in Z:
            if (1<<x)&U:ban|=R[x][1]
        if ban&U:return
        W=[x for x in Z if 1<<x&U]
        for x,y in combinations(W,2):
            ban|=1<<(x+y)
            if y!=2*x:ban|=1<<(y-x)
        if ban&U:return
        go(U,T&~(U|ban))
    go(0,bits(Z))
    return sorted(tuple(q for q in Z if 1<<q&S) for S in ans if not any(S!=T and S&T==S for T in ans))

from collections import Counter
from itertools import combinations
def test_bands():
    data={}
    for d,starts,bound in ((4,[2,3],241),(5,range(1,50),309),(7,range(1,70),430),(8,[6],479),(9,range(1,90),0)):
        C=Counter();t=0
        for a in starts:
            if not a%d:continue
            N=a+59*d
            L=families(a,d)
            if L:
                assert bound>N
                data[d,a]=L;t+=len(L)
                print('open',d,a,N,L,flush=True)
                assert not families(a,d,bound)
            C[len(L)]+=1
        print('step',d,'counts',sorted(C.items()),'terminals',t,flush=True)
    assert {d:sum(len(z)for (h,a),z in data.items()if h==d) for d in (4,5,7,8,9)}=={4:4,5:16,7:21,8:1,9:0}
    assert data[4,3]==[(2,6)] and data[8,6]==[(4,9,11,12,475,477)]
    return data

```
