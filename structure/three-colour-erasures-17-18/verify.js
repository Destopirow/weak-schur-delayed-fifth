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
  const m=W.length;
  check(L<=31&&(!right||L>=m));let answers=[];
  const A=new Int32Array(3*L),V=Array(L),ban=[0,0,0];
  for(let i=0;i<L;i++)for(let d=1;d<=m;d++){
    const c=+W[d-1];
    if(i+d<L){A[3*i+c]|=1<<(i+d);A[3*(i+d)+c]|=1<<i}
    else if(right[i+d-L]===W[d-1])ban[c]|=1<<i;
    if(i-d<0&&left[left.length+i-d]===W[d-1])ban[c]|=1<<i
  }
  function go(U,a,b,c,e){
    let dead=U&a&b&c;
    while(dead){
      if(e===0)return false;
      const bit=dead&-dead;U^=bit;dead^=bit;e--;
      V[31-Math.clz32(bit)]="-"
    }
    if(!U){
      if(e===0)answers.push(V.join(""));
      return e===0&&!all
    }
    const z=(U&((a&b)|(a&c)|(b&c)))||(U&(a|b|c))||U;
    const bit=z&-z,i=31-Math.clz32(bit);U^=bit;
    if(!(a&bit)){V[i]="0";if(go(U,a|A[3*i],b,c,e))return true}
    if(!(b&bit)){V[i]="1";if(go(U,a,b|A[3*i+1],c,e))return true}
    if(!(c&bit)){V[i]="2";if(go(U,a,b,c|A[3*i+2],e))return true}
    if(e){V[i]="-";if(go(U,a,b,c,e-1))return true}
    return false
  }
  go((1<<L)-1,...ban,h);
  return answers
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
console.log(JSON.stringify(replay()))
