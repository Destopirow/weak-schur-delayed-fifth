# The finite part of the weak two-colour deletion law

Use δ₂(n) for the least number of deleted values in [n] leaving a weak two-colouring: x,y,x+y must not all have the same colour when x and y are distinct positive values. Combined with the separate elementary proof for n≥113, the exact statement for all positive n is

    δ₂(n) = 0                      for 1≤n≤8,
            floor((n−3)/5)         for n≥9.

This appendix closes only the finite range; the proof for n≥113 does not depend on it. No global five-colour bound is asserted.

## The reduction

String 00101110 weakly two-colours [8], and [9] is impossible. For direct verification normalize the first letter to 0, then append either letter unless two distinct earlier positions of this letter sum to the new index. The counts through lengths 1 to 9 are 1,2,3,5,6,5,3,1,0. This treats the lower bound through n=12. As in the tail proof, with m=floor((n−3)/5)≥1 and a=m+1, delete [m]. Give [a,2a] and [4a+3,5a+2] one colour, [2a+1,4a+2] the other, and truncate to n, proving the upper bound.

By restriction, for the remaining lower bounds it suffices to work at N=5m+3, m=2,...,21. Suppose H⊆[N] has exactly m−1 sites (pad if necessary) and [N] minus H has the supposed colouring. A good set of auxiliary integer points in {0,...,N} has no three distinct points in arithmetic progression and no positive difference in H. Colour the edges by their lengths. A triangle cannot be monochromatic because its two successive gaps are distinct. In particular a good six-set cannot exist: among five edges from a vertex, three have one colour and would force a triangle of the opposite colour. Every vertex of a good five-set similarly has exactly two edges of each colour.

For m≥4, greedily choose four points X starting at zero and appending the least larger integer keeping the set good. For k≤4 current points the forbidden or already visited positions are covered by

    (X + (H ∪ {0})) ∪ {2v−u : u,v∈X, u<v}.

Earlier rejections remain covered. Only the right endpoint of a progression needs checking. The union has at most km+k(k−1)/2≤4m+6 elements. Thus four anchors exist, with at least (5m+4)−(4m+6)=m−2 distinct possible individual extensions Y, all above the last anchor. Each extension has the same edge colours to the four anchors, since each anchor's three old edges force its fourth. If y<z in Y and z−y were not deleted, two anchors u would give y−u and z−u of this colour; at most one has y−u=z−y. This would violate the weak condition. Hence all positive differences of Y belong to H.

Consequently H contains the positive differences of some set Z of t=max(1,m−2) points with minimum 0 and maximum at most N−4. For m≥4 take m−2 elements of Y and subtract their minimum, initially at least 4. For m=2,3 simply use Z={0}; the implication is then vacuous.

## Exhaustive proof by short certificates

The verifier enumerates Z in increasing order. At a partial length a, let D be the actual distinct positive differences so far. Each later point adds at least its own value as a new difference to zero, larger than all previous differences. Therefore the remaining slack

    free = m−1−|D|−(t−a)

must be nonnegative. It starts at most two and never increases. A candidate y must leave t−a−1 larger positions available, and its insertion must add at most 1+free differences. If free=0 and the first positive point z is already present, then y−z must be an existing difference, so y≤max Z+z. These are the only prunes.

At a full Z, temporarily treat D as the forbidden set. Find and explicitly verify six points avoiding it and having no progression. If no further deletions remain, this settles the case. Otherwise, **every** possible completion H must hit at least one of those six points' positive differences to prevent a good six-set. Branch on each such value, adding it to the forbidden set and repeating with one less free slot. Overlaps between branches are harmless. The search for six points is only a witness generator; inability to find one would halt the replay with an error, not certify a branch. The direct checks verify each returned six-set independently of the generation rule.

All 42,014 six-set checks pass, including 39,069 terminal ones. The finite table is a complete verification, not an extrapolation in m.

## Replay

Node.js, no imports or solver. After the normalized counts for lengths 1–9, each output row gives m, the numbers of completed Z with free=0,1,2, the number of verified six-sets and the number of terminal six-sets. Different Z may have the same difference set.

    1 2 3 5 6 5 3 1 0
    2 0 1 0 11 10
    3 0 0 1 111 100
    4 0 0 19 2157 1948
    5 0 264 12 4409 4014
    6 528 201 9 4029 3721
    7 761 29 8 2172 2049
    8 402 35 7 1773 1655
    9 140 41 7 1579 1455
    10 179 47 7 1690 1560
    11 223 53 6 1688 1563
    12 272 50 6 1710 1588
    13 326 55 6 1825 1698
    14 385 60 6 1945 1813
    15 449 65 6 2070 1933
    16 518 70 6 2200 2058
    17 592 75 6 2335 2188
    18 671 80 5 2355 2214
    19 755 85 5 2500 2354
    20 844 90 5 2650 2499
    21 938 95 5 2805 2649

```javascript
// Standalone Node.js; no imports, solver or data files.
function check(x){if(!x)throw Error("failed proof check")}
function nine(){
  let V=["0"],counts=[1];
  for(let i=2;i<=9;i++){
    const next=[];
    for(const v of V)for(const c of "01"){
      let ok=true;
      for(let x=1;2*x<i;x++)if(v[x-1]===c&&v[i-x-1]===c)ok=false;
      if(ok)next.push(v+c)
    }
    V=next;counts.push(V.length);
    if(i===8)check(V.length===1&&V[0]==="00101110")
  }
  check(!V.length);return counts
}
function test(m){
  const N=5*m+3,t=Math.max(1,m-2),Z=[0],D=[],H=new Uint8Array(N+1);
  const cores=[0,0,0],X=[0],used=new Uint8Array(N+1);
  used[0]=1;
  let checks=0,leaves=0;
  function findSix(){
    const n=X.length;if(n===6)return true;
    next:for(let y=X[n-1]+1;y<=N-(5-n);y++){
      for(let x of X)if(H[y-x]||(2*x>=y&&used[2*x-y]))continue next;
      X.push(y);used[y]=1;
      if(findSix())return true;
      X.pop();used[y]=0
    }
    return false
  }
  function cover(free){
    check(findSix()&&X.length===6);checks++;
    const E=new Set();
    for(let i=0;i<6;i++){
      check(0<=X[i]&&X[i]<=N);
      for(let j=0;j<i;j++){
        const e=X[i]-X[j];check(e>0&&!H[e]);E.add(e);
        for(let k=0;k<j;k++)check(X[k]+X[i]!==2*X[j])
      }
    }
    while(X.length>1)used[X.pop()]=0;
    if(!free){leaves++;return}
    for(let e of E){
      H[e]=1;cover(free-1);H[e]=0
    }
  }
  function extend(){
    const a=Z.length,free=m-1-D.length-(t-a);check(free>=0&&free<=2);
    if(a===t){cores[free]++;cover(free);return}
    let top=N-4-(t-a-1);
    if(!free&&a>=2)top=Math.min(top,Z[a-1]+Z[1]);
    for(let y=Z[a-1]+1;y<=top;y++){
      const b=D.length;
      for(let i=0;i<a;i++){
        const h=y-Z[i];
        if(!H[h]){H[h]=1;D.push(h)}
        if(D.length>b+1+free)break
      }
      if(D.length<=b+1+free){Z.push(y);extend();Z.pop()}
      while(D.length>b)H[D.pop()]=0
    }
  }
  extend();
  return [m,...cores,checks,leaves]
}
console.log(nine().join(" "));
for(let m=2;m<=21;m++)console.log(test(m).join(" "));
```