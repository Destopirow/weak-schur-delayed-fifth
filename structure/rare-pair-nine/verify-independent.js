"use strict";
const assert=require("node:assert/strict");
function run(){
const N=208,V=Array.from({length:N},(_,i)=>i+1),W=[],q=[];
function weak(t){
 if(t===10){W.push(q.slice());return;}
 const f=new Set();for(let a=1;a<t-a;a++)if(q[a-1]===q[t-a-1])f.add(q[a-1]);
 for(let c=0;c<=Math.min(2,new Set(q).size);c++)if(!f.has(c)){q.push(c);weak(t+1);q.pop();}
}
weak(1);
let search=0;const allowed=new Set();
function solve(w,n,h){
 const U=new Array(n);
 function rec(i){
  search++;
  if(i===n){if(n===22)throw Error("22 full");allowed.add(h+1);return;}
  if(i===h){U[i]=-2;rec(i+1);return;}
  let mask=0;for(let j=Math.max(0,i-9);j<i;j++)if(U[j]===w[i-j-1])mask|=1<<U[j];
  for(let k=0;k<3;k++)if(!(mask>>k&1)){U[i]=k;rec(i+1);}
 }
 rec(0);
}
for(const w of W){solve(w,22,-1);for(let h=0;h<24;h++)solve(w,24,h);}
const demands=[];
for(let d=1;d<=19;d++){
 const row=Array.from({length:1+(d>>1)},()=>[]);
 for(const x of V){
  const m=x%d;
  if(!m){const j=x/d;if(j>9)row[0].push([j,x]);continue;}
  const r=Math.min(m,d-m);
  const j=m===r?(x-r)/d:(-x-r)/d;
  row[r].push([j,x]);
 }
 for(const T of row)T.sort((a,b)=>a[0]-b[0]);
 const signs=row[0].length+row.slice(1).reduce((a,b)=>a+b.length,0);
 if(signs!==199||row.some(T=>T.some(([j],k)=>k>0&&j!==T[k-1][0]+1)))throw Error("physical rows");
 let demandsD=0;
 for(const T of row){
  demandsD+=T.length>=22?Math.floor(T.length/14):0;
  if(d===17&&T.length>=22)for(const j of allowed){
   if(T.length===25&&!(allowed.has(j-1)))continue;
   if(T[j-1][1]>29)throw Error("d17 position");
  }
 }
 demands.push(demandsD);
}
const jobs=[1,2,3,4,5,6,7,8,9,10,12,14,15,18],mm=(1<<jobs.length)-1;
const options=V.map(x=>[x,jobs.reduce((m,d,i)=>x%d===0&&x/d<=9?m|(1<<i):m,0)]).filter(([,m])=>m!==0);
const found=new Map();
function hit(mask,A){
 if(mask===mm){if(A.length<4)throw Error("small hit");const a=A.slice().sort((x,y)=>x-y);found.set(a.join(","),a);return;}
 if(A.length===4)return;
 let next;for(let i=0;i<jobs.length;i++)if(!(mask>>i&1)){
  const J=options.filter(([,m])=>m>>i&1);if(!next||J.length<next.length)next=J;
 }
 for(const [x,m]of next)hit(mask|m,A.concat(x));
}
hit(0,[]);
let min=209, tested=0,best;
const ranges=[11,13,17,19].map(d=>Array.from({length:9},(_,i)=>d*(i+1)));
function leaf(A){
 if(A.length<8){for(const x of ranges[A.length-4])leaf(A.concat(x));return;}
 const S=new Set(A),P=[];
 for(let x=0;x<=208;x++)if(!P.some(y=>S.has(x-y)))P.push(x);
 tested++;
 if(P.length<min){min=P.length;best=[A,P];}
}
for(const A of found.values())leaf(A);
return {wordCount:W.length,search,allowed:[...allowed].sort((a,b)=>a-b),demands,cores:[...found.keys()].sort(),tested,min,best};
}
const r=run();
assert.equal(r.wordCount,525);
assert.deepEqual(r.allowed,[11,12,13,14]);
assert.equal(r.tested,13122);
assert.equal(r.min,36);
console.log(r);
