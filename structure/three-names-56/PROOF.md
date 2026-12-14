# A 56-site lower bound for any three colour names in a weak five-colouring of [208]

**Theorem.** Let χ colour [N]={1,...,N} with at most five named colours, with no monochromatic x,y,x+y for distinct positive addends. For any designated three of the five names, let H denote the union of their classes. Then

    N ≤ 2|H| + 98.

At N=208 the inequality is strict: |H|≥56, or equivalently the other two names together occupy at most 152 sites. The same 56-site condition holds on the first 208 sites of any longer colouring.

The general inequality is elementary and proved below from scratch. The strictness at 208 uses just one initial-interval exclusion: a colour absent through site 67 is impossible there. One may use the classical [WS(4)=66, Blanchard–Harary–Reis, Theorem 1 and §6](https://www.emis.de/journals/INTEGERS/papers/g7/g7.pdf#page=7), or the stronger previously verified [delayed fifth-colour theorem](https://github.com/Destopirow/weak-schur-delayed-fifth#readme) that at length at least 197 the first 62 sites already use all five colours. We use only the weaker cutoff 67. The result is a necessary condition for a five-colouring, not an assertion of attainability, a result about arbitrary uncoloured deletions, or a new numerical bound for WS(5).

## 1. Occurrences of differently coloured translates

We recall the recurrence in [§1, Lemma 1 of the endpoint note](https://github.com/Destopirow/weak-schur-delayed-fifth/blob/main/recursive/length-642/paper.md). The endpoint computation is not used.

Take distinct integer offsets i, with minimum offset zero, assigning pairwise distinct prescribed colours c_i. Count starts x at which every site x+i lies in the interval and has colour c_i. With f unused palette names the number is at most K(f), where

    K(0)=2,    K(f)=2+f K(f−1).

If starts exist let p be the first. For any later start y, if χ(y−p)=c_i the weak rule forces y−p=p+i. At most one such later start can exist: two starts 2p+i and 2p+j for distinct i,j would assign both prescribed colours to the site 2p+i+j. For a gap y−p of a new colour, take y−p as the new start, put that colour at offset zero and translate every old offset i to p+i. Induction proves the claim, including f=0. Thus five names give capacities 32 for two offsets and 10 for three. With just three names a single class has size at most 10. All three uses permit offset zero and the equal-addend exception.

## 2. The overlap inequality

Call the other two classes A,B and write a=|A|, b=|B|, h=|H|. If at most one of A,B is present, a single weakly sum-free class C satisfies 2|C|≤N+2: for nonempty C, the positive translates C−min C have size |C|−1 and meet C at most at min C. Hence N≤2h+2 in this case.

Otherwise let m=min A, n=min B and set

    H_A={z∈H:z+m∈A},    H_B={z∈H:z+n∈B}.

For x∈A with x>m, classify z=x−m. If z∈A, only x=2m is possible. If z∈B, the offsets 0,m prescribe B,A and give at most 32 choices. The remaining z belong to H_A. Hence

    a ≤ 1 + [2m∈A] + 32 + |H_A|,
    b ≤ 1 + [2n∈B] + 32 + |H_B|.

Split H_A∩H_B by the three possible labels j of z itself. The distinct offsets 0,m,n prescribe j,A,B, so each part has size at most 10. Thus

    a+b ≤ 68 + |H_A∪H_B| + |H_A∩H_B| ≤ 68+h+30,

proving N≤2h+98.

## 3. Consequences of equality at 208

Suppose N=208 and h=55, the only case still to exclude. Then a+b=153, all upper bounds in Section 2 are tight, and in particular 2m∈A and 2n∈B. Interchange A,B if necessary so m<n. Before m only the three names of H appear, so m≤31 by the three-name capacity in Section 1. The initial-interval exclusion from the introduction gives n≤67.

For C equal to A or B write d=min C, c=|C| and r_C=|C∩[1,2d]|. Consider only positive positions in C−d and C−2d. These sets are disjoint: if z>0 belonged to both then d,z+d,z+2d would give a forbidden triple, since z+d>d. Their sizes are c−1 and c−r_C. Their union meets C in at most two positions, namely d and 2d; it meets the other designated class in at most 2·32 by the two-offset bound applied separately to each shift. It meets H in at most 55 positions. Consequently

    2c ≤ 122 + r_C,      r_C ≤ d+1.

Adding both rank lower bounds gives r_A+r_B≥2·153−244=62. Since the two disjoint sets counted by these ranks lie within [m,2n], we also have

    m+n≥60,      2n−m+1≥62.                              (1)

There is another bound. Remove the site 2d from C. The remaining class has no difference d or 2d: the only possible original pairs would be d,2d and 2d,4d. On any interval of length L a set avoiding distances d,2d has at most

    G(L,d) = d floor(L/(3d)) + min(d,L mod (3d))

points. In each consecutive block of length 3d at most one point per residue modulo d is possible; the same argument handles the shorter remainder. Applying this on [d,208] yields

    c ≤ M(d) := min(1+G(209−d,d), floor((123+d)/2)).        (2)

Here the second bound is the preceding rank inequality. For clarity, the small integer filter from (1) and (2) is given in full. On d=1,...,31 the maximum M is 75 and on d=1,...,67 it is 82. Thus a≥71 and b≥78. All remaining individual entries are

    m with M(m)≥71, m≤31:    19  24  25  26  27
    M(m):                    71  73  74  74  75
    n with M(n)≥78, n≤67:    39  40  41  42  43  44
    M(n):                    79  81  82  82  81  78

For each pair retain only m<n, n≠2m, (1), and M(m)+M(n)≥153. This leaves exactly

    (19,41), (19,42), (24,43), (25,43), (27,44).

These tiny tables require no solver. For example, the following independent integer loop reproduces the pair list with no preselected tables.

    def G(L,d):
        return d*(L//(3*d)) + min(d,L%(3*d))
    def M(d):
        return min(1+G(209-d,d), (123+d)//2)
    print([(m,n) for m in range(1,32) for n in range(m+1,68)
           if n!=2*m and m+n>=60 and 2*n-m+1>=62 and M(m)+M(n)>=153])

## 4. A forced interval with too few holes

In every remaining case, put u=max(n,2m+1), v=2n. At most one site of [u,v] is outside B. For m=19 this follows from a≤71, b≥82 and r_B≥2b−122≥42 while [n,2n] has at most 43 sites. For m=24,25,27, the interval [m,2n] has size at most 63 and the two rank sets occupy at least 62 of those sites. In [u,v] only the B rank set can occur.

Every integer of I=[2u+3,2v−3] is the sum of two distinct B sites in [u,v]. Indeed each integer in this range has at least two disjoint representations by distinct addends from the whole interval: in the lower half up to u+v take the first addend u or u+1; in the upper half reflect about (u+v)/2. One missing position cannot destroy both representations.

Thus I contains no B. Its A positions avoid differences m,2m, since 2m lies below I. Counting also the first m−1 sites, which belong to H, gives

    h ≥ m−1 + |I| − G(|I|,m).

The values are

    m   n     [u,v]       I         |I|   G    lower bound on h
    19  41    [41,82]    [85,161]    77   38    57
    19  42    [42,84]    [87,165]    79   38    59
    24  43    [49,86]   [101,169]    69   24    68
    25  43    [51,86]   [105,169]    65   25    64
    27  44    [55,88]   [113,173]    61   27    60

Every row contradicts h=55, completing the proof.