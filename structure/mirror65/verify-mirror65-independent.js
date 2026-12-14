
"use strict";
const fs=require("node:fs"), crypto=require("node:crypto");
const assert=require("node:assert/strict");
const raw=fs.readFileSync(process.argv[2]||"groups65.txt");
assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),"aa6ea04ff4fe861f6d6622416d881bd647002b61d5556c7321448b7a683c5434");
const rows=String(raw).trim().split("\n").map(line=>{const [n,z]=line.split(/\s+/);return [+n,z];});
assert(rows.length===7&&rows.reduce((a,b)=>a+b[0],0)===574939);
const seq=n=>Array.from({length:n},(_,i)=>i+1);
const W=seq(65),V=seq(60);
function labels(type){
 let coord=type===5?W.map(j=>5*j).concat(V.map(i=>Math.abs(5*(i-30)+1)),[7]):W.map(j=>3*j).concat(V.map(i=>8+3*(i-1)),[193]);
 assert(new Set(coord).size===126);
 const inv=new Map(coord.map((x,i)=>[x,i]));
 const ids=[],pairs=Array.from({length:126},()=>Array(126).fill(0n));
 for(let a=0;a<126;a++)for(let b=a+1;b<126;b++){
  const c=inv.get(coord[a]+coord[b]);if(c===undefined)continue;
  ids.push([a,b,c].sort((i,j)=>i-j).join(","));
  for(const [x,y,z] of [[a,b,c],[a,c,b],[b,c,a]])pairs[x][y]=pairs[y][x]=pairs[x][y]|(1n<<BigInt(coord[z]));
 }
 assert(ids.length===2824);
 return {coord,ids:ids.sort(),pairs};
}
const five=labels(5),three=labels(3);
assert.equal(JSON.stringify(five.ids),JSON.stringify(three.ids));
const bits=five.coord.map(x=>1n<<BigInt(x)),which=new Map(bits.map((x,i)=>[x,i]));
const whole=bits.reduce((a,b)=>a|b,0n), priority=bits.slice(65,125).reduce((a,b)=>a|b,0n),pair=five.pairs;
function run(z,color){
 const B=[0n,0n,0n,0n], C=[[],[],[],[]];let count=0;
 for(let i=0;i<65;i++){const m=parseInt(z[i],16);for(let k=0;k<4;k++)if(!(m&(1<<k)))B[k]|=bits[i];}
 for(let k=0;k<4;k++)if(k!==color)B[k]|=bits[125];
 function dfs(O){
  count++;if(count>700000)throw Error("cap reached");
  if(!O)return true;
  const [a,b,c,d]=B,h=a&b,j=c&d;
  if(h&j&O)return false;
  let Z=((h&(c|d))|(j&(a|b)))&O;
  const T=(O&priority)||O;
  if(!Z)Z=((h|j|((a|b)&(c|d)))&T)||((a|b|c|d)&T)||T;
  const u=Z&-Z,i=which.get(u);
  for(let k=0;k<4;k++)if(!(B[k]&u)){
   const prev=B[k];for(const j of C[k])B[k]|=pair[i][j];
   C[k].push(i);
   if(dfs(O^u))return true;
   C[k].pop();B[k]=prev;
  }
  return false;
 }
 assert.equal(dfs(whole),false);
 return count;
}
const R=rows.map(([n,z])=>seq(4).map(i=>run(z,i-1))),counts=R.flat();
assert.equal(counts.reduce((a,b)=>a+b,0),2142504);
assert.equal(Math.max(...counts),634015);
const w="001011102202222022121013033333033331013333303333301112220222220111";
const v="011122222222201113033330333111330333333330311102222220220110";
assert(w.length===66&&v.length===60);
for(let i=1;i<=66;i++)for(let j=i+1;i+j<=66;j++)assert(w[i-1]!==w[j-1]||w[i-1]!==w[i+j-1]);
for(let i=0;i<60;i++)for(let j=i+1;j<60;j++)assert(v[i]!==v[j]||v[i]!==w[j-i-1]);
const mir=new Set();for(let i=0;i<29;i++)if(v[i]===v[58-i])mir.add(v[i]);
assert.equal([...mir].sort().join(""),"123");
const v3="01112202222220111",w3="00101110220222202212101";
for(let i=0;i<v3.length;i++)for(let j=i+1;j<v3.length;j++)if(j-i<=23)assert(v3[i]!==v3[j]||v3[i]!==w3[j-i-1]);
for(let i=1;i<=23;i++)for(let j=i+1;i+j<=23;j++)assert(w3[i-1]!==w3[j-1]||w3[i-1]!==w3[i+j-1]);
console.log(JSON.stringify({cases:R,tripleCount:three.ids.length,vertices:three.coord.length,maxVertex:Math.max(...three.coord),visits:counts.reduce((a,b)=>a+b,0)}));
