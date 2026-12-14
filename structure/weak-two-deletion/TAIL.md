# The exact two-colour deletion number for every n ≥ 113

Let δ₂(n) be the least number of sites one must delete from [n]={1,...,n} so that the remaining set admits a weak Schur two-colouring. Thus x,y,x+y cannot be present and monochromatic for distinct positive x,y. Unlike a strong Schur condition, this allows x and 2x to share a colour.

**Theorem.** For every n≥113,

    δ₂(n) = floor((n−3)/5).

Consequently the maximum size of a subset of [n] that is the union of two weakly sum-free sets is n−floor((n−3)/5). In any weak colouring of [n] with more palette names, the sites outside any two named classes number at least floor((n−3)/5). At n=208, any pair therefore occupies at most 167 positions and any three of five names at least 41. No attainability in a full five-colouring is asserted. The proof is elementary and independent of all numerical searches.

## Construction and reduction

Write m=floor((n−3)/5), so 5m+3≤n≤5m+7. Put a=m+1. Delete [m] and colour [a,5a+2] by

    red    [a,2a] ∪ [4a+3,5a+2],
    blue   [2a+1,4a+2],

then truncate at n. Two distinct low reds sum into the blue interval, any red sum involving a high red exceeds 5a+2, and two distinct blues sum to at least 4a+3. This proves the upper bound.

It suffices to prove the lower bound at N=5m+3 for every m≥22, since restricting a colouring to [N] cannot increase its number of deleted sites. Suppose by padding if needed that exactly m−1 sites H are deleted and all other values of [N] weakly two-coloured.

## The four-anchor argument

Consider auxiliary points in I={0,...,N}. A set is good if no three distinct points form an arithmetic progression and all positive differences avoid H. Colour an edge by its positive length's colour. No triangle in a good set is monochromatic, since its two successive gaps are distinct and sum to the third length.

A good six-set is impossible. At any vertex at least three incident edges have one colour; the three other endpoints would form a triangle of the other colour. In a good five-set each vertex similarly has exactly two incident edges of each colour.

Starting at 0, greedily select the least larger integer keeping the set good, until there are four points X. Indeed for a current prefix X of k points, all integers through its last member have been selected or rejected and lie in

    (X + (H ∪ {0})) ∪ {2v−u : u,v∈X, u<v}.

Every earlier rejection remains covered; the only new progression when appending a largest point has that point as the right endpoint. Any larger integer outside this union is admissible. At k≤4 the union has size at most km+k(k−1)/2≤4m+6. Thus the construction succeeds, and for the final X there is a set Y of at least (5m+4)−(4m+6)=m−2 positions, all above X, each separately extending X to a good five-set.

The edge colours from an extension y to X are independent of y: at each anchor the three fixed edges inside X force the fourth incident colour. The four edges to y have two of each colour. If y<z in Y and z−y is not deleted, there are two anchors u for which y−u and z−u have the colour of z−y. At most one has y−u=z−y. The other gives a forbidden triple. Therefore **every positive difference of Y belongs to H**.

## The forced progression of deleted sites

Write t=|Y|≥m−2, L=max Y−min Y, and let D be its positive differences. In the cyclic group modulo L let T be the image of Y−min Y and U the image of D. We have |T|=t−1, |U|≤m−1 and T⊆U∩(−U), by taking differences to both endpoints and using L itself for zero. Hence

    |T−T| ≤ |U ∪ (−U)| ≤ 2(m−1)−(t−1) ≤ m+1 < 3|T|/2.

This forces T−T to be a subgroup. For a=x−y with x,y∈T, the sets T−x and T−y inside T−T intersect in at least 2|T|−|T−T|>|T|/2 elements. Equivalently more than half the w∈T have w+a∈T. For any a,b∈T−T choose w working for both to see a−b∈T−T.

Let k=|T−T| and g=L/k. Since 0∈T, the t points of Y−min Y are multiples of g. Dividing by g gives t≥m−2 points in {0,...,k}, where m−3≤k≤m+1. At most k−m+3≤4 points are missing. Each j from 1 through m−3 is a difference. If j>k/2 the k−j+1 pairs at distance j are disjoint, more numerous than the missing points. Otherwise there are at least eleven pairs and at most eight destroyed by the missing points. Consequently

    g[1,m−3] ⊆ H,    1≤g≤5,

