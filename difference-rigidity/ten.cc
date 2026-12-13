// Ten same-colour points, all differences in a 3-colour weakly sum-free set.
// 0 is a distinguished anchor; labels 0 old, 1 and 2 fresh.
// Complete ordered graph enumeration with exact AP elimination; no SAT.
#include <algorithm>
#include <array>
#include <cassert>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
constexpr int n=10;
using Int=long long;
using Vec=array<Int,n>;
using Mask=bitset<170>;
struct AP{int i,j,k;Vec v;Mask bad;};
AP ap[170];int Id[n+1][n+1][n+1];int nap;
int E[n+1][n+1],out[n+1][3];
long long calls[n+1],attempts[n+1],linear[n+1],eliminated,perfect,leaves;
Vec diff(int i,int j){Vec v{};for(int k=i;k<j;k++)v[k]=1;return v;}
void prep(){
 for(int i=0;i<=n;i++)for(int j=i+1;j<=n;j++)for(int k=j+1;k<=n;k++){
  int q=Id[i][j][k]=nap++;
  Vec v=diff(i,j);for(int t=j;t<k;t++)v[t]=-1;
  ap[q]={i,j,k,v,{}};
 }
 for(int i=0;i<nap;i++)for(int j=0;j<nap;j++)for(int s:{1,-1}){
  bool pos=false,neg=false;
  for(int t=0;t<n;t++){
   int z=ap[i].v[t]+s*ap[j].v[t];pos|=z>0;neg|=z<0;
  }
  if(pos!=neg)ap[i].bad.set(j);
 }
}
void normalize(Vec&v){
 Int g=0;for(Int x:v)if(x){g=gcd(g,x);if(g==1)break;}
 if(g>1)for(Int&x:v)x/=g;
}
struct Lin{
 array<Vec,n>r{};int rk=0;
 Vec reduce(Vec v,bool common=false)const{
  for(int k=0;k<n;k++)if(r[k][k]&&(common||v[k])){
   Int a=r[k][k],b=v[k];
   for(int j=0;j<n;j++)v[j]=v[j]*a-r[k][j]*b;
   if(!common)normalize(v);
  }
  return v;
 }
 bool add(int q){
  Vec v=reduce(ap[q].v);
  for(int k=0;k<n;k++)if(v[k]){
   if(v[k]<0)for(Int&x:v)x=-x;
   if(*min_element(v.begin(),v.end())>=0)return false;
   assert(!r[k][k]);r[k]=v;rk++;return true;
  }
  return true;
 }
 bool admissible(int last)const{
  if(!rk)return true;
  for(int i=0;i<last;i++)if(r[i][i]){
   Vec v=reduce(diff(i,i+1));
   if(*max_element(v.begin(),v.end())<=0)return false;
  }
  Vec vals[55];int colours[55];int m=0;
  for(int j=1;j<=last;j++)for(int i=0;i<j;i++){
   Vec v=reduce(diff(i,j),true);
   for(int p=0;p<m;p++)if(colours[p]!=E[i][j] && vals[p]==v)return false;
   vals[m]=v;colours[m++]=E[i][j];
  }
  return true;
 }
};
struct Incoming{
 int source,mask,twos;
};
vector<Incoming> choices[n+1][n+1];
void initialize(){
 for(int j=2;j<=n;j++)for(int old=0;old<j;old++)
  for(int a=0;a<j;a++){
   if(a&&((old==0&&a!=1)||a<=old))continue;
   // No incoming old edge is required, even at the largest position.
   for(int mask=0;mask<(1<<(j-1));mask++){
    if(a&&mask>>(a-1)&1)continue;
    int two=__builtin_popcount(mask),one=j-1-!!a-two;
    // No fresh indegree bound: reversing the order loses the left anchor.
    // At (1,2), or at (1,3) if (1,2) is old, name first fresh colour 1.
    if(j==2&&(mask&1))continue;
    if(j==3&&old==1&&(mask&1))continue;
    choices[j][old].push_back({a,mask,two});
   }
  }
}
bool matched(){
 bool used[n+1]={};
 for(int i=1;i<=n;i++)if(!used[i]){
  int j=i+1;
  while(j<=n&&E[i][j])j++;
  if(j>n||used[j])return false;
  used[i]=used[j]=true;
 }
 return true;
}
bool expected(const Lin&L){
 if(L.rk!=9)return false;
 const int A[11]={0,9,10,11,12,13,14,15,16,17,18};
 const int B[11]={0,9,10,12,13,14,15,16,17,18,20};
 for(const int*P:{A,B}){
  bool ok=true;
  for(auto &r:L.r){
   Int t=0;for(int k=0;k<n;k++)t+=r[k]*(P[k+1]-P[k]);
   if(t)ok=false;
  }
  if(ok)return true;
 }
 return false;
}
void rec(int j,int old,Mask bad,const Lin&L){
 ++calls[j];
 int fresh[11];
 for(auto [a,mask,two]:choices[j][old]){
   ++attempts[j];
   bool ok=true;
   for(int i=1;i<j;i++){
    int c=(i==a)?0:1+(mask>>(i-1)&1);
    E[i][j]=c;
    if(c&&out[i][c]==4){ok=false;break;}
   }
   if(!ok)continue;
   int eq[46],cnt=0;Mask block=bad;
   if(a){
    int z=Id[0][a][j];
    if(block[z])continue;
    block|=ap[z].bad;eq[cnt++]=z;
   }
   for(int k=2;k<j&&ok;k++)for(int i=1;i<k;i++)if(E[i][k]==E[i][j]&&E[k][j]==E[i][j]){
    int z=Id[i][k][j];
    if(block[z]){ok=false;break;}
    block|=ap[z].bad;eq[cnt++]=z;
   }
   if(!ok)continue;
   if(j==n&&matched()){perfect++;continue;}
   ++linear[j];
   Lin K=L;
   for(int i=0;i<cnt;i++)if(!K.add(eq[i])){ok=false;break;}
   if(!ok||!K.admissible(j))continue;
   if(j==n){
    ++leaves;
    cout<<"candidate "<<K.rk<<" "<<expected(K)<<" ";
    for(int i=1;i<n;i++)for(int k=i+1;k<=n;k++)cout<<E[i][k];
    cout<<endl;continue;
   }
   for(int i=1;i<j;i++)out[i][E[i][j]]++;
   rec(j+1,a?a:old,block,K);
   for(int i=1;i<j;i++)out[i][E[i][j]]--;
 }
}
int main(){
 prep();initialize();rec(2,0,Mask(),Lin());
 for(int j=2;j<=n;j++)cout<<"depth "<<j<<" "<<calls[j]<<" "<<attempts[j]<<" "<<linear[j]<<'\n';
 cout<<"end "<<perfect<<" "<<leaves<<" "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
