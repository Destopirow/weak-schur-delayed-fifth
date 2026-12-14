"use strict";
const assert=require("node:assert/strict");
function run(){
const catalog=new Map();
function words(m){
 if(catalog.has(m))return catalog.get(m);const out=[],q=[];
 function rec(){
  const z=q.length+1;if(z>m){out.push(q.join(""));return;}
  let mask=0;for(let i=1;i<z-i;i++)if(q[i-1]===q[z-i-1])mask|=1<<q[i-1];
  for(let c=0;c<=Math.min(2,new Set(q).size);c++)if(!(mask>>c&1)){q.push(c);rec();q.pop();}
 }
 rec();catalog.set(m,out);return out;
}
function search(m,L,b){
 const all=new Map();let nodes=0,count=0;
 for(const w of words(m)){
  const adj=Array.from({length:L},()=>[[],[],[]]),Z=new Int8Array(L),dom=new Int8Array(L);
  Z.fill(-2);dom.fill(7);
  for(let i=0;i<L;i++)for(let j=i+1;j<L&&j-i<=m;j++){const c=+w[j-i-1];adj[i][c].push(j);adj[j][c].push(i);}
  const out=[];
  function rec(left,h) {
   nodes++;
   if(h>left)return;
   if(!left){if(!h)out.push(Array.from(Z,c=>c<0?"-":String(c)).join(""));return;}
   let i=-1,score=4;for(let k=L-1;k>=0;k--)if(Z[k]===-2){
    const c=dom[k],s=(c&1)+((c>>1)&1)+((c>>2)&1);
    if(s<score){score=s;i=k;if(!s)break;}
   }
   if(h<left)for(let c=0;c<3;c++)if(dom[i]>>c&1){
    Z[i]=c;const changes=[];let bad=false;
    for(const j of adj[i][c])if(Z[j]===-2&&dom[j]>>c&1){changes.push(j);dom[j]^=1<<c;if(!dom[j]&&!h)bad=true;}
    if(!bad)rec(left-1,h);
    for(const j of changes)dom[j]^=1<<c;
   }
   if(h){Z[i]=-1;rec(left-1,h-1);}
   Z[i]=-2;
  }
  rec(L,b);
  if(out.length){const d=new Set(out);if(d.size!==out.length)throw Error("duplicate assignments");all.set(w,out);count+=out.length;}
 }
 return {all,count,nodes,weak:words(m).length};
}
function legal(w,v){
 for(let j=1;j<v.length;j++)if(v[j]!=="-")for(let d=1;d<=w.length&&d<=j;d++)if(v[j-d]===v[j]&&w[d-1]===v[j])return false;
 return true;
}
function C(r,n){
 const T=[];const len=23-n,h=4-r;
 function rec(V,b){if(b<0)return;if(V.length===len){if(b===0)T.push(V);return;}
  if(!V.length||V.length+1===len){rec(V+"-",b-1);return;}
  for(const c of "012-")rec(V+c,b-(c==="-"));
 }
 rec("",h);return T;
}
const excl=[];
for(const [m,L,h]of [[17,27,2],[18,22,2],[19,23,3],[19,20,1]]){
 const z=search(m,L,h);if(z.count)throw Error("not excluded "+[m,L,h]);excl.push([z.weak,z.nodes]);
}
const profile=[];
for(let r=0;r<4;r++){
 const L=[18,19,21,22][r],z=search(19,L,r),mid=C(r,L),rows=[];
 let tries=0,entries=0,long=0;
 for(const [w,V]of z.all){
  const inD=V.map(()=>0),outD=V.map(()=>0),E=[];
  for(const x of mid)for(const [i,a]of V.entries())for(const [j,b]of V.entries()){
   tries++;if(legal(w,a+x+b)){E.push([i,j]);inD[j]++;outD[i]++;}
  }
  if(!E.length)continue;const common=V.flatMap((_,i)=>inD[i]&&outD[i]?[i]:[]),K=new Set(common);
  for(const i of common)if(E.filter(([x,y])=>x===i&&K.has(y)).length!==1||!E.some(([x,y])=>x===i&&y===i))throw Error("bad common graph");
  entries+=E.length;
  const longW=common.reduce((s,i)=>s+inD[i]*outD[i],0);long+=longW;rows.push([w,E.length,common.length,longW]);
 }
 profile.push({r,weak:z.weak,nodes:z.nodes,short:z.count,tries,entries,long,rows});
}
return {excl,profile};
}
const stats=run();
assert.deepEqual(stats,{"excl":[[2010,927729],[1176,562025],[710,1133658],[710,83146]],"profile":[{"r":0,"weak":710,"nodes":23924,"short":187,"tries":4653,"entries":1,"long":1,"rows":[["0010111202222021110",1,1,1]]},{"r":1,"weak":710,"nodes":154934,"short":2900,"tries":387120,"entries":10,"long":10,"rows":[["0010111202222021110",10,2,10]]},{"r":2,"weak":710,"nodes":353275,"short":408,"tries":2568,"entries":2,"long":2,"rows":[["0010111202222021110",2,2,2]]},{"r":3,"weak":710,"nodes":1329193,"short":5174,"tries":333564,"entries":52,"long":16,"rows":[["0010111202222021110",16,4,16],["0010111202222222011",36,0,0]]}]});
console.log(JSON.stringify(stats));
