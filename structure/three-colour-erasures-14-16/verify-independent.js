"use strict";
const assert=require("node:assert/strict");
function check(){
 const words=[],path=[];
 function weak(){
   const n=path.length+1;
   if(n===15){words.push(path.join(""));return;}
   let no=0;
   for(let i=1;i<n-i;i++)if(path[i-1]===path[n-i-1])no|=1<<path[i-1];
   for(let a=0;a<=Math.min(2,new Set(path).size);a++)if(!(no>>a&1)){path.push(a);weak();path.pop();}
 }
 weak();
 const templates=new Map(),cached=new Map();
 function template(W,L){
  const key=W+":"+L;
  if(!templates.has(key)){
   const adj=Array.from({length:L},()=>[[],[],[]]);
   for(let i=0;i<L;i++)for(let j=i+1;j<L&&j-i<=W.length;j++){const c=Number(W[j-i-1]);adj[i][c].push(j);adj[j][c].push(i);}
   templates.set(key,adj);
  }
  return templates.get(key);
 }
 let searches=0,nodes=0;
 function checkAt(W,L,H,all=false){
  const key=W+":"+L+":"+H.join();if(!all&&cached.has(key))return cached.get(key);
  searches++;
  const adj=template(W,L),A=new Int8Array(L),domains=new Int8Array(L);
  A.fill(-1);domains.fill(7);
  for(const x of H)A[x-1]=-2;
  const out=[];
  function go(){
   nodes++;
   let i=-1,min=4;for(let z=0;z<L;z++)if(A[z]===-1){
    const mask=domains[z];if(!mask)return false;
    const count=(mask&1)+((mask>>1)&1)+((mask>>2)&1);
    if(count<min){i=z;min=count;if(min===1)break;}
   }
   if(i<0){if(all)out.push(Array.from(A).map(c=>c===-2?"-":c).join(""));return true;}
   let yes=false;
   for(let c=0;c<3;c++)if(domains[i]>>c&1){
    A[i]=c;const changed=[];let bad=false;
    for(const j of adj[i][c])if(A[j]===-1&&domains[j]>>c&1){changed.push(j);domains[j]^=1<<c;if(domains[j]===0)bad=true;}
    if(!bad&&go()){if(!all)return true;yes=true;}
    for(const j of changed)domains[j]^=1<<c;
   }
   A[i]=-1;return yes;
  }
  const v=go();if(!all){cached.set(key,v);return v;}return out.sort();
 }
 function holes(w,L){return Array.from({length:L},(_,i)=>i+1).filter(i=>checkAt(w,L,[i]));}
 const B=words.filter(w=>holes(w,18).length),E=[];
 let joins=0,pass=0;
 for(const w of B){
  if(holes(w,20).length)throw Error("L20");
  for(let p=8;p<20;p++)for(let q=p+1;q<=20;q++)if(checkAt(w,27,[p,q]))throw Error("L27");
  let works=false;
  for(const l of [16,17,18,19])for(const x of holes(w,l))for(const y of holes(w,35-l)){
   joins++;if(checkAt(w,36,[x,l+1,l+1+y])){works=true;pass++;}
  }
  if(works)E.push(w);
 }
 for(const w of E){
  if(holes(w,19).length)throw Error("E L19");
  for(let p=2;p<20;p++)for(let q=p+1;q<=20;q++)if(checkAt(w,21,[p,q]))throw Error("E L21");
 }
 const C=words.filter(w=>checkAt(w,34,[17,18]));
 function valid(w,v){
  for(let j=1;j<=w.length;j++)for(let i=1;i<j&&i+j<=w.length;i++)if(w[i-1]===w[j-1]&&w[i+j-1]===w[i-1])return false;
  for(let i=0;i<v.length;i++)if(v[i]!=="-")for(let j=i+1;j<v.length&&j-i<=w.length;j++)if(v[i]===v[j]&&v[i]===w[j-i-1])return false;
  return true;
 }
 const seamData=[];
 for(const w of C){
  const ys=checkAt(w,16,[],true),rules=[];
  for(const [i,x] of ys.entries())for(const [j,y] of ys.entries()){
   const v=x+"--"+y;if(!valid(w,v))continue;
   const ext=[];for(const a of "012")for(const b of "012")if(valid(w+a+b,v))ext.push(a+b);
   if(ext.length!==1||ext[0]!=="10"||[..."012"].some(c=>valid(w+"10"+c,v)))throw Error("extension");
   rules.push([i,j]);
  }
  seamData.push({w,ys,rules});
 }
 for(const [w,v] of [["001011120222202221110","011120222222021110"],["00101110220222202212101","0-11102222022220111"],["001110220222201110","01110222022201110---01110222022201110"]])if(!valid(w,v))throw Error("direct witness");
 return {prefixes:words.length,B:B.length,E,joins,pass,searches,nodes,seamData};
}
const stats=check();
assert.deepEqual(stats,{"prefixes":2856,"B":111,"E":["00111022022220","00111022202220","00111022220220","00111022222220"],"joins":20544,"pass":24,"searches":92145,"nodes":3491319,"seamData":[{"w":"00110222022201","ys":["0111022022201110","0111022202201110","0111022222201110"],"rules":[[0,0],[0,1],[0,2],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2]]},{"w":"00110222202201","ys":["0111022022201110","0111022202201110","0111022222201110"],"rules":[[0,1],[0,2],[2,1],[2,2]]},{"w":"00110222222201","ys":["0111022022201110","0111022202201110","0111022222201110"],"rules":[[0,0],[0,1],[0,2],[1,0],[1,1],[1,2],[2,0],[2,1],[2,2]]}]});
console.log(stats);
