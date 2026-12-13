// Given two residual packets and complete endpoint supports, enforce
// every distance-colour equality from both possible pairings. Given
// the marked packets, the remaining doubling forest has at most
// one perfect matching (each connected component is a path).
struct Palette{
 int rlabel=0;int par[MAXM],idx[MAXM]={},label[64],degree[2][64]={},remain[2][3],qk[2],sz=0;int sent[64],ns=0;
 bool endpoint[MAXM]={},done[MAXM],D[MAXM]={};
 vector<array<int,3>> clauses[64];
 int get(int v){return par[v]==v?v:par[v]=get(par[v]);}
 void bind(int a,int b){par[get(a)]=get(b);}
 bool extend(){
  int q[MAXM],h=0,m=0;unsigned char domain[MAXM];int qcol[3][MAXM],szc[3]={};
  for(int x=1;x<=M;x++){
   domain[x]=D[x]?7:0;
   if(endpoint[x]){domain[x]=1<<label[idx[x]];q[m++]=x;}
  }
  while(h<m){
   int x=q[h++],c=__builtin_ctz((unsigned)domain[x]);
   for(int j=0;j<szc[c];j++){
    int y=qcol[c][j];
    for(int z:{x+y,abs(x-y)}){
     if(z>M||z==x||z==y||!(domain[z]&(1<<c)))continue;
     domain[z]&=~(1<<c);
     if(!domain[z])return false;
     if(!(domain[z]&(domain[z]-1)))q[m++]=z;
    }
   }
   qcol[c][szc[c]++]=x;
  }
  return true;
 }
 bool go(int j,int maxcol){
  if(j==ns)return extend();
  int i=sent[j];
  for(int c=0;c<3;c++){
   if(remain[0][c]<degree[0][i]||remain[1][c]<degree[1][i])continue;
   if(i==qk[0]&&c!=0)continue;
   if(i==qk[1]&&c!=rlabel)continue;
   label[i]=c;
   bool ok=true;
   for(auto& a:clauses[i])if(label[a[0]]==c&&label[a[1]]==c&&label[a[2]]==c){ok=false;break;}
   if(ok){
    for(int a=0;a<2;a++)remain[a][c]-=degree[a][i];
    if(go(j+1,max(maxcol,c)))return true;
    for(int a=0;a<2;a++)remain[a][c]+=degree[a][i];
   }
   label[i]=-1;
  }
  return false;
 }
 bool check(State&s){
  for(int i=0;i<=M;i++)par[i]=i;
  for(int i=0;i<s.n;i++)for(int j=0;j<i;j++)D[abs(s.v[i]-s.v[j])]=true;
  for(int side=0;side<2;side++){
   fill(done,done+M+1,false);
   for(int k=0;k<nE[side];k++){
    auto&e=P[curE[side][k]];
    for(int i=0;i<e.n;i++){bind(e.v[0],e.v[i]);done[e.v[i]]=true;}
   }
   auto&p=P[s.got[side]];
   for(int i=0;i<p.n;i++){bind(p.v[0],p.v[i]);done[p.v[i]]=true;}
   for(int j=0;j<s.n;j++){int z=cv(s.v[j],side);if(z)endpoint[z]=true;}
   for(int x=1;x<=M;x++)if(s.in[cv(x,side)]&&!done[x]){
    if(2*x>M||!s.in[cv(2*x,side)]||done[2*x])return false;
    done[x]=done[2*x]=true;bind(x,2*x);
   }
  }
  for(int x=1;x<=M;x++)if(endpoint[x]){int r=get(x);if(!idx[r])idx[r]=++sz;idx[x]=idx[r];}
  for(int side=0;side<2;side++){
   qk[side]=idx[P[s.got[side]].v[0]];
   for(int i=0;i<s.n;i++){int x=cv(s.v[i],side);if(x)degree[side][idx[x]]++;}
   for(int j=1;j<=sz;j++)if(degree[side][j]>10||(j==qk[side]&&degree[side][j]>9))return false;
  }
  vector<int>H;
  for(int x=1;x<=M;x++)if(endpoint[x])H.push_back(x);
  for(int x:H)for(int y:H){
   if(y>=x||x+y>M)break;
   if(!endpoint[x+y])continue;
   int a=idx[x],b=idx[y],c=idx[x+y];
   if(a==b&&b==c)return false;
   array<int,3>tuple{a,b,c};
   for(int i:tuple)clauses[i].push_back(tuple);
  }
  for(int i=1;i<=sz;i++){sent[ns++]=i;label[i]=-1;}
  sort(sent,sent+ns,[&](int a,int b){
   auto score=[&](int x){return (x==qk[0]?1000000:0)+(x==qk[1]?100000:0)+(int)clauses[x].size();};
   return score(a)>score(b);
  });
  for(int rq:{0,1}){
   if(rq==1&&qk[0]==qk[1])continue;
   rlabel=rq;
   for(int j=0;j<3;j++)remain[0][j]=10-(j==0),remain[1][j]=10-(j==rq);
   if(go(0,-1))return true;
  }
  return false;
 }
};
