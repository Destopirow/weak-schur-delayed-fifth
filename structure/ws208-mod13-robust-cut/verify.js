"use strict";
const A=[[1,5,8,12],[2,3,10,11],[4,6,7,9]],ok=(x,D)=>D.every(d=>(x&(x<<d))===0);
const w=x=>{let s=0;for(;x;x&=x-1)s++;return s;};
const check=(x,y)=>{if(JSON.stringify(x)!==JSON.stringify(y))throw new Error(JSON.stringify(x));};
const stats=A.map(D=>{const out=Array(14).fill(0);
for(let z=0;z<8192;z++){
 const S=[...Array(13).keys()].filter(j=>z&(1<<j));
 if(S.every((a,k)=>S.slice(k+1).every(b=>!D.includes(b-a))))out[S.length]++;
}
return out.slice(0,7);});
for(const a of stats)check(a,[1,13,52,78,39,0,0]);
const isoMax=[0,0,0,0,0];
for(let z=0;z<8192;z++){
 const S=[...Array(13).keys()].filter(j=>z&(1<<j));
 if(S.some(x=>z&(1<<((x+1)%13))))continue;
 const iso=S.filter(x=>!A[0].some(d=>z&(1<<((x+d)%13)))).length;
 for(let k=0;k<isoMax.length&&k<=iso;k++)isoMax[k]=Math.max(isoMax[k],S.length);
}
check(isoMax,[6,6,6,5,4]);
let opt=0,legalFull5=0,witness;
for(let a=0;a<256;a++)for(let b=0;b<256;b++){
 if((a&b)||!ok(a,[1,2,4])||!ok(b,[3,5,6,7]))continue;
 const sz=w(a|b); if(sz>opt){opt=sz;witness=[a,b];}
 if((a|b)===31)legalFull5++;
}
check(opt,5);check(legalFull5,0);
const budgets=[];
for(let a=0;a<=4;a++)for(let b=0;b<=a;b++)for(let c=0;c<=b;c++)
 if(a+b+c<=4&&[a,b,c].reduce((z,e)=>z+Math.floor((e+1)/2),0)>2)budgets.push([a,b,c]);
check(budgets,[[1,1,1],[2,1,1],[3,1,0]]);
console.log(JSON.stringify({stats,isoMax,opt,witness,legalFull5,budgets}));