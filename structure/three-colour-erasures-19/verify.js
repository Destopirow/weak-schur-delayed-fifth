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

function scan(m,L,k){
  check(L<=31);
  const mask=new Int32Array(3*L),V=Array(L),words=new Map();
  let nodes=0,total=0,key="";
  function go(U,a,b,c,e){
    nodes++;
    let dead=U&a&b&c;
    while(dead){
      if(e===0)return;
      const bit=dead&-dead;U^=bit;dead^=bit;e--;
      V[31-Math.clz32(bit)]="-"
    }
    if(!U){
      if(e===0){
        if(!words.has(key))words.set(key,[]);
        words.get(key).push(V.join(""));total++
      }
      return
    }
    const z=(U&((a&b)|(a&c)|(b&c)))||(U&(a|b|c))||U;
    const bit=z&-z,i=31-Math.clz32(bit);
    U^=bit;
    if(!(a&bit)){V[i]="0";go(U,a|mask[3*i],b,c,e)}
    if(!(b&bit)){V[i]="1";go(U,a,b|mask[3*i+1],c,e)}
    if(!(c&bit)){V[i]="2";go(U,a,b,c|mask[3*i+2],e)}
    if(e){V[i]="-";go(U,a,b,c,e-1)}
  }
  const nw=weakWords(m,W=>{
    key=W.join("");mask.fill(0);
    for(let d=1;d<=m;d++)for(let i=0;i+d<L;i++){
      const j=i+d,c=W[d-1];
      mask[3*i+c]|=1<<j;mask[3*j+c]|=1<<i
    }
    go((1<<L)-1,0,0,0,k)
  });
  return {nw,nodes,total,words}
}
function valid(w,v){
  for(let i=1;i<=w.length;i++)for(let j=i+1;i+j<=w.length;j++)
    if(w[i-1]===w[j-1]&&w[i-1]===w[i+j-1])return false;
  for(let i=0;i<v.length;i++)for(let d=1;d<=w.length&&i+d<v.length;d++)
    if(v[i]===w[d-1]&&v[i+d]===v[i])return false;
  return true
}
function centres(r){
  const a=[];
  function grow(s,b){
    if(b<0)return;
    if(s.length===23-[18,19,21,22][r]){
      if(b===0&&s.startsWith("-")&&s.endsWith("-"))a.push(s);
      return
    }
    for(const c of "-012")grow(s+c,b-(c==="-"?1:0))
  }
  grow("",4-r);
  return a
}
function seams(words,r){
  const centresHere=centres(r),rows=[];
  let tried=0,edges=0,long=0;
  for(const [W,T] of words){
    const adj=[],inDeg=T.map(()=>0),outDeg=T.map(()=>0);
    const masks=T.map(B=>{
      const M=[0,0,0];
      for(let i=0;i<B.length;i++)if(B[i]!=="-")M[B[i]]|=1<<i;
      return M
    });
    for(let i=0;i<T.length;i++)for(const C of centresHere){
      const F=T[i]+C,off=[0,0,0];tried+=T.length;
      if(!valid(W,F))continue;
      for(let x=0;x<F.length;x++)for(let d=F.length-x;d<=19;d++)
        if(F[x]===W[d-1])off[F[x]]|=1<<(x+d-F.length);
      for(let j=0;j<T.length;j++){
        const M=masks[j];
        if((off[0]&M[0])||(off[1]&M[1])||(off[2]&M[2]))continue;
        check(valid(W,F+T[j]));
        adj.push([i,j]);outDeg[i]++;inDeg[j]++
      }
    }
    if(!adj.length)continue;
    const common=T.map((_,i)=>inDeg[i]>0&&outDeg[i]>0);
    let loops=0,paths=0;
    for(const [i,j] of adj)if(common[i]&&common[j]){check(i===j);loops++}
    for(let i=0;i<T.length;i++)if(common[i]){
      check(adj.filter(([a,b])=>a===i&&b===i).length===1);
      paths+=inDeg[i]*outDeg[i]
    }
    edges+=adj.length;long+=paths;rows.push([W,adj.length,loops,paths])
  }
  return {tried,edges,long,rows}
}
function replay(){
  const empty=[];
  for(const [m,L,h] of [[17,27,2],[18,22,2],[19,23,3],[19,20,1]]){
    const q=scan(m,L,h);check(q.total===0);empty.push([q.nw,q.nodes])
  }
  check(valid("00110222022201110","022022201110--011102202220"));
  check(valid("001110220222201110","01110222022201110---01110222022201110"));
  check(valid("00101110220222202212101","0111-02222022220-1110"));
  const Y="011120222222021110",W="0010111202222021110";
  check(valid(W,Y+"--0--"+Y));
  const profile=[];
  for(let r=0;r<4;r++){
    const q=scan(19,[18,19,21,22][r],r),g=seams(q.words,r);
    check(q.nw===710);
    check(q.total===[187,2900,408,5174][r]);
    check(g.edges===[1,10,2,52][r]&&g.long===[1,10,2,16][r]);
    profile.push([q.nodes,q.total,g.tried,g.edges,g.long,g.rows])
  }
  return {empty,profile}
}
console.log(JSON.stringify(replay()))
