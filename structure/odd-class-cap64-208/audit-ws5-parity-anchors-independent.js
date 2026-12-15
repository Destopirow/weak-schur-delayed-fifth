'use strict';
const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
const need=(v,msg)=>{if(!v)throw Error(msg)};
const seq=n=>Array.from({length:n},(_,i)=>i);
function paths(M,s){
 const ray=r=>{const l=[];for(let x=r;x<M;x+=s)l.push(x);return l};
 return seq(Math.ceil(s/2)).map(r=>{
  const h=s-1-r;
  return r===h?ray(r):ray(r).reverse().concat(ray(h));
 });
}
function local(P,k){
 // Unconstrained increasing k-subsets of 0..len-k, shifted by the rank.
 const ans=[],Q=[];
 function rec(i,x){
  if(i===k){ans.push(Q.slice());return}
  for(let u=x;u<=P.length-2*k+1+i;u++){
   Q.push(P[u+i]);rec(i+1,u+1);Q.pop();
  }
 }
 rec(0,0);return ans;
}
function forbids(M,s){
  const E=[];
  for(let i=0;i+s<M;i++)E.push([i,i+s]);
  for(let i=0;i<s-1-i;i++)E.push([i,s-1-i]);
  return E;
}
const M=104;
let graphs=0,smallDP=0;
for(let n=1;n<=M;n++)for(let s=1;s<=n;s++){
 const ps=paths(n,s),V=ps.flat().sort((a,b)=>a-b);
 need(same(V,seq(n)),'disjoint total');
 const actual=ps.flatMap(P=>P.slice(1).map((v,j)=>[P[j],v].sort((a,b)=>a-b).join(','))).sort();
 need(same(actual,forbids(n,s).map(p=>p.join(',')).sort()),'path edges');
 const q=Math.floor(n/s),t=n%s,r=(s-1)/2;
 let cap=0;for(const P of ps){
   let take=-1, skip=0;
   for(const v of P)[take,skip]=[skip+1,Math.max(take,skip)];
   cap+=Math.max(take,skip); smallDP++;
 }
 const eps=s%2&&(q+Number(r<t))%2;
 need(cap===(n+Math.min(t,s-t)+eps)/2,'closed formula');
 if(n===M&&s<=64)need(cap<65,'small anchors');
 if(n===M&&s>=65&&s<=67)need(cap===s,'three anchors');
 graphs++;
}
const fs=[null,...seq(M).map(i=>forbids(M,i+1))];
let total=0,weakPairs=0;
const survivor=[],compat67={},late65={};
const table={};
for(let s=65;s<=67;s++){
 const P=paths(M,s), A=new Uint8Array(M);
 const caps=P.map(x=>Math.ceil(x.length/2));
 const O=P.map((p,i)=>seq(Math.min(caps[i],2)+1).map(d=>local(p,caps[i]-d)));
 const stats=seq(s-64).map(_=>[0,0,0]);
 function dfs(j,d,early){
  if(j<0){
   ++total;
   const m=s-d, R=stats[d];
   if(m===67){
    need(seq(60).every(i=>A[37+i]),'AP60 core');
    const allowed=seq(M).map(i=>i+1).filter(k=>fs[k].every(([x,y])=>!(A[x]&&A[y])));
    compat67[allowed.join(',')]=(compat67[allowed.join(',')]??0)+1;
   }
   if(!early){R[0]++;return}
   const avail=[];
   for(let k=m;k<=73;k++){
    let bad=false;for(const [x,y] of fs[k]){if(A[x]&&A[y]){bad=true;break;}}
    if(!bad)avail.push(k);
   }
   if(m===65&&s===65)late65[avail.join(',')]=(late65[avail.join(',')]??0)+1;
   if(avail.length<3){R[1]++;return}
   R[2]++;
   const inds=seq(M).filter(i=>A[i]);
   // Derive the globally blocked evens a different way, by pair sums/differences in original coordinates.
   const odds=inds.map(i=>2*i+1), banned=new Set;
   for(let i=0;i<odds.length;i++)for(let j=i+1;j<odds.length;j++){
    banned.add(odds[i]+odds[j]);banned.add(odds[j]-odds[i]);weakPairs++;
   }
   const allow=seq(M).map(i=>i+1).filter(i=>!banned.has(2*i));
   const C=odds.concat(allow.map(i=>2*i)).sort((a,b)=>a-b), T=new Set(C);
   const exactSpecial=C.every((x,i)=>C.slice(i+1).every(y=>!T.has(x+y)));
   survivor.push({m,s,inds,allow,exactSpecial});
   return;
  }
  const cs=O[j];
  for(let r=0;r<cs.length&&d+r<=s-65;r++)for(const a of cs[r]){
   for(const i of a)A[i]=1;
   dfs(j-1,d+r,early||a.some(i=>i<=30));
   for(const i of a)A[i]=0;
  }
 }
 dfs(P.length-1,0,false);table[s]=stats;
}
need(same(table,{65:[[192,1266,0]],66:[[72,171,0],[4548,17483,1]],67:[[36,18,0],[2328,2775,0],[74125,161225,0]]}),'matrix');
const expected=[30,32,34,36,38,...seq(56).map(i=>i+40),97,99,101,103];
need(same(survivor,[{m:65,s:66,inds:expected,allow:[66,68,70],exactSpecial:true}]),'equality');
need(compat67['67']===46&&Object.keys(compat67).length===9,'67-row compatibility histogram');
// For [208] the published E(65)=190 allows only anchors s<=65 for a >=65-odd class.
need(table[65][0][2]===0,'older E(65) eliminates the only anchor');
const holes=[66,68,70], blockers=[], dims=[];
for(const [h,last] of [[66,67],[68,69],[70,73]]){
 const P=[];
 for(let z=1;z<=last;z++)for(let x=1;2*x<z;x++){
  const y=z-x;
  if(z!==h&&x!==h&&y!==h)continue;
  if([x,y,z].some(v=>v!==h&&holes.includes(v)))continue;
  P.push([x,y,z].filter(v=>v!==h));
 }
 blockers.push({h,count:P.length,diff:P.filter(([x,y])=>y-x===h)});
}
need(same(blockers,[{h:66,count:33,diff:[[1,67]]},{h:68,count:33,diff:[[1,69]]},{h:70,count:35,diff:[[1,71],[2,72],[3,73]]}]),'blockers');
for(const N of [73,104]){
 const V=seq(N).map(i=>i+1).filter(i=>!holes.includes(i));const S=new Set(V);
 let triples=0;
 for(const z of V)for(let x=1;2*x<z;x++)if(S.has(x)&&S.has(z-x))triples++;
 const extra=N===73, aux=extra?4*(33+33+35):0;
 dims.push({N,triples,vars:4*V.length+aux,clauses:10*V.length+4*triples+(extra?3+12+2*aux:0)});
}
need(same(dims,[{N:73,triples:1185,vars:684,clauses:6263},{N:104,triples:2448,vars:404,clauses:10802}]),'CNF sizes');
console.log({graphs,smallDP,total,table,compat67,late65,survivor,weakPairs,blockers,dims});
