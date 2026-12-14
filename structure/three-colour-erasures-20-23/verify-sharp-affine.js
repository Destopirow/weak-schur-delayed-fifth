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

function valid(w,v){
  for(let i=1;i<=w.length;i++)for(let j=i+1;i+j<=w.length;j++)
    if(w[i-1]===w[j-1]&&w[i-1]===w[i+j-1])return false;
  for(let i=0;i<v.length;i++)for(let d=1;d<=w.length&&i+d<v.length;d++)
    if(v[i]===w[d-1]&&v[i+d]===v[i])return false;
  return true
}

// Exact states; the hash only chooses a starting bucket for linear probing.
const N=1<<19, A=new Uint32Array(N+1),B=new Uint32Array(N+1),
  C=new Uint32Array(N+1),paid=new Int32Array(N+1),layer=new Uint32Array(N+1);
let now=new Uint32Array(N),next=new Uint32Array(N);
function prove(W,p,q,K){
  const M=[0,0,0];layer.fill(0);
  for(let i=0;i<W.length;i++)M[W[i]]|=1<<i;
  let t=0,count=1,nxt=0,used=0,nodes=0,peak=0;
  now[0]=N; // zero state, not inserted into the table
  function emit(a,b,c,s){
    let x=Math.imul(a,0x9e3779b1)^Math.imul(b,0x85ebca6b)^Math.imul(c,0xc2b2ae35);
    x=(x^(x>>>16))&(N-1);
    while(layer[x]&&(A[x]!==a||B[x]!==b||C[x]!==c))x=(x+1)&(N-1);
    if(layer[x]&&paid[x]>=s)return;
    if(!layer[x]){
      check(++used<N);
      A[x]=a;B[x]=b;C[x]=c
    }
    if(layer[x]!==t+1){layer[x]=t+1;next[nxt++]=x}
    paid[x]=s
  }
  function explore(a,b,c,s){
    nodes++;
    if(s>K)throw Error("violation: "+W+" "+t+" "+s);
    let dead=a&b&c,j=0;
    while(dead){
      const bit=dead&-dead,d=32-Math.clz32(bit),v=s+p*d-q*j;
      if(v-p>K)break;
      if(v-q<=0)return;
      dead^=bit;j++
    }
    s+=p;
    if(s>q)emit(a>>>1,b>>>1,c>>>1,s-q);
    if(!(a&1))explore((a>>>1)|M[0],b>>>1,c>>>1,s);
    if(!(b&1))explore(a>>>1,(b>>>1)|M[1],c>>>1,s);
    if(!(c&1))explore(a>>>1,b>>>1,(c>>>1)|M[2],s)
  }
  while(count){
    peak=Math.max(peak,count);nxt=0;
    for(let i=0;i<count;i++){
      const x=now[i];explore(A[x],B[x],C[x],paid[x])
    }
    [now,next]=[next,now];count=nxt;t++
  }
  return [used,nodes,peak,t]
}

function replay(){
  const cases=[
    [20,5,23,90,357,[3540915,15695849,8815,19]],
    [22,7,26,124,32,[1774212,6643569,32214,44]],
    [23,8,27,136,3,[781371,3256632,55808,49]]
  ];
  const finite=[
    ["001011120222202221110","011120222222021110"],
    ["0010111220222222021110","1110222222021110--0--0--0111202222220111"],
    ["00101110220222202212101","01102202222220111"]
  ];
  const cycles=[
    ["001101210222022201110","01110222022201110--0---"],
    ["0010111220222222021110","-0111222222220--0111-0--0-"],
    ["00101110220222202212101","-0110-202202202-0-101-0--0-"]
  ];
  const results=[];
  for(let i=0;i<cases.length;i++){
    const [m,p,q,K,n,expect]=cases[i],L=(m===20?21:m);
    const [w,v]=finite[i],[u,y]=cycles[i];
    check(w.length===L&&valid(w,v)&&p*v.length-q*(v.split("-").length-1)===K);
    check(u.length===L&&y.length===q&&q>L&&y.split("-").length-1===p&&valid(u,y+y));
    const totals=[0,0,0,0];
    const count=weakWords(m,W=>{
      const row=prove(W,p,q,K);
      for(let j=0;j<4;j++)
        totals[j]=j<2?totals[j]+row[j]:Math.max(totals[j],row[j])
    });
    check(count===n&&totals.join(",")===expect.join(","));
    results.push([m,count,...totals])
  }
  return results
}
console.log(JSON.stringify(replay()))
