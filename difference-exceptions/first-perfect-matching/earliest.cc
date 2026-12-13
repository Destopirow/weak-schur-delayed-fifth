// Bounded interval matching enumeration: old labels only.
// All integer starts are positive. No AP, matching symmetry or fresh SAT pruning.
#include <bits/stdc++.h>
using namespace std;
constexpr int Z=301;
using Bits=bitset<Z>;using Clique=bitset<512>;
struct Edge{int x,y;};
int N,a,b;Edge e[512];int M;Clique K[512];int starts[10];
long long calls[6],tested[6],accepted[6],cases;
bool geometry(int n,Bits& F){
 Bits old;
 for(int i=0;i<n;i++){
  int x=starts[i];
  if(old[x]||old[x+a]||old[x+b])return false;
  old.set(x);old.set(x+a);old.set(x+b);
 }
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){
  int x=starts[i],y=starts[j];if(x>y)swap(x,y);
  int d=y-x;
  if(old[d]){if(x!=d&&x+a!=d&&x+b!=d)return false;}
  else F.set(d);
 }
 return true;
}
void dfs(Clique C,int k){
 calls[k]++;
 if(k>=3){
  Bits F;
  if(!geometry(2*k,F))return;
  tested[k]++;

  accepted[k]++;
 }
 if(k==5){
  cout<<a<<" "<<b;for(int i=0;i<10;i++)cout<<" "<<starts[i];cout<<"\n";
  return;
 }
 for(int i=C._Find_first();i<512;i=C._Find_next(i)){
  C.reset(i);Clique U=C&K[i];
  if((int)U.count()<4-k)continue;
  starts[2*k]=e[i].x;starts[2*k+1]=e[i].y;dfs(U,k+1);
 }
}
void pairtest(){
 M=0;
 for(int z:{0,a,b})for(int i=1;2*i+z+b<=N;i++){
  starts[0]=i;starts[1]=2*i+z;Bits F;
  if(geometry(2,F))e[M++]={starts[0],starts[1]};
 }
 for(int i=0;i<M;i++){
  K[i].reset();starts[0]=e[i].x;starts[1]=e[i].y;
  for(int j=i+1;j<M;j++){
   starts[2]=e[j].x;starts[3]=e[j].y;Bits F;
   if(geometry(4,F))K[i].set(j);
  }
 }
 Clique C;for(int i=0;i<M;i++)C.set(i);
 dfs(C,0);cases++;
}
void stats(){
 cerr<<N<<" "<<cases;
 for(int i=3;i<=5;i++)cerr<<" | "<<calls[i]<<" "<<tested[i]<<" "<<accepted[i];
 cerr<<" t="<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(int argc,char**argv){
 N=atoi(argv[1]);assert(N>=12&&N<Z);
 for(b=2;b<=N-10;b++)for(a=1;a<b;a++)pairtest();
 stats();
}
