'use strict';
// Second exact replay: node replay.js
function replay(){
const P=[[1,4,6,13,15],[2,3,10,11,17],[5,7,8,9],[12,14,16]];
const c=d=>{let r=((d%35)+35)%35;return r===0?4:P.findIndex(S=>S.includes(Math.min(r,35-r)));};
const assert=(ok,label)=>{if(!ok)throw Error(label)};
for(let a=1;a<35;++a)for(let b=1;b<35;++b)if(c(a)===c(b))assert(c(a+b)!==c(a),'palette');
for(let a=1;a<=104;++a)for(let b=a+1;b<=104-a;++b)assert(c(a)!==c(b)||c(a)!==c(a+b),'even witness');
for(let i=0;i<69;++i)for(let j=i+1;j<69;++j)assert(c(i+1)!==c(j+1)||c(i+1)!==c(j-i),'difference witness');
for(let v=0;v<35;++v)for(let a=0;a<35;++a)for(let b=a+1;b<35;++b)if(a!==v&&b!==v)assert(c(a-v)!==c(b-v)||c(a-v)!==c(b-a),'deletion witness');
function search(n,q,sums){
 const F=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:(1<<c(Math.abs(i-j)))|((sums&&i+j+1<=n)?1<<c(i+j+1):0)));
 const size=(b)=>{let n=0;while(b){b&=b-1;n++;}return n;};
 let nodes=0;
 function sat(domain){
  nodes++;let i=-1;
  for(let z=0;z<n;++z)if(domain[z]&&(i<0||size(domain[z])<size(domain[i])))i=z;
  if(i<0)return true;
  for(let b=1;b<(1<<q);b*=2)if(domain[i]&b){
   const nxt=domain.slice();nxt[i]=0;
   let ok=true;
   for(let j=0;j<n;++j)if(nxt[j]&&(F[i][j]&b)){nxt[j]&=~b;if(!nxt[j]){ok=false;break;}}
   if(ok&&sat(nxt))return true;
  }
  return false;
 }
 const answer=sat(Array(n).fill((1<<q)-1));
 return {answer,nodes};
}
const residue=search(35,4,false),integer=search(69,5,true);
assert(!residue.answer&&residue.nodes===151,'residue result');
assert(!integer.answer&&integer.nodes===2882,'integer result');
return {residue,integer};
}
console.log(JSON.stringify(replay()));
