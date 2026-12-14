# Second addendum: universal 85-site cap for a weak five-colouring of [208]

This refinement excludes a class of size 86, giving the universal size cap of 85 for every colour in a hypothetical weak five-colouring of [208]. It does not establish existence, sharpness, or a new numerical bound on WS(5).

See the preceding [87-site](CAP-87.md) and [86-site](CAP-86.md) stages. The classical inputs there (WS(4)=66; exact DFST 1999 Thm 1.1; Lev–Smeliansky positive-difference form as Tran Lemma 2.5) are retained. The additional input is [Kneser's addition theorem](https://arxiv.org/abs/1303.3539): for a nonempty subset A in a finite abelian group, if H is the stabilizer of A−A then |A−A|≥2|A+H|−|H|. No SAT or search over colourings is used. Small AP-free enumeration and a divisor/inequality table are reproduced below.

Let C be a weakly sum-free colour class of size c=86, m=min C, M=max C, L=M−m, B={b∈C:2b∈C}, k=|B|. As previously, m≤67 and C contains an even ≤134 by WS(4)=66. It contains both parities and its difference gcd is one (otherwise a parity-only or grid bound rules out 86). Also C∩Δ(C)=B, and B is AP-free.

## 1. Large-class geometry for c=86

All doubled bases are ≥85. The track capacity after deleting 2b must reach 85; the only b<85 with G(208,b)≥85 are 29,30 and 43,...,61, just as in the c=87 case. For b29 at most two of the length-seven tracks starting at 6,...,29 are deficient; the three triples (6,7,13), (8,9,17), (10,11,21) among forced first positions are disjoint. At b30 at most three of the length-seven tracks starting at 1,...,28 are deficient; four disjoint triples there are (1,2,3), (4,5,9), (6,7,13), (8,10,18). The 43..52 proof now uses s≤2b−85 and 2s≥5b−210, giving b≤40 and a contradiction. The 53..61 case gives at least 85−b forced first sites in [1,208−3b], still above the elementary weak cap.

Also m≤38. As 2m∉C, use the no-adjacency tracks from the 87 and 86 proofs. For m=39,40,41 (q=5), use s=123−3m: with w=209−5m, t=w−1>2s and 2s≤w, the same induction contradicts the reflected-residue cap. At m=42 the capacity is 84. For m=43,...,52 (q=4), at least 3m−123 of the length-three short tracks are full, again above floor((5m−207)/2). For m=53,...,61 (q=3), use s=123−2m: 2s+1≤w and w−1>2s+1. The final count min(w,m−2s−2)>s for m≥54. At m=53 it gives exactly s=17 tracks (residues 0,...,16) missing their level 3, so they account for every unit of loss; all other tracks are full and have level 1 by the preceding propagation. Residue 0 also has level 1, namely the minimum m itself. There are now at most 16 missing level-1 sites, and the same final sum argument forces 19 tracks missing level 3, a contradiction. For m=62,...,67 the total capacity 209−2m≤85 gives the contradiction.

The prefix [1,169] is strongly sum-free in C and contains its minimum and an even. By DFST it has at most 68 sites, so the restricted pair sums S of B occupy at most 39−18=21 sites of [170,208]. The tiny AP-free census (same code as the preceding addendum but bounds 85,...,104, collecting both eight- and nine-subset profiles) is
   469 eight-sets; two nine-sets, each with 25 distinct restricted sums.
Therefore k≤8. Every B of size ≥9 would contain such a nine-subset. For clarity this numerical audit needs only the nine-set result:

```js
const P=[], sums9=[];
function go(first) {
  if (P.length===9) {
    const S=new Set();
    for(let i=0;i<9;i++) for(let j=i+1;j<9;j++) S.add(P[i]+P[j]);
    sums9.push(S.size); return;
  }
  for(let x=first;x<=104;x++) {
    let ok=true;
    for(let i=0;i<P.length;i++) for(let j=i+1;j<P.length;j++)
      if(P[i]+x===2*P[j]) ok=false;
    if(ok){P.push(x);go(x+1);P.pop();}
  }
}
go(85);
if(String(sums9)!=='25,25') throw Error(sums9);
```

## 2. Only the large-diameter branch survives

Lev–Smeliansky gives |Δ(C)|≥min((86+L−1)/2,127). Suppose L≤169, so its first expression is valid. From 86+|Δ(C)|−k≤M we get m≥257−2k−M≥33, and m≤38 forces k≥6 (even at M=208). Every point of S lies in [170,M], since both doubled tops exist; each is above L and therefore outside both C and Δ(C). There are at least 2k−3≥9 such points, by the elementary increasing chain of pair sums, so in particular at least three sites are uncovered. Thus 86+|Δ(C)|−k≤M−3, which strengthens the minimum inequality to m≥39, contradiction.

Hence L≥170 and |Δ(C)|≥127. Consequently M≥213−k≥205 and k≥213−M≥5.

## 3. Reflecting every doubled pair strengthens the modular lower bound

Project A=C−m to the cyclic group of order L: the two endpoints become one point, so |A|=85. Reflect C through M+m: for each b∈B, at least one of the reflections M+m−b, M+m−2b is absent. If both were present, b+(M+m−2b)=M+m−b would be a forbidden weak triple; its summands are distinct because 3b≥255>M+m. Doubled pairs are disjoint and reflection is injective. Thus there are at least k unmatched sites of C, none at either endpoint, and |A∪(−A)|≥85+k.

Project the positive differences to the same group, obtaining D of size |Δ(C)| (the possible positive distances 1,...,L project bijectively). Then D∪(−D)=A−A. Endpoint distances give both signs of every point of A in D, so D∩(−D) contains A∪(−A). Therefore
   |A−A| + 85 + k ≤ 2|Δ(C)| ≤ 2(M−86+k),
or |A−A|≤2M−257+k≤167.

Let the stabilizer of A−A have order h, index d=L/h. By Kneser, if the support Q of C modulo d has s residues, (2s−1)h≤|A−A|≤167 and sh≥85. This rules out h=1 and h=L. At d=2 the sole possible occupied residue would force a single parity, also impossible. The host [m,M] over Q has sh+1 physical sites: each class contains h sites except the common endpoint residue m≡M which has h+1. Exactly g=sh−85 of these sites are not in C.

For an actual doubled base b:
- With x in [m,min(M−b,m+b−1)] of residue b mod d, each pair (x,x+b) lies in the host, and the pairs are disjoint. All except possibly x=b require a hole. The length of this interval is min(b,L+1−b). Hence g≥floor(min(b,L+1−b)/d)−1.
- Independently, the disjoint pairs (b−jd,b+jd) for 1≤j≤floor((b−m)/d) are in the host and sum to the occupied 2b. They all require a hole, so g≥floor((b−m)/d).

Here is the complete parameter table after only the first inequality, deliberately ignoring $2b\le M$ at this first stage. The second stage imposes $2b\le M$. The other columns record possible b after also imposing the second inequality and the true eligible values of m from the Kneser magnitude bound.

| L | h | d | s | g | first test b | both tests b |
| --- | --- | --- | --- | --- | --- | --- | --- |
|170|5|34|17|0|104|none|
|176|11|16|8|3|98..104|none|
|187|11|17|8|3|104|none|
|198|11|18|8|3|85..89|none|
|180|15|12|6|5|98..104|98,99|
|195|15|13|6|5|85..90|85..90|
|198|33|6|3|14|see replay|not needed|

In each listed row (2s−1)h=165. Thus M≥207, m is 207−L or 208−L, and k≥6. At d=12 a row has too few possible bases; at d=13 it would need all [85,90], not AP-free. Here is independent table-building JavaScript; sorting the terminal rows by h then L presents the stated order. It enumerates numerical parameters only, not any physical C or choices of Q.

```js
const out=[];
for(let L=170;L<=207;L++) for(let h=2;h<L;h++) if(L%h===0) {
  const d=L/h;
  if(d===2) continue;
  for(let s=Math.ceil(85/h);s<=d&&(2*s-1)*h<=167;s++) {
    const g=s*h-85, K=(2*s-1)*h;
    const B1=[], B2=[];
    for(let b=85;b<=104;b++) {
      if(Math.floor(Math.min(b,L+1-b)/d)-1>g) continue;
      B1.push(b);
      for(let M=Math.max(L+1,205);M<=Math.min(L+38,208);M++) {
        if(K>2*M-257+8 || 2*b>M) continue;
        if(Math.floor((b-(M-L))/d)<=g) { B2.push(b); break; }
      }
    }
    if(B1.length) out.push([L,h,d,s,g,K,B1,B2]);
  }
}
out.sort((a,b)=>a[1]-b[1]||a[0]-b[0]);
const sig=out.map(([L,h,d,s])=>[L,h,d,s].join(':')).join(',');
if(sig!=='170:5:34:17,176:11:16:8,187:11:17:8,198:11:18:8,180:15:12:6,195:15:13:6,198:33:6:3') throw Error(sig);
console.log(JSON.stringify(out));
```

## 4. Eliminate the remaining modulus six profile

There are three occupied residue classes Q, 14 physical holes in their host and m=M−198 is 9 or 10. If r and r+m modulo 6 were both in Q, the pairs (x,x+m) with m≤x≤M−m and r≡x give at least floor((M−2m+1)/6)≥31 disjoint pairs in the host: the two residues are distinct. None can be simultaneously occupied because m is not doubled. This would exceed the hole budget. Thus Q avoids pairs at displacement m. For m=10, this gives at most one point each from the two 3-cycles under shift 4, fewer than three. At m=9, Q chooses one from each opposite pair modulo six, and contains 3 (the residue of m). The all-odd case is excluded. The other possibilities are exactly:
- Q={1,2,3}. Sixteen disjoint triples (13+6i,14+6i,27+12i) for i=0,...,15 require at least 16 holes.
- Q={3,4,5}. Use (10+6i,11+6i,21+12i) for i=0,...,15.
- Q={2,3,4}. The first 16 sites of residue 4 are 10,16,...,100. Let y be the total holes in residue 4 and x the holes in residue 2. At least 16−y≥2 of those small sites are occupied. Their distinct sums give at least 2(16−y)−3 forbidden sites in residue 2 in [m,M]. Therefore x+y≥29−y≥15, beyond the hole budget.

This exhausts L≥170 and proves the 85 cap.

The [independent checker](check-class-cap.js) also closes the modular case directly: it counts the translated pairs exactly, imposes both lower bounds on the number of doubled bases simultaneously, and tests whether the remaining bases contain a large enough AP-free subset. No parameter profile survives. This is an alternative finite check of the modular case, not a search over colourings.
