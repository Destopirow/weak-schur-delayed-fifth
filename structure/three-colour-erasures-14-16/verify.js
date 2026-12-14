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

// Exact feasibility for a fixed blank set with at most 33 occupied positions.
// Fix the first occupied colour in three ways if necessary to stay at 32 bits.
function feasible(W,L,H){
  const sites=[];
  for(let i=1;i<=L;i++)if(!H.includes(i))sites.push(i);
  check(sites.length<=33);
  const anchor=sites.length===33?sites.shift():0;
  const n=sites.length,A=new Int32Array(3*n),initial=[0,0,0];
  for(let j=0;j<n;j++){
    const y=sites[j];
    if(anchor&&y-anchor<=W.length)initial[+W[y-anchor-1]]|=1<<j;
    for(let i=0;i<j;i++){
      const d=y-sites[i];if(d>W.length)continue;
      const c=+W[d-1];
      A[3*i+c]|=1<<j;A[3*j+c]|=1<<i
    }
  }
  function go(U,a,b,c){
    if(!U)return true;
    if(U&a&b&c)return false;
    const z=(U&((a&b)|(b&c)|(c&a)))||(U&(a|b|c))||U;
    const bit=z&-z,i=3*(31-Math.clz32(bit));U^=bit;
    return (!(a&bit)&&go(U,a|A[i],b,c))||
      (!(b&bit)&&go(U,a,b|A[i+1],c))||
      (!(c&bit)&&go(U,a,b,c|A[i+2]))
  }
  const U=n===32?-1:(1<<n)-1;
  if(!anchor)return go(U,0,0,0);
  return go(U,initial[0],0,0)||go(U,0,initial[1],0)||go(U,0,0,initial[2])
}
function single(W,L){
  const out=[];
  for(let h=1;h<=L;h++)if(feasible(W,L,[h]))out.push(h);
  return out
}
function noTwo(W,L){
  // With the one-blank maximum 19, holes p<q require p>=L-19 and q<=20.
  for(let p=L-19;p<20;p++)for(let q=p+1;q<=20&&p+q<=L+1;q++)
    check(!feasible(W,L,[p,q]))
}
function direct(W,V){
  for(let i=1;i<=W.length;i++)for(let j=i+1;i+j<=W.length;j++)
    check(W[i-1]!==W[j-1]||W[i-1]!==W[i+j-1]);
  for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length&&j-i<=W.length;j++)
    check(V[i]!==V[j]||V[i]!==W[j-i-1])
}
function evenCases(){
  // Outside B, equality with two blanks forces both middle holes.
  const K=[];
  weakWords(14,W=>{const w=W.join("");if(feasible(w,34,[17,18]))K.push(w)});
  check(K.join(",")==="00110222022201,00110222202201,00110222222201");
  const Y=["0111022022201110","0111022202201110","0111022222201110"];
  function full(w){
    const words=[];
    function step(v){
      if(v.length===16){words.push(v);return}
      for(const c of "012"){
        let ok=true;
        for(let d=1;d<=w.length&&d<=v.length;d++)
          if(v[v.length-d]===c&&w[d-1]===c)ok=false;
        if(ok)step(v+c)
      }
    }
    step("");return words
  }
  function ok(w,v){
    for(let i=1;i<=w.length;i++)for(let j=i+1;i+j<=w.length;j++)
      if(w[i-1]===w[j-1]&&w[i-1]===w[i+j-1])return false;
    for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length&&j-i<=w.length;j++)
      if(v[i]===v[j]&&v[i]===w[j-i-1])return false;
    return true
  }
  let seams=0;
  K.forEach((w,k)=>{
    check(full(w).join(",")===Y.join(","));
    Y.forEach((A,i)=>Y.forEach((B,j)=>{
      const v=A+"--"+B;
      check(ok(w,v)===(k!==1||(i!==1&&j!==0)));
      if(!ok(w,v))return;
      seams++;
      check([..."012"].filter(c=>ok(w+c,v)).join("")==="1");
      check([..."012"].filter(c=>ok(w+"1"+c,v)).join("")==="0");
      check([..."012"].every(c=>!ok(w+"10"+c,v)))
    }))
  });
  return seams
}
function replay(){
  const out=one(14,18),B=new Set(out.hits.map(t=>t.split(":")[0]));
  check(out.nw===2856&&B.size===111);
  for(const W of B)check(single(W,20).length===0);
  const E=new Set();let tests=0,successes=0;
  for(const W of B){
    noTwo(W,27);
    // Split at the middle blank of length 36; reverse to put the shorter side first.
    for(const L of [16,17]){
      const left=single(W,L),right=single(W,35-L);
      for(const p of left)for(const r of right){
        tests++;
        if(feasible(W,36,[p,L+1,L+1+r])){E.add(W);successes++}
      }
    }
  }
  check([...E].sort().join(",")===
    "00111022022220,00111022202220,00111022220220,00111022222220");
  for(const W of E){noTwo(W,21);check(single(W,19).length===0)}
  const W="0011022202220110",Y="0111022022201110";
  direct(W,Y+"--"+Y);
  direct("001011120222202221110","011120222222021110");
  direct("00101110220222202212101","0-11102222022220111");
  direct("001110220222201110","01110222022201110---01110222022201110");
  return [out.nw,out.nodes,out.hits.length,B.size,tests,successes,E.size,evenCases()]
}
console.log(replay().join(' '))
