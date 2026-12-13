// Filter old match geometries by a two-colouring of every fresh
// difference. At an accepted assignment, recheck all weak sums explicitly.
#include <array>
#include <cassert>
#include <iostream>
#include <algorithm>
#include <vector>
using namespace std;
constexpr int N=100;
using State=array<int,N>;
bool rec(State p){
 while(true){
  bool more=false;
  for(int y=2;y<N;y++)if(p[y]>0)for(int x=1;x<y;x++)if(p[x]==p[y]){
   for(int z:{x+y,y-x}){
    if(z==x||z>=N||p[z]<0)continue;
    if(p[z]==p[x])return false;
    if(!p[z]){p[z]=3-p[x];more=true;}
   }
  }
  if(!more)break;
 }
 int u=0,k=-1;
 for(int i=1;i<N;i++)if(p[i]==0){
  int cnt=0;
  for(int j=1;j<N;j++)if(j!=i&&p[j]>=0){
   cnt+=i+j<N&&p[i+j]>=0;cnt+=p[abs(i-j)]>=0;
  }
  if(cnt>k){u=i;k=cnt;}
 }
 if(!u){
  for(int x=1;x<N;x++)if(p[x]>0)for(int y=x+1;x+y<N;y++)
   assert(p[x]!=p[y]||p[x]!=p[x+y]);
  return true;
 }
 p[u]=1;if(rec(p))return true;
 p[u]=2;return rec(p);
}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int a,b,t=0,n=0;
 array<int,10>X;
 while(cin>>a>>b){
  for(int&i:X){cin>>i;assert(cin&&i>0&&i+b<N);}
  State old{},p{};p.fill(-1);
  for(int x:X)for(int y:{x,x+a,x+b}){assert(!old[y]);old[y]=1;}
  for(int x:X)for(int y:X)if(x<y&&!old[y-x])p[y-x]=0;
  n++;
  if(!rec(p))continue;
  cout<<a<<" "<<b;
  for(int x:X)cout<<" "<<x;
  cout<<"\n";t++;
 }
 cerr<<n<<" "<<t<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
