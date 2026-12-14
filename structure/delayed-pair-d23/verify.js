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


const K=[24,27,30,51,54,78,81,105,132];
function kernel(){
  const E=[];
  for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){
    const k=K.indexOf(K[i]+K[j]);if(k>=0)E.push([i,j,k])
  }
  check(E.length===12);
  for(let bits=0;bits<512;bits++){
    const c=i=>bits>>i&1;
    check(E.some(([i,j,k])=>c(i)===c(j)&&c(i)===c(k)))
  }
}
function need(L){
  const i=[17,19,21,22,23,25,28,31,43].findIndex(x=>L<=x);
  return i>=0?i:Math.max(9,Math.ceil((8*L-136)/27))
}
function noRow(W,N,B){
  const X=[[],[],[]],holes=[],ban=new Uint8Array(N+1),trail=[];
  const req=Array.from({length:N+1},(_,L)=>need(L));
  function add(t,c){
    for(const y of X[c]){
      const z=y+t;if(z>N)break;
      if(!(ban[z]>>c&1)){ban[z]|=1<<c;trail.push(z)}
    }
    X[c].push(t)
  }
  for(let t=1;t<=23;t++)add(t,W[t-1]);
  let nodes=0,deep=0;
  function go(t){
    nodes++;deep=Math.max(deep,t-1);
    let b=holes.length;
    if(b+req[N+1-t]>B)return;
    for(let i=t;i<=N;i++)if(ban[i]===7){
      b++;if(b+req[N-i]>B)return
    }
    if(N===208&&K.every(i=>ban[i]===7||(i<t&&holes.includes(i))))return;
    check(t<=N);
    for(let c=0;c<3;c++)if(!(ban[t]>>c&1)){
      const cut=trail.length;
      add(t,c);go(t+1);X[c].pop();
      while(trail.length>cut)ban[trail.pop()]^=1<<c
    }
    holes.push(t);go(t+1);holes.pop()
  }
  go(24);return [nodes,deep]
}
function replay(){
  kernel();
  const W=[];
  check(weakWords(23,w=>W.push(w.slice()))===3);
  check(W.map(w=>w.join("")).join(",")===
    "00101110220222202212101,00101110220222220212101,00101110220222222212101");
  const zero=[54,23,15,9,7,5,4,2,0],output=[];
  for(let d=1;d<=9;d++){
    const N=Math.floor(208/d),a=zero[d-1],T=[];
    const stats=a?W.map(w=>noRow(w,N,a-1)):[];
    const sites=Array.from({length:N},(_,i)=>d*(i+1));
    for(let r=1;2*r<=d;r++){
      const row=[];
      if(2*r===d){for(let x=r;x<=208;x+=d)row.push(x)}
      else{
        for(let j=-Math.floor((208+r)/d);j<=Math.floor((208-r)/d);j++)
          row.push(Math.abs(r+d*j))
      }
      sites.push(...row);T.push(row.length)
    }
    check(sites.length===208&&new Set(sites).size===208&&sites.every(x=>x>=1&&x<=208));
    output.push([d,N,a,T,a+T.reduce((v,L)=>v+need(L),0),stats])
  }
  return output
}
console.log(JSON.stringify(replay()))
