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

// Every candidate word is stored at its longest required lag prefix.
const witnesses=[
  ["00110120222222201110","022202201110--0--011102222220"],
  ["001102211022022201110","2220220110--0110--0110222222"],
  ["00101110220222202212101","0111-02222022220-1110--"],
  ["00111102202222201110","01110222202220-1110--0--11102222022201110"],
  ["001101210222022201110","01110222022201110--0---01110222022201110"],
  ["0010111022022222021110","0111-02222220220110--0--0111"],
  ["00101110220222202212101","0-1012122202221110--0--01"],
  ["001011120222222021110","01112022222202111--0--0-1110-20222222021110"],
  ["0010111220222222021110","1110222222021110--0--0--0111202222220111"],
  ["00101110220222202212101","01-0-10--0--0111222220212101"],
  ["00101112022222220111","01112022222202-0111-0--0--01112022222202101-0"],
  ["001011120222222021110","01112022222202111--0--0-1110-20222222021110-"],
  ["0010111022222222021110","0111202222202111--0--0--0111-202222202101"],
  ["00101110220222202212101","0111-02222022220-1110----0-1110"],
  ["00101112022222220111","01112022222202-0111-0--0--01112022222202101-1-0"],
  ["001011120222222021110","01112022222202111--0--0-1110-20222222021110--0"],
  ["0010110221222022021110","0111222222220-101-1-0--0-1-101222022220-1110"],
  ["00101110220222202212101","0111202222212101-0--0--0--0110-202202202101"]
];
const answer=[
  [22,22,22,22], // upper bounds for h=3, proved first
  [29,28,23,23],
  [41,40,28,25],
  [43,43,40,28],
  [45,44,41,31],
  [47,46,44,43]
];
function test(W,L,h,p){
  const a=L<=32?L:Math.floor(L/2),b=L-a;
  check(a<=32&&b<=32);
  const A=new Int32Array(3*L),B=new Int32Array(3*L);
  let U=0,V=0,nodes=0;
  for(let i=0;i<L;i++){
    if(i+1>=L-p&&i+1<=p+1){
      if(i<a)U|=1<<i;else V|=1<<(i-a)
    }
    for(let j=0;j<L;j++){
      const d=Math.abs(i-j);if(!d||d>W.length)continue;
      const z=3*i+(+W[d-1]);
      if(j<a)A[z]|=1<<j;else B[z]|=1<<(j-a)
    }
  }
  function go(S,x,y,z,X,Y,Z,e,right){
    nodes++;
    const allowed=right?V:U,T=right?B:A;
    const reserve=(!right&&b)?Math.ceil(h/2):0;
    let dead=S&x&y&z;
    if(dead&~allowed)return false;
    while(dead){
      if(e===reserve)return false;
      const bit=dead&-dead;e--;dead^=bit;S^=bit
    }
    if(!S){
      if(!b||right)return true;
      return go(b===32?-1:(1<<b)-1,X,Y,Z,0,0,0,e,true)
    }
    let pool=S&((x&y)|(y&z)|(x&z))||S&(x|y|z)||S;
    pool=(pool&~allowed)||pool;
    const bit=pool&-pool,i=3*((right?a:0)+31-Math.clz32(bit));
    S^=bit;
    return (!(x&bit)&&go(S,x|T[i],y,z,X|B[i],Y,Z,e,right))||
      (!(y&bit)&&go(S,x,y|T[i+1],z,X,Y|B[i+1],Z,e,right))||
      (!(z&bit)&&go(S,x,y,z|T[i+2],X,Y,Z|B[i+2],e,right))||
      (e>reserve&&(bit&allowed)&&go(S,x,y,z,X,Y,Z,e-1,right))
  }
  check(!go(a===32?-1:(1<<a)-1,0,0,0,0,0,0,h,false));
  return nodes
}
function replay(){
  for(const [w,v] of witnesses)check(valid(w,v));
  const cycles=[
    ["001101210222022201110","01110222022201110--0---"],
    ["0010111220222222021110","-0111222222220--0111-0--0-"],
    ["00101110220222202212101","-0110-202202202-0-101-0--0-"]
  ];
  for(const [w,v] of cycles)check(v.length>w.length&&valid(w,v+v));
  const counts=[];
  for(let h=3;h<=8;h++){
    const row=answer[h-3],steps=[];
    for(let m=20;m<=23;m++){
      const j=row[m-20];
      if(h>3)check(witnesses.some(([w,v])=>
        w.length>=m&&v.length===j&&v.split("-").length===h+1));
      if(m>20&&row[m-21]===j){steps.push(0);continue}
      const prev=h===3?j+1:answer[h-4][m-20];
      let nodes=0;
      const n=weakWords(m,W=>{nodes+=test(W.join(""),j+1,h,prev)});
      check(n===[357,151,32,3][m-20]);
      steps.push(nodes)
    }
    counts.push(steps)
  }
  return counts
}
console.log(JSON.stringify(replay()))
