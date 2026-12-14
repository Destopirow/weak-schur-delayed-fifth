// JavaScript / Node; no imports, no lookup tables and no solver.
function check(x){if(!x)throw Error("failed combinatorial check")}
function weakWords(m,visit) {
  const W=[]; let count=0;
  function rec(next) {
    const t=W.length;
    if(t===m){count++;visit(W);return}
    let banned=0;
    for(let i=0;2*i<t-1;i++)
      if(W[i]===W[t-1-i])banned|=1<<W[i];
    for(let c=0;c<Math.min(3,next+1);c++)if(!(banned>>c&1)){
      W.push(c);rec(Math.max(next,c+1));W.pop()
    }
  }
  rec(0); return count
}


// Complete three-colour track search with optional occupied left/right edges.
// Prefix and suffix abbreviate fixed already-checked words. We use this only
// with no suffix, or with a 17-position middle separating the two boundaries.
function tracks(W,L,h,all=false,left="",right=""){
 const A=Array.from({length:L},()=>[[],[],[]]),D=new Int8Array(L),V=new Int8Array(L);
 D.fill(7);V.fill(-2);
 for(let i=0;i<L;i++){
  for(let j=i+1;j<L&&j-i<=W.length;j++){const c=+W[j-i-1];A[i][c].push(j);A[j][c].push(i);}
  for(let j=0;j<left.length;j++){const d=left.length+i-j;if(d>0&&d<=W.length&&left[j]===W[d-1])D[i]&=~(1<<+left[j]);}
  for(let j=0;j<right.length;j++){const d=L+j-i;if(d>0&&d<=W.length&&right[j]===W[d-1])D[i]&=~(1<<+right[j]);}
 }
 const words=[];
 function go(left,h){
  if(h>left)return false;
  if(left===0){if(h===0){words.push(Array.from(V,c=>c<0?"-":String(c)).join(""));return !all;}return false;}
  let s=-1,min=4;for(let i=L-1;i>=0;i--)if(V[i]===-2){
   const m=D[i],k=(m&1)+(m>>1&1)+(m>>2&1);
   if(k<min){min=k;s=i;if(!k)break;}
  }
  if(h<left)for(let c=0;c<3;c++)if(D[s]>>c&1){
   V[s]=c;const changed=[];let zero=false;
   for(const i of A[s][c])if(V[i]===-2&&(D[i]>>c&1)){D[i]^=1<<c;changed.push(i);if(!D[i])zero=true;}
   if(!(zero&&!h)&&go(left-1,h))return true;
   for(const i of changed)D[i]^=1<<c;
  }
  if(h){V[s]=-1;if(go(left-1,h-1))return true;}
  V[s]=-2;return false;
 }
 go(L,h);return words;
}
function valid(w,v){
  for(let i=1;i<=w.length;i++)for(let j=i+1;i+j<=w.length;j++)
    if(w[i-1]===w[j-1]&&w[i-1]===w[i+j-1])return false;
  for(let i=0;i<v.length;i++)for(let d=1;d<=w.length&&i+d<v.length;d++)
    if(v[i]===w[d-1]&&v[i+d]===v[i])return false;
  return true
}
function noChain(w){
  check(!tracks(w,19,1).length);
  const plus=tracks(w,20,2,true),neutral=tracks(w,19,2,true);
  const stop=plus.concat(tracks(w,17,0,true),tracks(w,18,1,true));
  const Q=plus.slice(),seen=new Set(Q);
  for(let t=0;t<Q.length;t++){
    const A=Q[t];
    for(const B of stop)check(!valid(w,A+"-"+B));
    for(const B of neutral)if(!seen.has(B)&&valid(w,A+"-"+B)){
      Q.push(B);seen.add(B)
    }
  }
  return [plus.length,neutral.length,Q.length]
}
function sparse(w){
  check(!tracks(w,18,1).length&&!tracks(w,27,2).length);
  const U=tracks(w,18,2,true),T=tracks(w,22,2,true);
  for(const A of U)check(!tracks(w,21,3,false,A).length);
  for(const A of T)for(const B of T)check(!tracks(w,17,4,false,A,B).length);
  return [U.length,T.length]
}
function replay(){
  const counts=[0,0,0,0,0],chains=[],rare=[];
  const nw=weakWords(17,W=>{
    const w=W.join("");
    check(!tracks(w,20,1).length);
    if(!tracks(w,20,2).length){counts[0]++;return}
    if(!tracks(w,21,2).length){
      if(!tracks(w,26,3).length){counts[1]++;return}
      counts[2]++;chains.push([w,...noChain(w)]);return
    }
    if(!tracks(w,22,2).length){
      counts[3]++;check(!tracks(w,23,3).length);return
    }
    counts[4]++;rare.push([w,...sparse(w)])
  });
  const n18=weakWords(18,W=>check(!tracks(W.join(""),22,2).length));
  const P="001110220222201110",Y="01110222022201110";
  const Q="0010111202222021110",Z="011120222222021110";
  check(valid(P,Y+"---"+Y+"--0")&&valid(Q,Z+"--0--"+Z));
  check(valid("00110222022201110","022022201110--011102202220"));
  const U=[0];
  for(let n=1;n<=12;n++){
    const cost=[19,20,21,26].slice(0,n).map((v,i)=>v+U[n-i-1]);
    U.push(Math.min(...cost));
    const h=n-1,p=20*Math.floor(h/3)+[18,19,21][h%3];
    const q=23*Math.floor(h/4)+[19,20,22,23][h%4];
    check(U[n]<=Math.max(p,q)&&U[n]<=p+2)
  }
  return {nw,n18,counts,chains,rare,U}
}
const result=replay();require("node:assert/strict").deepEqual(result,{"nw":2010,"n18":1176,"counts":[1592,373,7,32,6],"chains":[["00111022022220110",4,27,6],["00111022022220111",4,35,10],["00111022202220110",6,28,10],["00111022202220111",6,40,16],["00111022220220111",6,38,14],["00111022222220110",8,36,12],["00111022222220111",8,52,20]],"rare":[["00110222022201110",42,34],["00110222202201110",30,16],["00110222222201110",42,34],["01102021022020110",37,13],["01102021022022110",13,5],["01102021222020110",31,13]],"U":[0,19,20,21,26,41,42,47,52,63,68,73,78]});console.log(JSON.stringify(result));
