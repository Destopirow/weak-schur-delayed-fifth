# Addendum: exclude the 87-site equality case, giving a universal 86-site cap

Extends [the preceding hand proof](CAP-87.md). No numerical change to WS(5): this is a necessary constraint on all classes of a hypothetical five-colouring of [208], not existence of such a colouring. The only finite check is AP-free subsets of a 19-point interval, with explicit small replay below.

Assume an 87-site weakly sum-free colour C in a putative full weak five-colouring of [208]. The earlier cap already rules out larger c. Write m=min C, M=max C, B={b:b,2b∈C}, k=|B|. As before m≤67, C contains an even ≤134, and its difference gcd is one. We use the same exact DFST theorem and Lev–Smeliansky difference bound as in the 87 hand proof.

## 1. Updated track thresholds (now c=87)

Every doubled base is at least 86. The capacity after deleting 2b is G(208,b) and must now reach 86. In the earlier proof the new relevant values b<86 are exactly 43 and 61, since the old list was 29,30,44..60,87..104. At b29 at most one of the forced first sites in [6,29] is lost; the disjoint triples (6,7,13), (8,9,17) rule it out. At b30 at most two of the forced first sites in [1,28] are lost; the disjoint triples (1,2,3), (4,5,9), (6,7,13) rule it out. The old length-four/five argument works unchanged for 43≤b≤52, with loss s≤2b−86, and yields 2s≥5b−210, hence b≤38, impossible. The old length-three/four argument now works for 53≤b≤61, forcing at least 86−b first sites in [1,w] with w=208−3b. This is greater than floor((w+2)/2) throughout that range.

The minimum is at most 36. The old no-adjacency proof applies because m≤67 is not a doubled base. Its range 35..40 is now only needed for 37..40, with s=122−3m. Here 2s≤w and t=w−1>2s, and m−s>floor((m+2)/2), so the exact same induction reaches a contradiction. At 41..43 the capacities are 86,84,86. In the 44..52 case the reflected count is now at least 3m−122, still more than floor((5m−207)/2). In the 53..60 case use s=122−2m: both starting inequalities 2s+1≤w and w−1>2s+1 hold, as does the final min(w,m−2s−2)>s. For 62..67 the capacity 209−2m is below 87. At the one new equality m=61, all tracks have to be full: long residues r=0,...,25 occupy levels 1 and 3. Distinct sums from their occupied block [61,86] cover [123,171]; for every short r=26,...,49 (level 2 between 148 and 171) this forces level 1. Thus C contains [61,110]. Its distinct sums cover [123,219], intersecting the long tracks' occupied level 3.

## 2. The small AP-free census and consequences of equality

B is 3-term-AP-free by the distinct-summand condition, and lies in [86,104]. There are 220 such eight-subsets, none of size nine. The minimum count of their restricted pair sums is 19, attained by 50 eight-subsets. Here is a complete replay, portable Node.js (also runs as standalone JavaScript with console):

```js
'use strict';
let count8=0, count9=0, minSums=Infinity, attain=0;
const A=[];
function visit(first) {
  if (A.length===9) { count9++; return; }
  if (A.length===8) {
    count8++;
    const sums=new Set();
    for(let i=0;i<8;i++) for(let j=i+1;j<8;j++) sums.add(A[i]+A[j]);
    if(sums.size<minSums) { minSums=sums.size; attain=0; }
    if(sums.size===minSums) attain++;
  }
  for(let x=first;x<=104;x++) {
    let ok=true;
    for(let i=0;i<A.length;i++) for(let j=i+1;j<A.length;j++)
      if(A[i]+x===2*A[j]) ok=false;
    if(ok) { A.push(x); visit(x+1); A.pop(); }
  }
}
visit(86);
if(count8!==220 || count9!==0 || minSums!==19 || attain!==50) throw Error('bad census');
console.log(count8,count9,minSums,attain);
```

Adding the largest element can create a three-term progression only with that largest element as its final term, so the recursion visits every and only AP-free candidate of sizes eight or nine exactly once. In particular k≤8. From the exact identity C∩Δ(C)=B and Lev–Smeliansky,
- In the large-difference branch |Δ(C)|≥(3×87−4)/2=128.5. Thus 87+|Δ(C)|−k≥208, with equality needed; necessarily k=8, M=208 and C∪Δ(C)=[208].
- In the other branch m≥3×87−2k−M−1≥36. As m≤36, all the inequalities are tight, giving m=36, k=8, M=208 and again C∪Δ(C)=[208].

The prefix C∩[1,171] is strongly sum-free, since no doubled base is below 86. DFST and the existing min≤67 and even≤134 bound its size by 69. At least 18 points of C therefore lie in [172,208]. The restricted pair sumset S of B lies entirely in [172,208], is disjoint from C, and has at least 19 elements. Since this top interval has 37 points, we get both exact counts, C∩[172,208]=[172,208]∖S, and a prefix of size 69. DFST also forces 171 into C: a strong prefix of size 69, maximum ≤170 and containing our small minimum and an even cannot exist because 69>(2×170+4)/5.

## 3. Tail gaps rule out the equality by hand

Put E=max S=b_{k−1}+b_k, w=208−E≥1. Since E∉C and C∪Δ(C)=[208], E is a positive difference of C, so m≤208−E=w. All integers E+1 through 208 lie in C and supply the differences 1,...,w−1. We show w is a difference too:

* If w=1, the pair 171,172 is occupied (172 is below every restricted sum).
* If w=2 and 173∉S, use 171,173. Otherwise 173=86+87 is the only possible representation, so 86,87∈B and 88∉B by AP-freeness. Then 174∉S (only 86+88 was possible); use 172,174.
* If w≥3, at least one of E−1,E−2 does not belong to S. In fact if E−1 is represented, its pair must contain b_k: without b_k the maximum is b_{k−1}+b_{k−2}≤E−2. Therefore b_{k−2}=b_{k−1}−1. AP-freeness then gives b_k−b_{k−1}≥2, so without b_k the maximum sum is at most E−3. And the unique representation of E−2 using b_k would require b_{k−1}−2 in B, impossible by AP-freeness. This proves the claim. The selected E−1 or E−2 is in [172,208] (indeed E≥185 from eight distinct bases), hence is occupied, and adding w moves it to the occupied 207 or 206 respectively.

Thus every 1 through w is a positive difference of C. In particular m is such a difference, so m∈C∩Δ(C)=B, impossible since m≤36<86. The equality case is excluded and the universal class bound is 86.