where the final inequality follows from 6(m−3)>5m+3. Just two other forbidden distances remain, called extras. We show in each of the five cases that a good six-set exists after all.

## Constructing the contradictory six-set

**Case g=1.** Starting at zero use five consecutive gaps a,b,a,c,a with a,b,c distinct, each at least m−2, and total at most N. The sums of j consecutive gaps all lie in [j(m−2),j(m−2)+13], disjoint for different j because m−2>13. Thus a progression would require two adjacent blocks of equal length with equal sums. This is impossible for length one and for length two since b≠c.

Call an extra small if below 2(m−2). If both are small, take the three least allowed gaps above m−3 in increasing order. They are at most m,m+1,m+2 respectively, giving total at most 5m+3. All longer sums avoid the extras.

Otherwise take the least allowed a above m−3. If a=m−2 choose b,c among the allowed values from m−1 through m+4; if a=m−1 choose from m through m+3. There are at least four candidates, or six if no extra is small. Every pair gives total at most N. The longer gap sums are

    a+b, a+c;   2a+b, 2a+c, a+b+c;   2a+b+c;   3a+b+c.

By the disjoint ranges, each non-small extra forbids at most one individual candidate and at most one value of b+c. After excluding individual candidates there are still at least three, yielding at least three distinct pair sums, enough to avoid both extras.

**Case g=2.** Choose distinct a,b among m−2 through m+1 with 2a,2b,2(a+b) not deleted. If two individual choices are lost, neither extra can block the sum of the other two. Otherwise at least three choices remain, giving at least three sums. Put P={0,2a,2(a+b)} and take P∪(w+P) for an odd w in [1,m−3]. The points fit because a+b≤2m+1.

Neither triple contains a progression. A mixed one must have its two endpoints of one parity and its midpoint of the other. Thus w is the absolute difference between a midpoint of P and a member of P. The only possibility below min(a,b) is |a−b|. Each extra e excludes at most four more w, since cross distances are |w±s| with s∈{0,2a,2b,2(a+b)} and w is smaller than any positive s there, requiring w=|e−s|. There are at least ten odd choices and at most nine exclusions.

**Case g=3.** Choose t among 3(m−2),3(m−1),3m outside H. Use pairs {z,z+t} for z=0,x,y with x≡1, y≡2 modulo 3, in [1,2m+3]. The points fit. For each new start z, a previous start v and an extra e exclude at most one choice: in z−v+jt=±e, j=−1,0,1, the nonzero residue z−v fixes at most one sign and the allowed interval has length less than t.

A progression must have one point of each residue, since two equal residues would force all three equal. Therefore one of 2x−y, 2y−x, x+y must be a multiple of t. Each of the first two expressions lies strictly between −t and 2t, and the last strictly between 0 and 2t. For fixed x this excludes at most five y. Each residue offers at least fifteen starts, more than the at most four cross-distance and five progression exclusions.

**Case g=4.** Choose t among 4(m−2),4(m−1),4m outside H. Start with 0,t,x,x+t where x≡1 modulo 4 lies in [1,m+3]. Each extra excludes at most one choice, as x,t−x,t+x have disjoint ranges (t>2(m+3)). There are at least seven choices. These four points have no progression: the two endpoints would have equal parity, and their midpoint has that same parity since 4 divides t, with no third point of that parity.

Now add one point in each of residues 2,3 modulo 4. At each step at least 28 candidates exist. Each extra e eliminates at most four candidates: for each sign only the at most two previous points of a prescribed residue can give a target at distance e. A new endpoint 2u−v has at most five choices of u and then at most two v in the required residue. A new midpoint has at most five possibilities: each of the at most five previous u admits at most two partners v with prescribed u+v modulo 4, and each unordered pair is counted twice. Thus at most 8+10+5=23 exclusions apply.

**Case g=5.** Start with 0,t with t among 5(m−2),5(m−1),5m outside H. Add a point in each of the four other residues modulo 5. At each step at least m≥22 candidates exist. As before the extras exclude at most eight. Each of the at most ten previous pairs forbids at most one additional choice in the target residue: for distinct residues u,v the three possible completions 2u−v, 2v−u, (u+v)/2 have distinct residues modulo 5. Equal source residues force the same residue and are irrelevant.

All constructed sets lie in I. Every difference divisible by g was either directly checked against H or is a pair spacing chosen outside H, and the other differences need only avoid the two extras. Each case therefore contradicts the impossibility of a good six-set, finishing the proof.