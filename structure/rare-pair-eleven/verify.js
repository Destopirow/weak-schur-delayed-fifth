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
function one(m,L,full=false){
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
    if(full)go((1<<L)-1,0,0,0);
    else for(let h=0;2*h<L;h++)go(((1<<L)-1)^(1<<h),0,0,0)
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

function basic(){
  const f=one(9,22,true),g=one(9,27),h=one(14,20),w=two();
  check(f.nw===525&&f.hits.length===0);
  check(g.nw===525&&g.hits.length===27&&g.hits.every(t=>t.split(":")[1][13]==="-"));
  check(h.nw===2856&&h.hits.length===0&&w.nw===525);
  const demands=[];
  for(let d=1;d<=19;d++){
    const A=cover(d);
    demands.push(A.reduce((n,T)=>n+(T.length<22?0:Math.floor(T.length/14)),0))
  }
  check(demands.join(",")==="14,13,13,13,13,12,12,10,12,11,10,10,12,12,13,7,8,8,9");
  return [f.nodes,g.nodes,h.nodes,w.nodes,demands]
}
function doubling(){
 const M={},out=[];
 for(let L=22;L<=25;L++){
   const A=one(9,L),P=M[L]=new Map();
   for(let t of A.hits){
      const [w,a]=t.split(":");
      if(L===24)check(a.indexOf("-")>=10);
      if(!P.has(w))P.set(w,new Set());
      P.get(w).add(a).add(a.split("").reverse().join(""))
   }
   for(let [w,S] of P){let V=[];
     for(let a of S){let c=[0,0,0];
       for(let i=0;i<L;i++)if(a[i]!="-")c[a[i]]|=1<<i;
       V.push([a,c,a.indexOf("-")])
     }
     P.set(w,V)
   }
 }
 const seen=new Set();
 for(let d=17;d<=19;d++){
   let T=cover(d);
   for(let r=1;2*r<d;r++){
      let s=Math.min(2*r,d-2*r);
      if(s===r||s*2===d)continue;
      let L=T[r].length,G=T[s].length,x0=Math.floor((208+r)/d),y0=Math.floor((208+s)/d);
      let pos=s===2*r,off=pos?y0-2*x0:y0+2*x0-1;
      let key=[L,G,pos,off].join(",");
      if(seen.has(key))continue;
      seen.add(key);
      let good=0;
      for(let [w,A]of M[L]){
         let B=M[G].get(w);if(!B)continue;
         for(let [a,c,h]of A){
            let F=[0,0,0];
            for(let i=0;i<L;i++)if(a[i]!="-")for(let j=i+1;j<L;j++)if(a[i]===a[j]){
               let z=pos?off+i+j:off-i-j;
               if(z>=0&&z<G)F[a[i]]|=1<<z
            }
            let bad=F[0]&F[1]&F[2];
            if(bad&(bad-1))continue;
            for(let [b,e,g]of B){
              if((F[0]&e[0])|(F[1]&e[1])|(F[2]&e[2]))continue;
              good++;
              check((pos?off+2*h:off-2*h)===g);
              if(d===19)check(8<=g&&g<=13)
            }
         }
      }
      out.push(good)
   }
 }
 return out
}
function sixBases(){
 const D=[18,16,15,14,12,10,9,8,7,6,5,4,3,2,1],tags=[],lists=[];
 for(let x=0;x<=208;x++)tags[x]=D.reduce((m,d,i)=>m|((x>0&&x%d===0&&x<=9*d)?1<<i:0),0);
 for(let d of D)lists.push(Array.from({length:9},(_,i)=>d*(i+1)));
 const patt=[...new Set(tags)],costs=[0],blocked=new Uint8Array(209),S=[],bases=[];
 function cost(m){if(costs[m]===undefined){let b=100,h=m&-m;for(let x of patt)if(h&x)b=Math.min(b,1+cost(m&~x));costs[m]=b}return costs[m]}
 let c5=0,c6=0;
 function visit(J){
   if(S.length+cost(J)>6)return;
   if(!J){
      if(S.length===5){c5++;for(let x=1;x<=208;x++)if(!blocked[x])bases.push(S.concat(x))}
      else {if(S.length!==6)throw Error("smaller core");c6++;bases.push(S.slice())}
      return
   }
   let restore=[];
   for(let x of lists[31-Math.clz32(J&-J)])if(!blocked[x]){
      blocked[x]=1;restore.push(x);S.push(x);visit(J&~tags[x]);S.pop()
   }
   for(let x of restore)blocked[x]=0
 }
 visit((1<<D.length)-1);return [c5,c6,bases]
}
function sieve(Q=40){
 const P=[11,13,17,19],full=(1n<<6561n)-1n,axis=[],rules=[];
 for(let i=0;i<4;i++){
   const rep=9**i,part=((1n<<BigInt(rep))-1n)*(full/((1n<<BigInt(rep*9))-1n));
   axis.push(Array.from({length:9},(_,j)=>part<<BigInt(j*rep)))
 }
 for(let q=2;q<=Q;q++)for(let u=1;2*u<=q;u++){
   let a=q,b=u;while(b)[a,b]=[b,a%b];if(a>1)continue;
   let flag=new Uint8Array(209);
   for(let x=1;x<=208;x++){let r=u*x%q;flag[x]=209*Math.min(r,q-r)>28*q?1:0}
   let pack=full;
   for(let i=0;i<4;i++){
      let c=0n;for(let j=0;j<9;j++)if(flag[P[i]*(j+1)])c|=axis[i][j];
      pack&=c
   }
   if(pack)rules.push([flag,full^pack])
 }
 const F=rules.map(r=>r[0]),B=rules.map(r=>r[1]);
 function test(X,cb){
   let z=full,x=X[0],y=X[1],t=X[2],u=X[3],v=X[4],w=X[5];
   for(let i=0;i<B.length;i++){
      let a=F[i];if(a[x]&&a[y]&&a[t]&&a[u]&&a[v]&&a[w]){z&=B[i];if(!z)return}
   }
   const h=z.toString(16);
   for(let i=0;i<h.length;i++){
      let k=parseInt(h[h.length-1-i],16);
      while(k){
        let p=i*4+(31-Math.clz32(k&-k));k&=k-1;
        cb(X.concat(11*(1+p%9),13*(1+Math.floor(p/9)%9),17*(1+Math.floor(p/81)%9),19*(1+Math.floor(p/729))))
      }
   }
 }
 return test
}
function greedyOrder(lim=20){
 const off=new Uint32Array(209),bad=new Uint32Array(209),X=new Uint8Array(29);let t=0;
 return function(S){
   check(S.length===10);
   for(let u=1;u<=lim;u++){
     t++;check(t<=4294967295);let n=0;
     for(let i=0;i<=208;i++){
       const x=u*i%209;
       if(off[x]===t)continue;
       X[n++]=x;
       if(n===29){
         for(const y of S)bad[y]=t;
         for(let a=0;a<29;a++)for(let b=0;b<a;b++)
           check(X[a]!==X[b]&&bad[Math.abs(X[a]-X[b])]!==t);
         return u
       }
       off[x]=t;
       for(let j=0;j<10;j++){
         let e=S[j];if(x>=e)off[x-e]=t;if(x+e<=208)off[x+e]=t
       }
     }
   }
   return 0
 }
}
function missing16(greedy){
  const D=[11,13,17,19,1,2,3,4,5,6,7,8,9,10,12,14,15,18];
  const rows=Array.from({length:8},()=>[]),tags=[],avail=[],hit=D.map(()=>[]);
  const row=x=>Math.min(x%16,16-x%16);
  for(let x=1;x<=208;x++){
    avail[x]=(x%16!==0||x>144);tags[x]=0;if(!avail[x])continue;
    let r=row(x);if(r>=1&&r<=7)rows[r].push(x);
    for(let j=0;j<D.length;j++)if(x%D[j]===0&&x<=9*D[j]){
      tags[x]|=1<<j;hit[j].push(x)
    }
  }
  const costs=[0],patterns=[...new Set(tags.slice(1))];
  function cost(J){
    if(costs[J]===undefined){
      let b=99;
      for(let h of patterns)if(h&(J&-J))b=Math.min(b,1+cost(J&~h));
      costs[J]=b
    }
    return costs[J]
  }
  const S=[],credit=new Int8Array(9),eight=1<<D.indexOf(8);
  let count=0,visits=0;
  function go(J){
    visits++;
    const rem=10-S.length;if(cost(J)>rem)return;
    let A=null,b=(J&eight)?1:0;
    for(let r=1;r<8;r++)if(credit[r]<2){
      b++;if(!A)A=rows[r]
    }
    if(b>rem)return;
    for(let u=J;u;){
      let j=31-Math.clz32(u);u^=1<<j;
      if(!A||hit[j].length<A.length)A=hit[j]
    }
    if(!A){
      check(rem===0&&greedy(S)===1);count++;return
    }
    const back=[];
    for(let x of A)if(avail[x]){
      const r=row(x),t=x<=15?2:1;
      avail[x]=false;back.push(x);S.push(x);credit[r]+=t;
      go(J&~tags[x]);credit[r]-=t;S.pop()
    }
    for(let x of back)avail[x]=true
  }
  go((1<<D.length)-1);
  return [count,visits]
}
function allHits(from=0,to=41450){
  const [c5,c6,A]=sixBases(),f=sieve(),greedy=greedyOrder();
  check(c5===123&&c6===17387&&A.length===41450);
  const count=Array(21).fill(0);
  for(let i=from;i<to;i++){
    f(A[i],S=>{let u=greedy(S);check(u!==0);count[u]++})
  }
  return count.slice(1)
}
console.log(JSON.stringify([basic(),doubling(),missing16(greedyOrder()),allHits()]))
