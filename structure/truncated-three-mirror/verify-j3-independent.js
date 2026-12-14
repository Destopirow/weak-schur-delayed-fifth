"use strict";
const result=(()=>{
"use strict";
const A=(r,msg)=>{if(!r)throw Error(msg);};
function append(W,k){
 const n=W.length+1,ban=new Set();
 for(let x=1;2*x<n;x++)if(W[x-1]===W[n-x-1])ban.add(W[x-1]);
 const res=[];for(let c=0;c<k;c++)if(!ban.has(c))res.push(c);
 return res;
}
function floorWords(){
 const levels=[[[]]];
 for(let n=1;n<=24;n++){
  const X=[];
  for(const W of levels[n-1]){
   const k=Math.min(3,(W.length?Math.max(...W):-1)+2);
   for(const c of append(W,k))X.push([...W,c]);
  }
  levels.push(X);
 }
 return levels;
}
function rows(W,v,needOne=false){
 const F=Array.from({length:v},(_,i)=>Array.from({length:3},(_,c)=>Array.from({length:v},(_,j)=>j).filter(j=>i!==j&&W[Math.abs(i-j)-1]===c)));
 const bad=Array.from({length:v},()=>[0,0,0]),z=Array(v).fill(-1),out=[];
 function go(remaining){
  if(!remaining){out.push(z.join(""));return needOne;}
  let best=-1,d=4;
  for(let i=0;i<v;i++)if(z[i]===-1){
   let n=0;for(let c=0;c<3;c++)if(!bad[i][c])n++;
   if(!n)return false;
   if(n<d){d=n;best=i;}
  }
  for(let c=0;c<3;c++)if(!bad[best][c]){
   z[best]=c;for(const i of F[best][c])bad[i][c]++;
   if(go(remaining-1))return true;
   z[best]=-1;for(const i of F[best][c])bad[i][c]--;
  }
  return false;
 }
 go(v);return out;
}
const floor=floorWords();A(floor[24].length===0,"24");
const result=[],left39=[],words18=new Set();
for(let m=9;m<=23;m++){
 const v=m===9?21:m<=21?18:17;
 let pairs=0,nw=0,vs=new Set();
 for(const W of floor[m]){
   const V=rows(W,v);
   if([9,10,22].includes(m))A(rows(W,v+1,true).length===0,"upper "+m);
   if(V.length)nw++;pairs+=V.length;V.forEach(x=>vs.add(x));
   if(v===18)for(const x of V){
    words18.add(x);let C=[0,0,0];for(let i=0;i<9;i++)if(x[i]===x[17-i])C[+x[i]]++;
    A(C.join("")==="233"||C.join("")==="234","mirror counts");A(["00101112","00111102"].includes(W.slice(0,8).join("")),"prefix");
   }
   if(m===9)for(const Q of rows(W,19))left39.push(W.join("")+"3".repeat(11)+Q);
 }
 result.push([m,floor[m].length,v,pairs,nw,vs.size]);
}
let nodes=0,max=0,num=0;
function dfs(W){
 nodes++;
 if(W.length>max){max=W.length;num=0;}
 if(W.length===max)num++;
 for(const k of append(W,4))dfs([...W,k]);
}
for(const W of left39)dfs(Array.from(W,Number));
A(left39.length===7&&nodes===43316&&max===56&&num===48,"exact block10");
A(words18.size===5,"mirror list");
return {result,left39,block10:[max,num,nodes],mirror:Array.from(words18).sort()};
})();
const expected=[[9,525,21,2,1,2],[10,920,18,8,3,5],[11,1438,18,10,4,4],[12,2009,18,13,5,4],[13,2603,18,13,5,4],[14,2856,18,23,9,4],[15,2929,18,36,14,4],[16,2452,18,85,33,4],[17,2010,18,92,40,4],[18,1176,18,169,71,4],[19,710,18,187,77,4],[20,357,18,74,36,4],[21,151,18,8,8,1],[22,32,17,650,23,45],[23,3,17,100,3,40]];
if(JSON.stringify(result.result)!==JSON.stringify(expected))throw Error('row totals');
console.log(JSON.stringify(result,null,2));
