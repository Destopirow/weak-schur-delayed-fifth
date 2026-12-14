# The first nine multiples of 19 must be hit with at most eleven holes at [208]

**Claim.** In a weak three-colouring of [208] minus a set of at most eleven holes, at least one of 19,38,...,171 is a hole. Weak here forbids monochromatic x,y,x+y with distinct positive addends. This is a necessary condition; it does not say that eleven holes suffice, that they are impossible, or anything further about d=17,18.

We use two results already checked and published: the signed-track tests and the one-hole doubling lemma for d=19 in [the eleven-deletions proof](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/main/structure/rare-pair-eleven), and the [unbounded 28-point positive-difference bound](https://github.com/Destopirow/weak-schur-delayed-fifth/tree/main/three-color-differences/unbounded-28). We also use the established necessary hits D1 through D10 and D12 through D15 in the eleven-hole model. Here D_d={d,2d,...,9d}; the ones whose basic demand already exceeds eleven follow from the earlier track tests. The additional d=8,10,12 arguments are given in [the companion note](hits-8-10-12.md). **No additional W10 hypothesis is used.**

Pad to exactly eleven holes if needed. For purposes of contradiction the padding can avoid D19, since more than eleven other sites are available. Suppose D19 is intact. The nine disjoint signed rows of nonzero residues modulo 19 each have 22 sites. Each needs at least one hole: the intact D19 is a weak word on [9] and an occupied signed row of length 22 is impossible by the checked track bound.

Represent the rows by r=1,...,9, with residues ±r. Doubling runs around the cycle

    1, 2, 4, 8, 3, 6, 7, 5, 9.

When two successive rows of this cycle each have exactly one hole, the actual hole in the target row is twice the hole in the source and is at most 56, by the published one-hole lemma. If at most one signed row contains more than one hole, there are eight consecutive singleton rows. Their doubling chain is impossible: even seven singleton rows would force the last hole to be at least 64. So there are at least two nonsingleton rows. The complete budget eleven now implies **exactly two double rows with two holes each**, exactly seven singleton rows, and **no hole on the multiples of 19**.

## Exhaustive small arithmetic certificate

Choose the two double rows among the nine cycle rows, in cyclic array order. The singleton rows between the two cuts form two oriented chains, possibly one empty. A chain of length one can choose any physical site in its row, without a target bound. For a chain of length at least two, the holes must be x,2x,...,2^(L−1)x with the last at most 56. The replay tries every first site x and validates that the successive values belong to the expected physical rows. The empty chain has one empty assignment. These alternatives are exhaustive under the doubling lemma; they may retain impossible arrangements, which is harmless.

For each pair of chains, try every two-element subset in each double row. Retain it only if all the previously required D hits occur. For every retained eleven-element set S, greedily build a set X from 0,1,...,208 in increasing order, accepting a new integer whenever all its positive distances to previously selected points avoid S. In **every** retained case this attains 29. The program then explicitly checks all 406 distances, so a failed greedy ordering would not have been an exclusion. Each positive difference of X lies in the supposed three-coloured complement and inherits its weak colour constraints, contradicting the verified 28-point bound.

The counts are:

    pairs of double rows                                      36
    pairs with any permitted chain starts                      11
    assignments of the seven singleton holes                  42
    joint assignments including the four double-row holes  2,241,162
    assignments hitting D1…D10 and D12…D15                     80
    assignments with an explicit 29-point packing              80
    hit-complete assignments lacking a packing                  0

The search and a separate enumeration using a direct loop over all the joint assignments both gave these same completed counts. All 80 witnesses use the plain increasing ordering, with no heuristic fallback. Save the following block as replay.js and run with Node.js; it regenerates and checks the complete necessary census.

```js
'use strict';
const N=208,d=19,D=[1,2,3,4,5,6,7,8,9,10,12,13,14,15],goal=(1<<D.length)-1;
const C=[1,2,4,8,3,6,7,5,9];
function ensure(p){if(!p)throw Error('certificate failure')}
const R=Array.from({length:10},()=>[]),H=Array(N+1).fill(0);
for(let x=1;x<=N;x++){
 const r=x%d;
 if(r)R[Math.min(r,d-r)].push(x);
 for(let j=0;j<D.length;j++)if(x%D[j]===0&&x<=9*D[j])H[x]|=1<<j;
}
ensure(R.slice(1).every(a=>a.length===22));
for(let j=0;j<C.length;j++){
 const x=2*C[j]%d;
 ensure(Math.min(x,d-x)===C[(j+1)%C.length]);
}
function chain(L){
 if(!L.length)return [[]];
 if(L.length===1)return R[L[0]].map(x=>[x]);
 const P=[];
 for(let x of R[L[0]])if(x*2**(L.length-1)<=56){
   const Q=L.map((r,i)=>x*2**i);
   ensure(Q.every((x,i)=>R[L[i]].includes(x)));
   P.push(Q);
 }
 return P
}
const P=R.map(A=>{
 const B=[];for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)
   B.push([A[i],A[j],H[A[i]]|H[A[j]]]);
 return B
});
let cuts=0,nonempty=0,singletons=0,assignments=0,candidates=0;
for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
 cuts++;
 const E=chain(C.slice(i+1,j)),F=chain(C.slice(j+1).concat(C.slice(0,i)));
 if(E.length&&F.length)nonempty++;
 for(let a of E)for(let b of F){
   singletons++;
   const x=a.concat(b),h=x.reduce((f,k)=>f|H[k],0);
   ensure(x.length===7&&new Set(x).size===7);
   for(let [p,q,u] of P[C[i]])for(let [r,s,v] of P[C[j]]){
     assignments++;
     if((h|u|v)!==goal)continue;
     candidates++;
     const S=new Set(x.concat(p,q,r,s));
     ensure(S.size===11&&[...S].every(z=>z%d!==0));
     const A=[];
     for(let z=0;z<=N&&A.length<29;z++)if(A.every(y=>!S.has(z-y)))A.push(z);
     ensure(A.length===29&&A.every((z,i)=>A.slice(0,i).every(y=>!S.has(z-y))));
   }
 }
}
ensure(cuts===36&&nonempty===11&&singletons===42&&assignments===2241162&&candidates===80);
console.log('PASS',cuts,nonempty,singletons,assignments,candidates);
```
