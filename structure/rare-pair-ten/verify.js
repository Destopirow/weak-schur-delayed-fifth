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
    if(L===22)go((1<<L)-1,0,0,0);
    else {check(L===24);for(let h=0;h<10;h++)go(((1<<L)-1)^(1<<h),0,0,0)}
  });
  return {nw,nodes,hits}
}

function cover(d) {
  const N=208, rows=[];
  rows.push(Array.from({length:Math.floor(N/d)-9},(_,i)=>d*(i+10)));
  for(let r=1;2*r<=d;r++){
    const T=[];
    if(2*r===d){for(let x=r;x<=N;x+=d)T.push(x)}
    else{
      for(let j=-Math.floor((N+r)/d);j<=Math.floor((N-r)/d);j++)
        T.push(Math.abs(r+j*d))
    }
    rows.push(T)
  }
  const sites=rows.flat().concat(Array.from({length:9},(_,i)=>d*(i+1)));
  check(sites.length===N&&new Set(sites).size===N&&sites.every(x=>x>=1&&x<=N));
  return rows
}

function enumerate(mask,test){
  // List the missed d among 16,17,18,19. All other d through 19 must be hit.
  const miss=[16,17,18,19].filter(d=>mask>>(d-16)&1);
  const D=[11,13,17,19,1,2,3,4,5,6,7,8,9,10,12,14,15,16,18]
    .filter(d=>!miss.includes(d));
  const avail=new Uint8Array(209).fill(1); avail[0]=0;
  const rows=[],good=[],groups=[];
  for(const d of miss){
    const a=rows.length;
    for(let x=d;x<=9*d;x+=d)avail[x]=0;
    const lines=cover(d);
    for(let r=1;2*r<d;r++){
      const T=lines[r], L=T.length;
      check(22<=L&&L<=26);
      rows.push(T);
      const ok=new Uint8Array(209);
      for(let i=1;i<=L;i++)
        if(L<24||(L-13<=i&&i<=14))ok[T[i-1]]=1;
      good.push(ok)
    }
    const half=d%2?0:1<<D.indexOf(d/2);
    groups.push([a,rows.length,half])
  }
  const tags=Array(209).fill(0), inRows=Array.from({length:209},()=>[]);
  const lists=D.map((d,i)=>{
    const L=[];
    for(let x=d;x<=9*d;x+=d)if(avail[x]){tags[x]|=1<<i;L.push(x)}
    return L
  });
  rows.forEach((T,i)=>T.forEach(x=>inRows[x].push(i)));
  const patterns=new Set(tags),memo=new Map([[0,0]]);
  function cost(J){
    if(!memo.has(J)){
      let c=99,h=J&-J;
      for(const p of patterns)if(h&p)c=Math.min(c,1+cost(J&~p));
      memo.set(J,c)
    }
    return memo.get(J)
  }
  const credits=new Int8Array(rows.length),S=[];
  let leaves=0,nodes=0;
  function walk(J){
    nodes++;
    const remaining=9-S.length;
    if(cost(J)>remaining)return;
    let next=null;
    for(const [a,b,half] of groups){
      let need=(half&J)?1:0;
      for(let i=a;i<b;i++)if(credits[i]<2){need++;if(!next)next=rows[i]}
      if(need>remaining)return
    }
    for(let u=J;u;){
      const i=31-Math.clz32(u);u^=1<<i;
      if(!next||next.length>lists[i].length)next=lists[i]
    }
    if(!next){
      check(remaining===0);  // no smaller core with free filler sites
      leaves++;test(S);return
    }
    const hidden=[];
    for(const x of next)if(avail[x]){
      avail[x]=0;hidden.push(x);S.push(x);
      for(const i of inRows[x])credits[i]+=1+good[i][x];
      walk(J&~tags[x]);
      for(const i of inRows[x])credits[i]-=1+good[i][x];
      S.pop()
    }
    for(const x of hidden)avail[x]=1
  }
  walk((1<<D.length)-1);
  return [leaves,nodes]
}
function replay(){
  const a=one(9,22),b=one(9,24);
  check(a.nw===525&&b.nw===525&&a.hits.length===0&&b.hits.length===0);
  const demands=[];
  for(let d=1;d<=19;d++){
    const rows=cover(d);
    const lb=rows.reduce((n,T)=>n+(T.length<22?0:Math.floor(T.length/14)),0);
    demands.push(lb)
  }
  check(demands.join(",")==="14,13,13,13,13,12,12,10,12,11,10,10,12,12,13,7,8,8,9");
  // Bit k means one multiplier test succeeds for this forbidden distance.
  const allowed=Array(209).fill(0n);
  let bit=1n;
  for(let q=2;q<=40;q++)for(let u=1;2*u<=q;u++){
    for(let x=1;x<=208;x++){
      const r=u*x%q;
      if(209*Math.min(r,q-r)>31*q)allowed[x]|=bit
    }
    bit<<=1n
  }
  let modular=0,greedy=0;
  function test(S){
    let bits=-1n;
    for(const x of S)bits&=allowed[x];
    if(bits){modular++;return}
    for(let u=1;u<=20;u++){
      const off=new Uint8Array(209);let size=0;
      for(let i=0;i<=208;i++){
        const x=u*i%209;
        if(off[x])continue;
        if(++size===32){greedy++;return}
        off[x]=1;
        for(const y of S){
          if(x>=y)off[x-y]=1;
          if(x+y<=208)off[x+y]=1
        }
      }
    }
    throw Error("packing not proved: "+S)
  }
  let visits=0,counts=[];
  for(let mask=0;mask<16;mask++){
    const [leaves,nodes]=enumerate(mask,test);
    counts.push(leaves);visits+=nodes
  }
  return [a.nodes,b.nodes,counts.join(","),visits,modular,greedy]
}
console.log(replay().join(' '))
