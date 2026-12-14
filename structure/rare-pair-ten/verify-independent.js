"use strict";
const assert=require("node:assert/strict");
function run() {
 const N=208,all=Array.from({length:N},(_,i)=>i+1), D=d=>Array.from({length:9},(_,i)=>(i+1)*d);
 const geom=new Map();
 for(let d=1;d<=19;d++){
  const rows=Array.from({length:1+(d>>1)},()=>[]);
  for(const x of all){
   let r=x%d;
   if(r===0){if(x>9*d)rows[0].push([x/d,x]);}
   else if(r<=d/2)rows[r].push([(x-r)/d,x]);
   else {r=d-r;rows[r].push([(-x-r)/d,x]);}
  }
  for(const T of rows)T.sort((a,b)=>a[0]-b[0]);
  const sites=rows.flatMap(T=>T.map(q=>q[1])).concat(D(d));if(new Set(sites).size!==N||sites.length!==N)throw Error("row split");
  geom.set(d,rows);
 }
 const auth=Array(N+1).fill(0n), explicit=Array(N+1).fill(0n);let place=1n;
 function getDifference(P){
  const bad=Array(N+1).fill(false);
  for(let j=0;j<P.length;j++)for(let i=0;i<j;i++)bad[P[j]-P[i]]=true;
  return bad;
 }
 for(let q=2;q<=40;q++)for(let u=1;u<=Math.floor(q/2);u++){
  const m=1+Math.floor(31*q/(N+1));
  const residents=Array.from({length:N+1},(_,x)=>x*u%q);
  let P;
  for(let t=0;t<q;t++){
   const a=residents.flatMap((r,x)=>(r+q-t)%q<m?[x]:[]);if(a.length>=32){P=a;break;}
  }
  if(!P)throw Error("average did not produce a concrete witness");
  const diff=getDifference(P);
  for(const x of all){
   if(Math.min(residents[x],q-residents[x])>=m){if(diff[x])throw Error("modular witness failure");auth[x]|=place;}
   if(!diff[x])explicit[x]|=place;
  }
  place<<=1n;
 }
 let direct=0,fall=0,newDirect=0,visits=0;const counts=[];
 function pack(S){
  let C=-1n,D=-1n;for(const i of S){C&=auth[i];D&=explicit[i];}
  if(C){if(!D)throw Error("lost concrete witness");direct++;return;}
  fall++;
  if(D){newDirect++;return;}
  const forbid=new Set(S);
  for(let u=20;u>=1;u--){const T=[],seen=new Set;
   for(let i=0;i<=N;i++){
    const x=u*i%(N+1);if(seen.has(x))continue;seen.add(x);
    if(T.every(y=>!forbid.has(Math.abs(x-y))))T.push(x);
    if(T.length===32)return;
   }
  }
  throw Error("unpacked "+S.join(","));
 }
 for(let ab=0;ab<16;ab++){
  const missed=[16,17,18,19].filter((d,k)=>ab>>k&1),H=Array.from({length:19},(_,i)=>i+1).filter(d=>!missed.includes(d));
  const allowed=new Uint8Array(N+1).fill(1);allowed[0]=0;
  for(const d of missed)for(const x of D(d))allowed[x]=0;
  const hmask=Array(N+1).fill(0),candidatesByHit=H.map((d,k)=>D(d).filter(x=>allowed[x]).map(x=>{hmask[x]|=1<<k;return x;}));
  const memo=new Map([[0,0]]),pattern=[...new Set(hmask)];
  function LB(M){if(memo.has(M))return memo.get(M);
   const t=M&-M;let r=10;for(const p of pattern)if(t&p)r=Math.min(r,1+LB(M&~p));
   memo.set(M,r);return r;}
  const groups=[], buckets=Array.from({length:N+1},()=>[]),need=[];
  for(const d of missed){
   const q=geom.get(d).slice(1,1+Math.floor((d-1)/2));
   const tags=[];
   for(const T of q){
    const k=need.length;need.push(2);
    const eligible=T.map(([j,x])=>x).filter(x=>allowed[x]);
    T.forEach(([j,x],i)=>{if(allowed[x])buckets[x].push([k,T.length<24||i+1>=T.length-13&&i+1<=14?2:1]);});
    tags.push([k,eligible]);
   }
   groups.push({tags,half:d%2===0?1<<H.indexOf(d/2):0});
  }
  const S=[];let count=0;
  function rec(M){
   visits++;
   const b=9-S.length;if(LB(M)>b)return;
   let best=null;const choose=arr=>{const C=arr.filter(x=>allowed[x]);if(!best||C.length<best.length)best=C;};
   for(const {tags,half} of groups){
    let needN=(half&M)!==0?1:0;
    for(const [k,arr] of tags)if(need[k]>0){needN++;choose(arr);}
    if(needN>b)return;
   }
   for(let z=M;z;z&=z-1){const k=31-Math.clz32(z&-z);choose(candidatesByHit[k]);}
   if(best===null){if(b!==0)throw Error("extendable smaller core");count++;pack(S);return;}
   for(const x of best){
    allowed[x]=0;S.push(x); for(const [k,v]of buckets[x])need[k]-=v;
    rec(M&~hmask[x]);
    for(const [k,v]of buckets[x])need[k]+=v;S.pop();
   }
   for(const x of best)allowed[x]=1;
  }
  rec((1<<H.length)-1);
  counts.push(count);
 }
 return {counts,direct,fall,newDirect,visits,total:counts.reduce((a,b)=>a+b,0)};
}
const result=run();
assert.deepEqual(result.counts,[807003,0,34,0,114,0,3,0,28428,0,0,0,3,0,0,0]);
assert.equal(result.direct,834534);
assert.equal(result.fall,1051);
console.log(result);
