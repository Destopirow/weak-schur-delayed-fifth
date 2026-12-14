"use strict";
// Independent check with graph-path propagation, mask filtering, and bitset packing.
const ds=[1,2,3,4,5,6,7,8,9,10,12,13,14,15], full=(1<<ds.length)-1, n=208;
const res=x=>Math.min(x%19,19-(x%19));
const hit=Array.from({length:n+1},(_,z)=>ds.reduce((m,d,i)=>m|((z>0&&z%d===0&&z<=9*d)?1<<i:0),0));
const rows=Array.from({length:10},(_,i)=>Array.from({length:n},(_,j)=>j+1).filter(x=>res(x)===i));
const order=[1,2,3,4,5,6,7,8,9], pairs=rows.map(row=>row.flatMap((x,i)=>row.slice(i+1).map(y=>[x,y,hit[x]|hit[y]])));
let cuts=0,nonempty=0,seven=0,all=0,passes=0;
for(const d of order)for(const e of order)if(d<e){
  cuts++;
  const doub=new Set([d,e]), starts=[d,e].map(x=>res(2*x)).filter(x=>!doub.has(x));
  const startsOptions=starts.map(s=>rows[s].flatMap(x=>{
    let out=[x],r=res(2*s),y=x*2;
    for(;!doub.has(r);r=res(2*r),y*=2){if(y>56||res(y)!==r)return [];out.push(y);}
    return [out];
  }));
  if(startsOptions.some(a=>!a.length))continue;
  nonempty++;
  function pick(k,ss){
    if(k<startsOptions.length){for(const z of startsOptions[k])pick(k+1,ss.concat(z));return;}
    if(ss.length!==7||new Set(ss).size!==7)throw Error("paths");
    seven++;let part=ss.reduce((m,x)=>m|hit[x],0);
    for(const [p,q,mp] of pairs[d])for(const [u,v,mu] of pairs[e]){
      all++;if((part|mp|mu)!==full)continue;
      passes++;const H=[...ss,p,q,u,v], bits=1n|H.reduce((b,x)=>b|(1n<<BigInt(x)),0n);
      let block=0n;const X=[];
      for(let i=0;i<=n&&X.length<29;i++)if(((block>>BigInt(i))&1n)===0n){X.push(i);block|=bits<<BigInt(i);}
      if(X.length!==29||X.some((x,i)=>X.slice(0,i).some(y=>H.includes(x-y))))throw Error("packing");
    }
  }
  pick(0,[]);
}
if([cuts,nonempty,seven,all,passes].join()!=="36,11,42,2241162,80")throw Error("census");
console.log(JSON.stringify({cuts,nonempty,seven,all,passes}));
