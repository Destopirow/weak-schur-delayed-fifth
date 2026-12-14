const W="0011202110",V="0112022102-01112022102";
if(W.length!==10||V.length!==22||V.indexOf("-")!==10)throw Error("size");
for(let x=1;x<=W.length;x++)for(let y=x+1;x+y<=W.length;y++)
 if(W[x-1]===W[y-1]&&W[x-1]===W[x+y-1])throw Error("weak W broken");
let occupied=0;
for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length&&j-i<=W.length;j++)
 if(V[i]!=="-"&&V[j]!=="-"){
   occupied++;
   if(V[i]===V[j]&&V[i]===W[j-i-1])throw Error("track broken");
 }
if(occupied!==145)throw Error("pair count");
console.log("PASS");
