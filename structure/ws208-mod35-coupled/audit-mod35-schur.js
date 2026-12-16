'use strict';
// Independent exact checker, no dependencies: node audit-mod35-schur.js
function must(p,msg){if(!p)throw Error(msg);}
const P=[[1,4,6,13,15],[2,3,10,11,17],[5,7,8,9],[12,14,16]];
const mod=x=>((x%35)+35)%35, bit=x=>1n<<BigInt(x);
const palette=new Map();
for(let k=0;k<4;k++)for(const x of P[k])for(const r of [x,35-x]){
  must(!palette.has(r),'inverse-pair overlap');palette.set(r,k);
}
must(palette.size===34&&!palette.has(0),'partition');
const c=x=>palette.get(mod(x))??4;
for(let a=1;a<35;a++)for(let b=1;b<35;b++)if(c(a)===c(b))must(c(a+b)!==c(a),'not strong sum-free');
function alpha(k) {
  const comp=Array.from({length:35},(_,i)=>Array.from({length:35},(_,j)=>j)
    .filter(j=>j!==i&&c(i-j)!==k).reduce((z,j)=>z|bit(j),0n));
  let best=[0],visits=0;
  function dfs(list,S){
    visits++;
    if(list.length>best.length)best=list;
    let avail=S;
    for(let j=1;j<35;j++)if(avail&bit(j)){
      avail^=bit(j);dfs([...list,j],avail&comp[j]);
    }
  }
  dfs([0],comp[0]);return {size:best.length,witness:best,visits};
}
const caps=P.map((_,k)=>alpha(k));
must(caps.map(x=>x.size).join()==='10,10,10,12','alpha');
const matrix=n=>Array.from({length:n},()=>new Uint8Array(n));
const mod35=matrix(35);
for(let a=0;a<35;a++)for(let b=a+1;b<35;b++)mod35[a][b]=mod35[b][a]=1<<c(a-b);
function accepts(B,v) {
  for(let i=0;i<v.length;i++)if(v[i]>=0)
    for(let j=i+1;j<v.length;j++)if(v[i]===v[j]&&(B[i][j]&(1<<v[i])))return false;
  return true;
}
for(let deleted=0;deleted<35;deleted++){
  const v=Array.from({length:35},(_,i)=>i===deleted?-1:c(i-deleted));
  must(v.filter(k=>k<0).length===1&&v.every(k=>k<4)&&accepts(mod35,v),'deletion');
}
function exhaustive(B,q) {
  const n=B.length;
  const nbr=Array.from({length:n},(_,i)=>Array.from({length:q},(_,k)=>{
    const out=[];for(let j=0;j<n;j++)if(B[i][j]&(1<<k))out.push(j);return out;
  }));
  const pop=x=>x.toString(2).replace(/0/g,'').length;
  let nodes=0, contradictions=0, branches=0;
  function visit(D){
    nodes++;
    const agenda=[];
    for(let i=0;i<n;i++)if(pop(D[i])===1)agenda.push(i);
    while(agenda.length){
      const i=agenda.pop(),g=D[i],k=31-Math.clz32(g);
      for(const j of nbr[i][k])if(D[j]&g){
        D[j]^=g;
        if(!D[j]){contradictions++;return null;}
        if(pop(D[j])===1)agenda.push(j);
      }
    }
    let smallest=q+1, pivot=-1;
    for(let i=n-1;i>=0;i--){
      const w=pop(D[i]);if(w>1&&w<smallest){smallest=w;pivot=i;}
    }
    if(pivot<0)return [...D].map(g=>31-Math.clz32(g));
    const S=D[pivot];
    for(let e=1;e<(1<<q);e<<=1)if(e&S){
      branches++;const X=D.slice();X[pivot]=e;
      const out=visit(X);if(out)return out;
    }
    return null;
  }
  const answer=visit(new Uint8Array(n).fill((1<<q)-1));
  if(answer)must(accepts(B,answer),'incorrect SAT witness');
  return {sat:!!answer,nodes,branches,contradictions};
}
function labels138(includeSum){
  const B=matrix(69);
  // Generate original legal triples before projecting them to pairs of odds.
  for(let x=1;x<=138;x++)for(let y=x+1;x+y<=138;y++){
    const z=x+y;let a,b,e;
    if((x&1)&&(y&1)){if(!includeSum)continue;[a,b,e]=[x,y,z];}
    else if((x&1)!==(y&1)) [a,b,e]=(x&1)?[x,z,y]:[y,z,x];
    else continue;
    must((a&1)&&(b&1)&&!(e&1)&&a<b,'parity');
    const i=(a-1)>>1,j=(b-1)>>1;
    B[i][j]|=1<<c(e/2);B[j][i]=B[i][j];
  }
  return B;
}
const difference=labels138(false),full=labels138(true);
const diffWitness=Array.from({length:69},(_,i)=>c(i+1));
must(diffWitness.filter(k=>k===4).length===1&&accepts(difference,diffWitness),'difference witness');
must(!accepts(full,diffWitness)&&diffWitness[0]===0&&diffWitness[3]===0&&c(4)===0,'witness violates 1+7=8');
const adapted=exhaustive(mod35,4), sum=exhaustive(full,5);
must(!adapted.sat&&!sum.sat,'expected UNSAT');
for(let x=2;x<=208;x+=2)for(let y=x+2;x+y<=208;y+=2)
  must(c(x/2)!==c(y/2)||c(x/2)!==c((x+y)/2),'invalid even skeleton');
console.log(JSON.stringify({caps,adapted,sum,difference_witness_verified:true,all_deletions_verified:35,even_through:208}));
