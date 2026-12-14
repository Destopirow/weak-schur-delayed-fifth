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
function prove(W,p,q,K,H){
  const M=[0,0,0];layer.fill(0);
  for(let i=0;i<W.length;i++)M[W[i]]|=1<<i;
  let t=0,count=1,nxt=0,used=0,nodes=0,peak=0;
  now[0]=N; // zero state, not inserted into the table
  function emit(a,b,c,s,tag){
    c|=Math.min(H,tag+1)<<23;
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
  function explore(a,b,c,s,tag){
    nodes++;
    if(s>K||(tag===H&&s===K))throw Error("hit: "+W.join("")+" "+tag+" "+t+" "+s);
    let dead=a&b&c,j=0;
    while(dead){
      const bit=dead&-dead,d=32-Math.clz32(bit),v=s+p*d-q*j;
      if(v-p>=K)break;
      if(v-q<0)return;
      dead^=bit;j++
    }
    s+=p;
    if(s>=q)emit(a>>>1,b>>>1,c>>>1,s-q,tag);
    if(!(a&1))explore((a>>>1)|M[0],b>>>1,c>>>1,s,tag);
    if(!(b&1))explore(a>>>1,(b>>>1)|M[1],c>>>1,s,tag);
    if(!(c&1))explore(a>>>1,b>>>1,(c>>>1)|M[2],s,tag)
  }
  while(count){
    peak=Math.max(peak,count);nxt=0;
    for(let i=0;i<count;i++){
      const x=now[i];explore(A[x],B[x],C[x]&0x7fffff,paid[x],C[x]>>>23)
    }
    [now,next]=[next,now];count=nxt;t++
  }
  return [used,nodes,peak,t]
}

function no44(W){
  const A=new Int32Array(132),B=new Int32Array(132),U=(1<<22)-1;
  let nodes=0;
  for(let i=0;i<44;i++)for(let j=0;j<44;j++){
    const d=Math.abs(i-j);if(!d||d>23)continue;
    const z=3*i+W[d-1];
    if(j<22)A[z]|=1<<j;else B[z]|=1<<(j-22)
  }
  function go(S,x,y,z,X,Y,Z,e,right){
    nodes++;
    const T=right?B:A,reserve=right?0:4;
    if(S&x&y&z){
      let dead=S&x&y&z;
      while(dead){
        if(e===reserve)return false;
        const b=dead&-dead;e--;dead^=b;S^=b
      }
    }
    if(!S)return right||go(U,X,Y,Z,0,0,0,e,true);
    const D=S&((x&y)|(x&z)|(y&z))||S&(x|y|z)||S;
    const b=D&-D,i=3*((right?22:0)+31-Math.clz32(b));
    S^=b;
    return (!(x&b)&&go(S,x|T[i],y,z,X|B[i],Y,Z,e,right))||
      (!(y&b)&&go(S,x,y|T[i+1],z,X,Y|B[i+1],Z,e,right))||
      (!(z&b)&&go(S,x,y,z|T[i+2],X,Y,Z|B[i+2],e,right))||
      (e>reserve&&go(S,x,y,z,X,Y,Z,e-1,right))
  }
  check(!go(U,0,0,0,0,0,0,8,false));
  return nodes
}
function replay(){
  const pumps=[
    ["00111102222022201110","01110","2220222201110---0-1110-","2202222201110"],
    ["00101110220222202212101","011122222221","2101-0--0--0--0110-20220220","2-0110--0--0--0-1012122222221110"]
  ];
  const finite=[
    ["001011120222202221110","011120222222021110"],
    ["0010111220222222021110","1110222222021110--0--0--0111202222220111"],
    ["00101110220222202212101","01102202222220111"]
  ];
  for(const [w,a,b,c] of pumps){
    const [p,q,K]=w.length===20?[5,23,90]:[8,27,136];
    const v=a+b+c;
    check(b.length===q&&b.length>w.length&&b.split("-").length-1===p);
    check(v.split("-").length-1===(w.length===20?5:16));
    check(valid(w,v)&&valid(w,b+b)&&p*v.length-q*(v.split("-").length-1)===K)
  }
  for(let i=0;i<3;i++){
    const [w,v]=finite[i];check(valid(w,v)&&v.length===[18,40,17][i]);
    check(v.split("-").length-1===[0,6,0][i])
  }
  const result=[];
  for(const [m,p,q,K,H] of [[21,5,23,90,1],[22,7,26,124,7]]){
    const totals=[0,0,0,0];
    const count=weakWords(m,w=>{
      const row=prove(w,p,q,K,H);
      for(let j=0;j<4;j++)
        totals[j]=j<2?totals[j]+row[j]:Math.max(totals[j],row[j])
    });
    result.push([m,count,...totals])
  }
  const last=[];
  check(weakWords(23,w=>last.push(no44(w)))===3);
  return [result,last]
}
console.log(JSON.stringify(replay()))
