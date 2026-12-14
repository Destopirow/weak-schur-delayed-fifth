'use strict';
const N=208;
function slots(lo,hi,d){
  let a=0;
  for(let x=lo;x<lo+d&&x<=hi;x++){
      const chainLength=1+Math.floor((hi-x)/d);
      a+=Math.ceil(chainLength/3);
  }
  return a;
}
const kept=[];
for(let m=1;m<=31;m++)for(let n=m+1;n<=67;n++){
  if(n===2*m)continue;
  let cases=0;
  for(let a=1;a<153;a++){
    const b=153-a;
    if(a>1+slots(m,N,m)||b>1+slots(n,N,n))continue;
    const minA=Math.max(2*a-122,0),minB=Math.max(2*b-122,0);
    if(minA>m+1||minB>n+1||minA+minB>2*n-m+1)continue;
    cases++;
  }
  if(!cases)continue;
  const first=Math.max(n,2*m+1),last=2*n;
  let W=[2*first+3,2*last-3];
  for(let w=W[0];w<=W[1];w++){
    let pairs=0;
    for(let x=first;x<=last;x++){
      const y=w-x;
      if(y>x&&y<=last)pairs++;
    }
    if(pairs<2)throw Error('two distinct representations missing');
  }
  const h=m-1+(W[1]-W[0]+1)-slots(W[0],W[1],m);
  if(h<56)throw Error('case not excluded: '+m+','+n);
  kept.push({m,n,h,cases});
}
if(kept.length!==5)throw Error('unexpected case count');
console.log(JSON.stringify(kept));
