// Restricted-diameter lattice scanner for the canonically based families.
#include <algorithm>
#include <array>
#include <cassert>
#include <numeric>
#include <iostream>
#include <vector>
#include <map>
using namespace std;
using I=long long;
constexpr int MAX=4,NN=643;
using V=array<I,MAX>;
using Eq=pair<V,I>;
using System=vector<Eq>;
I nplanes,vis[6],primitive,rejected,accepted,words;
int N,d,m,R;
V A[13],t;
I x[13];vector<string> E;
System S[5];
I fl(I a,I b){assert(b>0);return a/b-(a%b<0);}
System project(const System&Q,int k){
 vector<Eq> neg,pos;map<V,I> best;
 for(auto q:Q){
  I a=q.first[k];
  if(a<0)neg.push_back(q);else if(a>0)pos.push_back(q);else{
   auto p=best.emplace(q);if(!p.second)p.first->second=min(p.first->second,q.second);
  }
 }
 for(auto&[u,a]:pos)for(auto&[v,b]:neg){
  V w{};I c=b*u[k]-a*v[k],g=0;
  for(int i=0;i<k;i++){w[i]=v[i]*u[k]-u[i]*v[k];g=gcd(g,w[i]);}
  if(!g){if(c<0)return {{{},-1}};continue;}
  for(int i=0;i<k;i++)w[i]/=g;
  c=fl(c,g);
  auto p=best.emplace(w,c);if(!p.second)p.first->second=min(p.first->second,c);
 }
 return {best.begin(),best.end()};
}
bool use(int *L,int z,int c){
 if(L[z])return L[z]==c;
 L[z]=c;return true;
}
bool avoid(int *L,int *values,int k,int c){
 for(int i=0;i<k;i++)for(int j=0;j<i;j++){
  int z=values[i]+values[j];if(z<=N&&L[z]==c)return false;
 }
 return true;
}
void tryx(){
 if(accepted>100000000){cerr<<"size guard"<<endl;exit(2);}
 I g=0;for(int i=0;i<d;i++)g=gcd(g,t[i]);if(g!=1)return;
 primitive++;
 for(int j=0;j<10+m;j++){
  x[j]=0;for(int k=0;k<d;k++)x[j]+=A[j][k]*t[k];
  assert(x[j]>=0&&x[j]<=N);
 }
 assert(x[0]==0);
 for(int j=1;j<10;j++)assert(x[j]>x[j-1]);
 sort(x+10,x+10+m);
 int M=x[9]+x[9+m];assert(M<=N);
 int L[NN+1]={};int w[45];
 for(int c=0;c<m;c++){
  assert(x[10+c]>0);
  for(int j=0;j<10;j++){
   int z=x[j]+x[10+c];w[j]=z;
   if(!use(L,z,c+3))return;
  }
  if(!avoid(L,w,10,c+3))return;
 }
 int r=0,lo=0;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
  w[r]=x[j]-x[i];
  if(E[0][r]!='2'){
   if(L[w[r]])return;
   if(E[0][lo]=='2'||w[lo]>w[r])lo=r;
  }else assert(L[w[r]]>=3);
  r++;
 }
 rejected++;
 int U[45]={};bool ok=false;
 for(auto&e:E){
  int F[NN+1]={},vals[2][45],z[2]={};
  bool valid=true;
  for(int j=0;j<45;j++)if(e[j]!='2'){
   int c=(e[j]!=e[lo]);
   if(F[w[j]]&&F[w[j]]!=c+1){valid=false;break;}
   if(!F[w[j]]){F[w[j]]=c+1;vals[c][z[c]++]=w[j];}
  }
  if(!valid||!avoid(F,vals[0],z[0],1)||!avoid(F,vals[1],z[1],2))continue;
  ok=true;words++;
  for(int j=0;j<45;j++)U[j]|=(e[j]=='2'?4:1<<(e[j]!=e[lo]));
 }
 if(!ok)return;
 if(accepted++<R){
  cout<<M<<" "<<m;
  for(int j=0;j<10+m;j++)cout<<" "<<x[j];cout<<" ";
  for(int q:U)cout<<q;cout<<"\n";
 }
}
void rec(int k){
 assert(k>=0&&k<=MAX&&k<=d);
 vis[k]++;
 if(k==d){tryx();return;}
 if(k>=MAX)abort();
 I L=-1000000000,H=1000000000;
 for(auto&[u,a]:S[k+1]){
  I b=a;
  for(int i=0;i<k;i++)b-=u[i]*t[i];
  if(u[k]>0)H=min(H,fl(b,u[k]));
  else if(u[k]<0)L=max(L,-fl(b,-u[k]));
  else if(b<0)return;
  if(L>H)return;
 }
 assert(H<1000000000&&L>-1000000000);
 for(t[k]=L;t[k]<=H;t[k]++)rec(k+1);
}
void stats(){
 cerr<<nplanes<<" "<<primitive<<" "<<rejected<<" "<<accepted<<" "<<words<<" calls ";
 for(auto a:vis)cerr<<a<<",";
 cerr<<" t="<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 N=atoi(argv[1]);R=atoi(argv[2]);assert(N>0&&N<=NN);
 int q;
 while(cin>>d>>m>>q){
  assert(d<=MAX&&m>=1&&m<=3&&q>=1);
  for(int i=0;i<10+m;i++){A[i]={};for(int j=0;j<d;j++)cin>>A[i][j];}
  E.resize(q);for(auto&w:E){cin>>w;assert(w.size()==45);}
  System Y;
  for(int i=1;i<10;i++){
   V v{};for(int j=0;j<d;j++)v[j]=A[i-1][j]-A[i][j];
   Y.push_back({v,-1});
  }
  for(int i=10;i<10+m;i++){
   V v{},u{};
   for(int j=0;j<d;j++){v[j]=-A[i][j];u[j]=A[9][j]+A[i][j];}
   Y.push_back({v,-1});Y.push_back({u,N});
  }
  S[d]=Y;for(int k=d-1;k>=1;k--)S[k]=project(S[k+1],k);
  rec(0);
  if(++nplanes%5000==0)stats();
 }
 stats();
}
