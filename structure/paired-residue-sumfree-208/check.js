// Exact independent replay. Run with Node.js; no packages.
const w=[], words=[];
function nextWord() {
  if(w.length===9){words.push(w.join(""));return;}
  const n=w.length+1, max=Math.min(2,w.length?1+Math.max(...w):0);
  for(let c=0;c<=max;c++){
    let ok=true;
    for(let x=1;x<n-x;x++)if(w[x-1]===c&&w[n-x-1]===c){ok=false;break;}
    if(ok){w.push(c);nextWord();w.pop();}
  }
}
nextWord();
const tracks={};
for(const n of [18,19,20]){
  tracks[n]={};
  for(const W of words){
    const val=new Int8Array(n).fill(-1), start=n===20?7:6, centres=new Set();
    const lag=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+W[Math.abs(j-i)-1]));
    function search(left){
      if(!left){centres.add(val.slice(start,start+6).join(""));return;}
      let site=-1, mask=0, min=4;
      for(let i=0;i<n;i++){
        if(val[i]>=0)continue;
        let m=7;
        for(let j=Math.max(0,i-9);j<=Math.min(n-1,i+9);j++){
          const v=val[j]; if(v>=0&&v===lag[i][j])m&=~(1<<v);
        }
        const cnt=(m&1)+((m>>1)&1)+((m>>2)&1);
        if(!cnt)return;
        if(cnt<min){site=i;mask=m;min=cnt;}
      }
      for(let c=0;c<3;c++)if(mask&(1<<c)){val[site]=c;search(left-1);val[site]=-1;}
    }
    search(n);
    if(centres.size)tracks[n][W]=[...centres].sort();
  }
}
const replay={};
for(const d of [21,22,23]){
  const rel=new Set(), can=x=>Math.min(x,d-x);
  for(let x=1;x<d;x++)for(let y=1;y<d;y++){
    const z=(x+y)%d;
    if(z&&2*x!==d&&2*y!==d&&2*z!==d)rel.add([...new Set([x,y,z].map(can))].sort((a,b)=>a-b).join(","));
  }
  const groups=[0,0,0,0];let seen=0,passed=0;
  for(const key of rel){
    const S=key.split(",").map(Number);groups[S.length]++;
    for(const W of Object.keys(tracks[18])){
      const options=S.map(r=>tracks[Math.floor((208+r)/d)+Math.floor((208-r)/d)+1][W]??[]);
      if(options.some(x=>!x.length))continue;
      const clr=new Int8Array(209).fill(-1);
      for(let i=1;i<=9;i++)clr[d*i]=+W[i-1];
      function product(j){
        if(j===S.length){
          seen++;
          for(let x=1;x<=208;x++)if(clr[x]!==-1)
            for(let y=x+1;y<=208-x;y++)if(clr[x]===clr[y]&&clr[x]===clr[x+y])return;
          passed++;return;
        }
        const r=S[j],ix=[3*d-r,2*d-r,d-r,r,d+r,2*d+r];
        for(const w of options[j]){
          for(let i=0;i<6;i++)clr[ix[i]]=+w[i];
          product(j+1);
        }
        for(const i of ix)clr[i]=-1;
      }
      product(0);
    }
  }
  replay[d]={groups,seen,passed};
}
const expected=[362,3375,44825];
if(words.length!==525||[21,22,23].some((d,i)=>replay[d].seen!==expected[i]||replay[d].passed))
  throw Error("replay mismatch");
console.log(JSON.stringify({words:words.length,tracks,replay}));
