'use strict';
const fs = require('node:fs');
const {anchors,branches}=JSON.parse(fs.readFileSync(require('node:path').join(__dirname,'certificate.json'),'utf8'));
const check=(x,msg)=>{if(!x)throw Error(msg);};
const bit=c=>1<<(c-1);
const colors=Array(209).fill(0);
anchors.forEach((xs,i)=>xs.forEach(x=>{check(Number.isInteger(x)&&x>=1&&x<=104&&!colors[x],'bad anchor');colors[x]=bit(i+1);}));
check(anchors.length===5&&colors.filter(Boolean).length===37,'anchor count');
const start=colors.map((c,i)=>i>=105?31:c);
let unary=0;
for(let x=1;x<=208;x++)for(let y=x+1;x+y<=208;y++){
  const tri=[x,y,x+y], f=tri.filter(z=>colors[z]), s=tri.filter(z=>z>=105);
  if(f.length===2&&s.length===1&&colors[f[0]]===colors[f[1]]){
    start[s[0]]&=~colors[f[0]];
    unary++;
  }
}
check(unary===74&&start.slice(105).every(Boolean),'initial masks');
const out=[];
for(let c=1;c<=5;c++){
  const m=start.slice();
  m[208]&=bit(c);
  let conflict=m[208]?null:208;
  for(const [u,k,[x,y,z]] of branches[c]){
    if(conflict!==null) break;
    check(Number.isInteger(k)&&k>=1&&k<=5&&Number.isInteger(x)&&Number.isInteger(y)&&x>=1&&x<y&&x+y===z&&z<=208,'weak Schur triple');
    const tri=[x,y,z], b=bit(k);
    check(tri.includes(u)&&u>=105,'target');
    check(tri.filter(t=>t!==u).every(t=>m[t]===b),'two forcing premises');
    m[u]&=~b;
    if(!m[u]) conflict=u;
  }
  check(conflict!==null,'branch not refuted: '+c);
  out.push([c,conflict]);
}
console.log(JSON.stringify({anchors:colors.filter(Boolean).length,unaryOccurrences:unary,branchConflicts:out}));
