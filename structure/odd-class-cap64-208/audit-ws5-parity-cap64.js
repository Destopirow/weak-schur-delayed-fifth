'use strict';
// Standalone, exact 1,458-case replay of the only anchor left by E(65)=190.
// Imported theorems (not replayed here): positive 208-word visits every colour
// by site 62; there is no four-colouring of [73] after <=2 omissions >=60.
const must=(p,msg)=>{if(!p)throw new Error(msg)};
const range=(a,b)=>Array.from({length:b-a+1},(_,k)=>a+k);
const M=104,s=65;
for(let k=1;k<=s;k++){
 const q=Math.floor(M/k),t=M-q*k;
 const e=(k%2)*((q+Number((k-1)/2<t))%2);
 const a=(M+Math.min(t,k-t)+e)/2;
 must(k<s?a<65:a===65,'anchor cap');
}
// The 26 mixed residue paths uniquely choose both endpoints in a maximum independent set.
const paths=range(0,25).map(r=>[r+s,r,s-1-r]);
for(const r of range(26,31))paths.push([r+s,r,s-1-r,2*s-1-r]);
paths.push([32,97]);
must(JSON.stringify(paths.flat().sort((a,b)=>a-b))===JSON.stringify(range(0,103)),'vertex cover');
const id=(a,b)=>a<b?a+','+b:b+','+a;
const listed=new Set();
for(const p of paths)for(let i=1;i<p.length;i++)listed.add(id(p[i-1],p[i]));
const expected=new Set();
for(let i=0;i<M;i++)for(let j=i+1;j<M;j++)
 if((2*j+1)-(2*i+1)===130 || (2*j+1)+(2*i+1)===130)expected.add(id(i,j));
must(listed.size===expected.size&&[...listed].every(e=>expected.has(e)),'graph exactly');
const oddIndices=range(39,90); // forced endpoints
const histogram={}, exampleTwo=[];
let total=0, noEarly=0, pairChecks=0;
function walk(i){
 if(i<32){
  // The three independent 2-subsets of this four-vertex path.
  const [a,b,c,d]=paths[i];
  for(const pair of [[a,c],[a,d],[b,d]]){
    oddIndices.push(...pair);walk(i+1);oddIndices.length-=2;
  }
  return;
 }
 for(const f of paths.at(-1)){
   const A=oddIndices.concat(f);
   must(A.length===65&&new Set(A).size===65,'maximum choice');
   total++;
   if(!A.some(v=>2*v+1<=62)){noEarly++;continue;}
   const odds=A.map(v=>2*v+1), forbid=new Set();
   for(let u=0;u<odds.length;u++)for(let v=u+1;v<odds.length;v++){
    forbid.add(odds[u]+odds[v]);forbid.add(Math.abs(odds[u]-odds[v]));pairChecks++;
   }
   const allow=range(1,73).filter(k=>!forbid.has(2*k));
   must(allow[0]===65&&allow.length<=2,'Late applies');
   const key=allow.join(',');histogram[key]=(histogram[key]||0)+1;
   if(allow.length===2)exampleTwo.push(A.filter(x=>x<39||x>90).sort((a,b)=>a-b));
 }
}
walk(26);
must(total===1458&&noEarly===192&&histogram['65']===1263&&histogram['65,68']===3
     &&Object.keys(histogram).length===2,'audited partition of the cases');
console.log({total,noEarly,countsLate:histogram,pairChecks,exceptionalFreeIndices:exampleTwo});
