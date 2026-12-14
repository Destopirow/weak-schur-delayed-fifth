"use strict";
const fs=require("node:fs"), path=require("node:path"), zlib=require("node:zlib"), crypto=require("node:crypto"), assert=require("node:assert/strict");
function formula(rows,p){
 const G=[rows.slice(0,2),rows.slice(2,3),rows.slice(3,4),rows.slice(4,11)][p],w=(i,c)=>4*(i-1)+c+1,F=[];
 for(let i=1;i<=127;i++){
  const C=[0,1,2,3].map(c=>w(i,c));F.push(i>64&&i<=96?C.concat(508+i-64):C);
  for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)F.push([-C[a],-C[b]]);
 }
 for(let i=1;i<=64;i++)for(let c=0;c<4;c++){if(c)F.push([-w(i,c),...Array.from({length:i-1},(_,j)=>w(j+1,c-1))]);if(G.every(R=>!(R[i-1]&(1<<c))))F.push([-w(i,c)]);}
 for(let c=0;c<4;c++){
  for(let i=1;i<=64;i++)for(let j=i+1;j<=64-i;j++)F.push([-w(i,c),-w(j,c),-w(i+j,c)]);
  for(let i=1;i<=63;i++)for(let j=i+1;j<=63;j++)F.push([-w(64+i,c),-w(64+j,c),-w(j-i,c)]);
 }
 for(let i=509;i<=540;i++)for(let j=i+1;j<=540;j++)F.push([-i,-j]);
 let n=540;
 if(G.length>1){
  F.push(G.map((_,i)=>n+i+1));
  G.forEach((R,k)=>{for(let i=1;i<=64;i++)for(let c=0;c<4;c++)if(!(R[i-1]&(1<<c)))F.push([-n-k-1,-w(i,c)]);});n+=G.length;
 }
 return [n,F];
}
function replay(n,F,raw){
 const watch=Array.from({length:2*n+2},()=>[]),unit=[],list=[];
 const wi=v=>(v<0?1:0)+2*Math.abs(v), V=new Int8Array(n+1);let check=0,touches=0,conflicts=0;
 function save(C){
   if(C.length===0)return;
   if(C.length===1){unit.push(C[0]);return;}
   const i=list.length;list.push(C);watch[wi(C[0])].push(i);watch[wi(C[1])].push(i);
 }
 for(const C of F)save(C.slice());
 function rup(C){
   V.fill(0);const Q=[];
   const val=v=>v>0?V[v]:-V[-v];
   function enqueue(v){const z=val(v);if(z!==0)return z>0;V[Math.abs(v)]=v>0?1:-1;Q.push(v);return true;}
   for(const u of unit)if(!enqueue(u))return true;
   for(const c of C)if(!enqueue(-c))return true;
   for(let j=0;j<Q.length;j++){
    const f=-Q[j],W=watch[wi(f)];
    for(let k=0;k<W.length;){
     const i=W[k],A=list[i];touches++;
     if(A[0]!==f){if(A[1]!==f)throw Error("watch invariant");[A[0],A[1]]=[A[1],A[0]];}
     const other=A[1];if(val(other)===1){k++;continue;}
     let p=2;while(p<A.length&&val(A[p])===-1)p++;
     if(p<A.length){const m=A[p];A[p]=f;A[0]=m;W[k]=W.at(-1);W.pop();watch[wi(m)].push(i);continue;}
     if(!enqueue(other))return true;
     k++;
    }
   }
   return false;
 }
 let ended=false;
 for(const row of raw.trim().split("\n")){
   if(ended||!/^(-?[1-9][0-9]* )*0$/.test(row))throw Error("bad row "+check);
   const C=row.split(" ").map(Number);C.pop();
   if(C.some(x=>Math.abs(x)>n)||new Set(C).size!==C.length)throw Error("invalid lit "+check);
   if(!rup(C))throw Error("not RUP "+check+": "+row);check++;save(C);if(!C.length)ended=true;
 }
 if(!ended)throw Error("no empty");
 return [check,touches];
}
const H=s=>crypto.createHash("sha256").update(s).digest("hex");
const local=p=>path.join(__dirname,p),rowsStr=fs.readFileSync(local("groups64.txt"),"ascii");
assert.equal(H(rowsStr),"62dbb3521885f6875544bd4d1e7576d0eb4ac20ecbf42a34e1b9965ec587c82d");
const entries=rowsStr.trim().split("\n").map(s=>s.split(" "));
assert.equal(entries.length,11);assert.equal(entries.reduce((a,[n])=>a+Number(n),0),4034838);
const rows=entries.map(([,s])=>[...s].map(x=>parseInt(x,16)));
const manifest=JSON.parse(fs.readFileSync(local("manifest.json"),"ascii"));
for(const [j,t] of manifest.entries()){
 const [n,F]=formula(rows,j), dim="p cnf "+n+" "+F.length+"\n"+F.map(C=>C.join(" ")+" 0\n").join("");
 assert.equal(n,t.variables);assert.equal(F.length,t.clauses);assert.equal(H(dim),t.dimacs_sha256);
 const packed=fs.readFileSync(local(t.file));assert.equal(packed.length,t.gzip_bytes);assert.equal(H(packed),t.gzip_sha256);
 const unpacked=zlib.gunzipSync(packed);assert.equal(unpacked.length,t.raw_bytes);assert.equal(H(unpacked),t.raw_sha256);
 const [additions,touches]=replay(n,F,unpacked.toString("ascii"));assert.equal(additions,t.rup_additions);
 console.log({file:t.file,additions,touches});
}
