"use strict";
const assert=require("node:assert/strict");
function run(){
function enumerateWeak(m){const words=[],q=[];
 function go(){
  const z=q.length+1;if(z>m){words.push(q.join(""));return;}
  const banned=new Set(); for(let i=1;i<z-i;i++)if(q[i-1]===q[z-i-1])banned.add(q[i-1]);
  const size=new Set(q).size;
  for(let c=0;c<=size&&c<3;c++)if(!banned.has(c)){q.push(c);go();q.pop();}
 }
 go();return words;
}
const words9=enumerateWeak(9),words14=enumerateWeak(14),W13=enumerateWeak(13),X=[0,1,2].map(c=>"011022"+c+"220110");
let nodes=0;
function tracks(W,L,h,permitted,out,stop){
 let seen=0;const q=Array(L),len=W.length, x=[...W].map(Number);
 function go(t,b){
  nodes++;
  if(t===L){if(b!==h)return;seen++;if(stop)throw Error("unexpected witness "+W+":"+q.join(""));out?.push(q.map(i=>i<0?"-":i).join(""));return;}
  let forbid=0;for(let d=1;d<=len&&d<=t;d++)if(q[t-d]===x[d-1])forbid|=1<<q[t-d];
  for(let c=0;c<3;c++)if(!(forbid>>c&1)){q[t]=c;go(t+1,b);}
  if(b<h&&permitted(t)){q[t]=-1;go(t+1,b+1);}
 }
 go(0,0);return seen;
}
let hits27=0, hits20=0, joins=0;const byW=new Map(),allM=()=>true;
for(const W of words9){
 const out=[];hits27+=tracks(W,27,1,allM,out,false);
 for(const C of out){const [L,R]=C.split("-");if(C.indexOf("-")!==13||!X.includes(L)||!X.includes(R)||!X.some(x=>x.startsWith(W)))throw Error("27 classification");}
 // The only range in which an erasure is allowed in this stress case is [15,27].
 for(let h=0;h<=2;h++)tracks(W,41,h,t=>t>=14&&t<=26,null,true);
}
for(const W of words14){
 hits20+=tracks(W,20,1,allM,null,true);
 const out=[];tracks(W,19,1,allM,out,false);if(out.length)byW.set(W,out);
}
for(const [W,Vs] of byW)for(const x of Vs)for(const y of Vs){
 const both=x+"-"+y;let conflict=false;
 for(let i=0;i<19;i++)for(let j=20;j<39;j++)if(j-i<=W.length&&both[i]===both[j]&&both[i]===W[j-i-1])conflict=true;
 if(!conflict)throw Error("joining");joins++;
}
const strong=W13.filter(W=>[1,2,3,4,5,6].every(i=>W[i-1]!==W[2*i-1]));
if(strong.join("|")!==X.join("|")||hits27!==27||hits20!==0||joins!==7840)throw Error("census");
return {W9:words9.length,W14:words14.length,chronologicalNodes:nodes,hits27,hits20,joins,strong};
}
const stats=run();
assert.deepEqual(stats,{"W9":525,"W14":2856,"chronologicalNodes":89260233,"hits27":27,"hits20":0,"joins":7840,"strong":["0110220220110","0110221220110","0110222220110"]});
console.log(stats);
