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
