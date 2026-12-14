"use strict";
const fs=require("node:fs"),c=require("node:crypto");
function branch(rows){
 const m=62,codes=[0,1,2,3],atom=(x,c)=>4*(x-1)+c+1,w=(x,c)=>atom(x,c),v=(x,c)=>atom(m+x,c);
 const F=[];
 for(let i=1;i<=122;i++){
  const C=codes.map(c=>atom(i,c));F.push(C);
  for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)F.push([-C[a],-C[b]]);
 }
 for(let i=1;i<=m;i++)for(const c of codes){
  if(c>0)F.push([-w(i,c),...Array.from({length:i-1},(_,j)=>w(j+1,c-1))]);
  if(!rows.some(z=>parseInt(z[i-1],16)&(1<<c)))F.push([-w(i,c)]);
 }
 for(const c of codes){
  for(let i=1;i<=m;i++)for(let j=i+1;i+j<=m;j++)F.push([-w(i,c),-w(j,c),-w(i+j,c)]);
  for(let i=1;i<=60;i++)for(let j=i+1;j<=60;j++)F.push([-v(i,c),-v(j,c),-w(j-i,c)]);
 }
 const missing=c=>489+c;F.push(codes.map(missing));
 for(const c of codes)for(let i=1;i<=30;i++)F.push([-missing(c),-v(i,c),-v(61-i,c)]);
 const choose=j=>493+j;
 F.push(rows.map((z,j)=>choose(j)));
 for(let j=0;j<rows.length;j++)for(let i=1;i<=m;i++)for(const c of codes)
  if(!(parseInt(rows[j][i-1],16)&(1<<c)))F.push([-choose(j),-w(i,c)]);
 const n=492+rows.length;
 const bytes="p cnf "+n+" "+F.length+"\n"+F.map(r=>r.join(" ")+" 0\n").join("");
 return {bytes, meta:[n,F.length,c.createHash("sha256").update(bytes).digest("hex")]};
}
const cutting=[0,9,17,24,35,51], expected=[[501,13517,"e5d7025d978b5d3a9e45c01b11b42a7c20da2f562409bf25db27d06023575cf2"],[500,13093,"ad44addfc33572929d19cc0b36ab2f9b1aba73c0ed62452632a48925028ddffd"],[499,12857,"d482fe502ac1854bfb570ece38352fae67b4a769037378f6f54747a3be76c0f7"],[503,13581,"698041d5c8997a1044299f42eb739de4d6f04173917e43beee5b072234219043"],[508,14822,"7c1896a67a021dd5c41732e46893cf66a89597e6908f189e704a8cc4e5c86fc8"]];
const raw=fs.readFileSync('group62');
if(c.createHash('sha256').update(raw).digest('hex')!=='035e7a7f92c419575020bc4f1dca59cb06ac7365154e31b894534749027f0bd5')throw Error('Wrong support catalogue');
const groups=raw.toString('ascii').trim().split('\n').map(row=>row.split(/\s+/)[1]);
const results=Array.from({length:5},(_,j)=>branch(groups.slice(cutting[j],cutting[j+1])));
if(JSON.stringify(results.map(a=>a.meta))!==JSON.stringify(expected))throw Error('Unexpected formula');
if(process.argv[2]===undefined)console.log(JSON.stringify(expected,null,2));
else {const k=Number(process.argv[2]);if(!Number.isInteger(k)||k<0||k>=5)throw Error("branch 0..4 required");process.stdout.write(results[k].bytes);}
