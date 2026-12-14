'use strict';
// Exhaustive independent checks for the numerical steps, no colouring search.
const assert=(x,msg)=>{if(!x) throw Error(msg);};
function census(lo, hi) {
  const n=hi-lo+1, masks=[];
  for(let i=0;i<n;++i) for(let j=i+1;2*j-i<n;++j)
    masks.push((1<<i)|(1<<j)|(1<<(2*j-i)));
  const hist=[null,null,null,null,null,null,null,null,{},{}];
  for(let bits=0;bits<(1<<n);++bits) {
    let s=0; for(let v=bits;v;v&=v-1) ++s;
    if(s!==8&&s!==9) continue;
    if(masks.some(mask=>(mask&bits)===mask)) continue;
    const sums=new Set();
    for(let i=0;i<n;++i) if(bits&(1<<i))
      for(let j=i+1;j<n;++j) if(bits&(1<<j)) sums.add(2*lo+i+j);
    const h=hist[s]; h[sums.size]=(h[sums.size]||0)+1;
  }
  return hist.slice(8);
}
const hist19=census(86,104), hist20=census(85,104);
assert(JSON.stringify(hist19)==='[{"19":50,"20":74,"21":44,"22":50,"23":2},{}]', 'bad 19-site census');
assert(Object.values(hist20[0]).reduce((a,b)=>a+b,0)===469 && JSON.stringify(hist20[1])==='{"25":2}', 'bad 20-site census');

const geometry=[];
for(let m=1;m<=38;++m) for(let M=205;M<=208;++M) {
  const L=M-m;
  if(L<170) continue;
  for(let d=3;d<L;++d) {
    if(L%d) continue;
    const h=L/d;
    for(let s=1;s<=d;++s) {
      const g=s*h-85,K=(2*s-1)*h;
      if(g<0||K>2*M-249) continue;
      const bases=[];
      for(let b=85;2*b<=M;++b) {
        const shiftPairs=[];
        for(let x=m;x<=M-b&&x<m+b;++x)
          if((x-b)%d===0&&x!==b) shiftPairs.push([x,x+b]);
        const centeredPairs=[];
        for(let y=b-d;y>=m;y-=d) centeredPairs.push([y,2*b-y]);
        if(shiftPairs.length<=g && centeredPairs.length<=g) bases.push(b);
      }
      const k=Math.max(213-M,K-2*M+257);
      if (bases.length<k) continue;
      const canPack=(at, chosen)=>{
        if(chosen.length===k) return true;
        for(let i=at;i<bases.length;++i) {
          const x=bases[i];
          if(chosen.some((a,j)=>chosen.slice(j+1).some(b=>a+x===2*b))) continue;
          if(canPack(i+1,chosen.concat(x))) return true;
        }
        return false;
      };
      if(canPack(0,[])) geometry.push([m,M,d,s,g]);
    }
  }
}
const geo=JSON.stringify(geometry);
assert(geo==='[]','modular residuals '+geo);

function triples(x,y){
  return Array.from({length:16},(_,i)=>[x+6*i,y+6*i,x+y+12*i]);
}
for(const [R,Ts] of [[[1,2,3],triples(13,14)],[[3,4,5],triples(10,11)]]) {
  assert(new Set(Ts.flat()).size===48,'disjoint triples');
  assert(Ts.every(([a,b,c])=>a<b&&a+b===c&&[a,b,c].every(x=>x>=9&&x<=207&&R.includes(x%6))), 'bad triple');
}

console.log(JSON.stringify({hist19,hist20,geometry},null,2));
