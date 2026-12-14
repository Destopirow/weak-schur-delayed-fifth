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
function smallCover() {
  const jobs=[1,2,3,4,5,6,7,8,9,10,12,14,15,18],cores=new Set();
  function rec(A){
    const d=jobs.find(d=>!A.some(x=>x%d===0&&x<=9*d));
    if(d===undefined){
      check(A.length===4);
      cores.add(A.slice().sort((x,y)=>x-y).join(","));
      return
    }
    if(A.length===4)return;
    for(let i=1;i<=9;i++)rec(A.concat(i*d))
  }
  rec([]);
  check(cores.size===2&&cores.has("6,30,36,56")&&cores.has("6,28,30,72"));
  return Array.from(cores,x=>x.split(",").map(Number))
}
function packing(S){
  const used=new Uint8Array(209);let count=0;
  for(let i=0;i<=208;i++)if(!used[i]){
    count++;
    for(const x of S)if(i+x<=208)used[i+x]=1
  }
  return count
}
function replay(){
  const a=one(9,22),b=one(9,24);
  check(a.nw===525&&b.nw===525&&a.hits.length===0&&b.hits.length===0);
  const demands=[];
  for(let d=1;d<=19;d++){
    const rows=cover(d);
    const lb=rows.reduce((n,T)=>n+(T.length<22?0:Math.floor(T.length/14)),0);
    demands.push(lb);
    if(d===17)for(const T of rows.slice(1)){
      check([24,25].includes(T.length));
      check(T.slice(T.length-14,14).every(x=>x<=29))
    }
  }
  check(demands.join(",")==="14,13,13,13,13,12,12,10,12,11,10,10,12,12,13,7,8,8,9");
  let min=209,num=0;
  for(const A of smallCover())for(let i=1;i<=9;i++)for(let j=1;j<=9;j++)
    for(let k=1;k<=9;k++)for(let l=1;l<=9;l++){
      const S=A.concat(11*i,13*j,17*k,19*l);
      check(new Set(S).size===8);
      num++;min=Math.min(min,packing(S))
    }
  check(num===13122&&min===36);
  return [a.nodes,b.nodes,num,min]
}
console.log(replay().join(' '))
