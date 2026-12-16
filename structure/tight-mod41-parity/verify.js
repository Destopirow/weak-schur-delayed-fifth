const text=x=>console.log(JSON.stringify(x));
const near=(x,p)=>Math.min(x,p-x);
function choose(a,k,f,b=[]){if(!k){f(b);return}for(let j=0;j<=a.length-k;j++)choose(a.slice(j+1),k-1,f,[...b,a[j]])}
const seq=n=>Array.from({length:n},(_,i)=>i);
function words(n){let out=[]; for(let z=0;z<2**(n-1);z++){let w=seq(n).map(i=>(2*z>>i)&1); if(seq(n).every(i=>seq(n-i-2).every(t=>{let j=i+t+1;return i+j+1>=n||w[i]!=w[j]||w[i]!=w[i+j+1]})))out.push(w)}return out}
function cap(w){let masks=[[],[]];for(let c=0;c<2;c++)for(let m=0;m<256;m++){let ok=true;for(let d=1;d<=w.length;d++)if(w[d-1]==c&&(m&(m>>d)))ok=false;if(ok)masks[c].push(m)}let best=0;for(let a of masks[0])for(let b of masks[1])if(!(a&b))best=Math.max(best,(a|b).toString(2).replaceAll('0','').length);return best}
function target(p,P,k){
 let allowed=seq(p).slice(1).filter(d=>!P.includes(near(d,p)));
 function extend(list,k){if(k==0)return true;for(let i=0;i<=list.length-k;i++){let x=list[i];if(extend(list.slice(i+1).filter(y=>!P.includes(near(y-x,p))),k-1))return true}return false}
 return extend(allowed,k-1)
}
const gap=seq(7).map(i=>{let m=i+1,es=seq(8-m).map(j=>(1<<j)|(1<<(j+m)));return Math.min(...seq(256).filter(M=>es.every(e=>M&e)).map(M=>M.toString(2).replaceAll('0','').length))});
const tight13=[[1,5],[2,3],[4,6]].map(P=>[target(13,P,4),target(13,P,5)]);
const iso=seq(5).map(k=>{let best=0;for(let m=0;m<8192;m++){let t=seq(13).filter(i=>m>>i&1);if(t.some(x=>t.some(y=>near(Math.abs(x-y),13)==1)))continue;let i=t.filter(x=>!t.some(y=>[1,5].includes(near(Math.abs(x-y),13)))).length;if(i>=k)best=Math.max(best,t.length)}return best});
const short=[6,7].map(n=>words(n).map(w=>[w.join(''),cap(w)]));
let c=0,L=[];choose(seq(20).map(i=>i+1),5,P=>{let D=[...P,...P.map(x=>41-x)];if(D.some(x=>D.some(y=>D.includes((x+y)%41))))return;c++;if(!target(41,P,11))L.push(P)});
let C=[]; choose(L,4,B=>{if(new Set(B.flat()).size==20) C.push(B)});
const key=B=>B.map(P=>P.slice().sort((x,y)=>x-y).join(',')).sort().join(';');
let pool=new Set(C.map(key)),ors=[];
while(pool.size){let b=pool.values().next().value,B=b.split(';').map(x=>x.split(',').map(Number));let orb=new Set(seq(40).map(i=>key(B.map(P=>P.map(x=>near(((i+1)*x)%41,41))))));ors.push(orb.size);for(let z of orb)if(!pool.delete(z))throw Error('orbit not in remaining pool')}
let sample=C.some(B=>key(B)==key([[1,4,6,14,16],[2,3,7,8,20],[5,9,11,12,13],[10,15,17,18,19]]));
const out={gap,tight13,iso,short,c,tight:L.length,covers:C.length,orbits:ors.sort((x,y)=>x-y),sample};
if(JSON.stringify(out)!==JSON.stringify({gap:[4,4,3,4,3,2,1],tight13:[[true,false],[true,false],[true,false]],iso:[6,6,6,5,4],short:[[['010110',6],['001110',6],['001101',6],['001011',5],['001111',6]],[['0010110',5],['0011110',5],['0010111',5]]],c:844,tight:64,covers:71,orbits:[1,10,20,20,20],sample:true}))throw Error(JSON.stringify(out));
text(out);
if(process.argv.includes("--low")){
for(const p of [35,37,38,40]){
const n=p>>1, full=(1<<n)-1;
const pair=seq(p).map(x=>x ? 1<<(near(x,p)-1) : 0);
let z=0, good=[];
for(let m=1;m<=full;m++){
 const d=seq(p).slice(1).filter(x=>m&pair[x]); if(d.length<=4)continue;
 if(d.some(x=>d.some(y=>m&pair[(x+y)%p])))continue;
 z++;if(!target(p,d.filter(x=>2*x<=p),d.length+1))good.push(m);
}
const S=new Set(good);let pairs=new Map();
for(let i=0;i<good.length;i++)for(let j=i+1;j<good.length;j++){let a=good[i],b=good[j];if(a&b)continue;let v=a|b;pairs.set(v,(pairs.get(v)??0)+1)}
let match=0;for(let [u,a] of pairs)match+=a*(pairs.get(full^u)??0);
const out=[z,good.length,match/6];if(JSON.stringify(out)!==JSON.stringify({35:[1033,57,0],37:[1440,72,0],38:[3065,100,0],40:[4330,144,0]}[p]))throw Error(JSON.stringify(out));text([p,...out]);
}
}