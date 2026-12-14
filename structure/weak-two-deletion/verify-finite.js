// Standalone Node.js; no imports, solver or data files.
function check(x){if(!x)throw Error("failed proof check")}
function nine(){
  let V=["0"],counts=[1];
  for(let i=2;i<=9;i++){
    const next=[];
    for(const v of V)for(const c of "01"){
      let ok=true;
      for(let x=1;2*x<i;x++)if(v[x-1]===c&&v[i-x-1]===c)ok=false;
      if(ok)next.push(v+c)
    }
    V=next;counts.push(V.length);
    if(i===8)check(V.length===1&&V[0]==="00101110")
  }
  check(!V.length);return counts
}
function test(m){
  const N=5*m+3,t=Math.max(1,m-2),Z=[0],D=[],H=new Uint8Array(N+1);
  const cores=[0,0,0],X=[0],used=new Uint8Array(N+1);
  used[0]=1;
  let checks=0,leaves=0;
  function findSix(){
    const n=X.length;if(n===6)return true;
    next:for(let y=X[n-1]+1;y<=N-(5-n);y++){
      for(let x of X)if(H[y-x]||(2*x>=y&&used[2*x-y]))continue next;
      X.push(y);used[y]=1;
      if(findSix())return true;
      X.pop();used[y]=0
    }
    return false
  }
  function cover(free){
    check(findSix()&&X.length===6);checks++;
    const E=new Set();
    for(let i=0;i<6;i++){
      check(0<=X[i]&&X[i]<=N);
      for(let j=0;j<i;j++){
        const e=X[i]-X[j];check(e>0&&!H[e]);E.add(e);
        for(let k=0;k<j;k++)check(X[k]+X[i]!==2*X[j])
      }
    }
    while(X.length>1)used[X.pop()]=0;
    if(!free){leaves++;return}
    for(let e of E){
      H[e]=1;cover(free-1);H[e]=0
    }
  }
  function extend(){
    const a=Z.length,free=m-1-D.length-(t-a);check(free>=0&&free<=2);
    if(a===t){cores[free]++;cover(free);return}
    let top=N-4-(t-a-1);
    if(!free&&a>=2)top=Math.min(top,Z[a-1]+Z[1]);
    for(let y=Z[a-1]+1;y<=top;y++){
      const b=D.length;
      for(let i=0;i<a;i++){
        const h=y-Z[i];
        if(!H[h]){H[h]=1;D.push(h)}
        if(D.length>b+1+free)break
      }
      if(D.length<=b+1+free){Z.push(y);extend();Z.pop()}
      while(D.length>b)H[D.pop()]=0
    }
  }
  extend();
  return [m,...cores,checks,leaves]
}
console.log(nine().join(" "));
for(let m=2;m<=21;m++)console.log(test(m).join(" "));
