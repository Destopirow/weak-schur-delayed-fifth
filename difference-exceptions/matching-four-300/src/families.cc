// Normalize dimension-r affine lattice families from atlas_stage by
// row and column Hermite elimination. Compile with -ftrapv.
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <algorithm>
#include <numeric>
using namespace std;
using I=long long;
using V=array<I,9>;
using Matrix=array<V,10>;
I fl(I a,I b){assert(b>0);return a/b-(a%b<0);}
array<I,3> eg(I a,I b){
 if(!b)return {abs(a),a>=0?1:-1,0};
 auto [g,s,t]=eg(b,a%b);return {g,t,s-(a/b)*t};
}
void combine(I&a,I&b,I s,I t,I u,I v){
 I p=a*s+b*t,q=a*u+b*v;a=p;b=q;
}
void eliminate(Matrix&A,int d){
 Matrix H=A; // upper triangular row basis for the coefficient lattice
 for(int k=0;k<d;k++){
  for(int i=k+1;i<10;i++)if(H[i][k]){
   auto [g,s,t]=eg(H[k][k],H[i][k]);
   I u=-H[i][k]/g,v=H[k][k]/g;
   for(int j=0;j<d;j++)combine(H[k][j],H[i][j],s,t,u,v);
  }
  if(H[k][k]<0)for(auto&x:H[k])x=-x;
  assert(H[k][k]>0);
  for(int i=0;i<k;i++){
   I u=fl(H[i][k],H[k][k]);for(int j=0;j<d;j++)H[i][j]-=u*H[k][j];
  }
 }
 // Express each original row as a combination of the basis.
 for(auto&v:A){
  for(int i=0;i<d;i++){
   assert(v[i]%H[i][i]==0);
   v[i]/=H[i][i];for(int j=i+1;j<d;j++)v[j]-=v[i]*H[i][j];
  }
 }
 // Canonical column Hermite form under unimodular variable changes.
 int h=0;
 for(int k=0;k<d;k++){
  while(h<10&&all_of(A[h].begin()+k,A[h].end(),[](I t){return !t;}))h++;
  assert(h<10);
  for(int j=k+1;j<d;j++)if(A[h][j]){
   auto [g,s,t]=eg(A[h][k],A[h][j]);
   I u=-A[h][j]/g,v=A[h][k]/g;
   for(auto&r:A)combine(r[k],r[j],s,t,u,v);
  }
  if(A[h][k]<0)for(auto&r:A)r[k]=-r[k];
  assert(A[h][k]>0);
  for(int j=0;j<k;j++){
   I v=fl(A[h][j],A[h][k]);for(auto&r:A)r[j]-=v*r[k];
  }
  h++;
 }
}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int d,m;char ch;string e;
 using Key=pair<Matrix,string>;
 map<Key,set<string>> families;map<pair<int,int>,I> counts;
 while(cin>>d>>m){
  Matrix A{};assert(d>0&&d<=9);
  for(auto&v:A)for(int k=0;k<d;k++){cin>>v[k]>>ch;assert(ch==',');}
  cin>>e;if(!cin||e.size()!=45)break;
  for(int i=0;i<m*d;i++){I t;cin>>t>>ch;assert(ch==',');}
  if(!cin)break;
  for(int i=9;i>=0;i--)for(int k=0;k<d;k++)A[i][k]-=A[0][k];
  eliminate(A,d);
  string a=e;
  for(auto&c:a)if(c!='2')c='0';
  if(e[e.find_first_not_of('2')]=='1')for(auto&c:e)if(c!='2')c='1'+'0'-c;
  families[{A,a}].insert(e);
 }
 for(auto&[k,r]:families){
  const auto&[A,t]=k;int d=0;
  for(auto&v:A)for(int i=0;i<9;i++)if(v[i])d=max(d,i+1);
  set<V> S;
  int a=0;
  for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)if(t[a++]=='2'){
   V v{};for(int k=0;k<d;k++)v[k]=A[j][k]-2*A[i][k];
   S.insert(v);
  }
  counts[{d,S.size()}]++;
  cout<<d<<" "<<S.size()<<" "<<r.size();
  for(auto&v:A)for(int j=0;j<d;j++)cout<<" "<<v[j];
  for(auto&v:S)for(int j=0;j<d;j++)cout<<" "<<v[j];
  for(auto&e:r)cout<<" "<<e;
  cout<<"\n";
 }
 for(auto&[k,m]:counts)cerr<<k.first<<" "<<k.second<<" "<<m<<"\n";
}
