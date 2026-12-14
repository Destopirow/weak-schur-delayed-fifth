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
function one(m,L){
  let hits=[],nodes=0;
  const nw=weakWords(m,W=>{
    const V=Array(L).fill("-"),adj=Array(3*L).fill(0);
    for(let i=0;i<L;i++)for(let j=0;j<L;j++){
      const d=Math.abs(i-j);
      if(1<=d&&d<=m)adj[3*i+W[d-1]]|=1<<j
    }
    function go(U,a,b,c){
      nodes++;
      if(!U){hits.push(W.join("")+":"+V.join(""));return}
      if(U&a&b&c)return;
      let z=(U&((a&b)|(b&c)|(c&a)))||(U&(a|b|c))||U;
      const bit=z&-z, i=31-Math.clz32(bit);
      if(!(a&bit)){V[i]=0;go(U^bit,a|adj[3*i],b,c)}
      if(!(b&bit)){V[i]=1;go(U^bit,a,b|adj[3*i+1],c)}
      if(!(c&bit)){V[i]=2;go(U^bit,a,b,c|adj[3*i+2])}
      V[i]="-"
    }
    for(let h=0;2*h<L;h++)go(((1<<L)-1)^(1<<h),0,0,0)
  });
  return {nw,nodes,hits}
}
function two(){
  let nodes=0;
  const nw=weakWords(9,W=>{
    const M=[0,0,0];
    for(let i=0;i<9;i++)M[W[i]]|=1<<i;
    function go(t,a,b,c,e){
      nodes++;
      check(t<41);
      if(!(a&M[0]))go(t+1,(a<<1)|1,b<<1,c<<1,e);
      if(!(b&M[1]))go(t+1,a<<1,(b<<1)|1,c<<1,e);
      if(!(c&M[2]))go(t+1,a<<1,b<<1,(c<<1)|1,e);
      if(e<2&&14<=t&&t<27)go(t+1,a<<1,b<<1,c<<1,e+1)
    }
    go(0,0,0,0,0)
  });
  return {nw,nodes}
}
function direct(W,V){
  for(let i=1;i<=W.length;i++)for(let j=i+1;i+j<=W.length;j++)
    check(W[i-1]!==W[j-1]||W[i-1]!==W[i+j-1]);
  for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length&&j-i<=W.length;j++)
    check(V[i]!==V[j]||V[i]!==W[j-i-1])
}
function exclude39(){
  const cs=one(14,19), byW=new Map();
  for(const s of cs.hits){
    let [W,A]=s.split(":");
    if(!byW.has(W))byW.set(W,new Set());
    byW.get(W).add(A).add(A.split("").reverse().join(""))
  }
  let joins=0;
  for(const [W,V] of byW)for(const A of V)for(const B of V){
    const R=A+"-"+B;
    let conflict=false;
    for(let i=6;i<19;i++)for(let j=20;j<=i+14;j++)
      if(R[i]===R[j]&&R[i]===W[j-i-1])conflict=true;
    check(conflict);joins++
  }
  return [cs.nodes,cs.hits.length,byW.size,joins]
}
function replay(){
  const X=[0,1,2].map(t=>"011022"+t+"220110"),expected=[];
  for(const W of X)for(const A of X)for(const B of X){
    const V=A+"-"+B;
    direct(W,V);
    for(let d=10;d<=13;d++)for(const c of "012")if(c!==W[d-1]){
      let hit=false;
      for(let i=0;i+d<V.length;i++)if(V[i]===c&&V[i+d]===c)hit=true;
      check(hit)
    }
    expected.push(W.slice(0,9)+":"+V)
  }
  const strong=[];
  weakWords(13,W=>{
    if([1,2,3,4,5,6].every(i=>W[i-1]!==W[2*i-1]))strong.push(W.join(""))
  });
  check(strong.join("|")===X.join("|"));
  const a=one(9,27),b=two(),c=one(14,20);
  check(a.nw===525&&a.hits.sort().join("|")===expected.sort().join("|"));
  check(b.nw===525&&b.nodes===724072);
  check(c.nw===2856&&c.hits.length===0);
  check(weakWords(24,()=>{})===0);
  const w="00101110220222202212101",v="0-11102222022220111";
  check(w.length===23&&v.length===19);direct(w,v);
  return [a.nw,a.nodes,a.hits.length,b.nw,b.nodes,c.nw,c.nodes,c.hits.length,...exclude39()]
}
console.log(replay().join(' '))
