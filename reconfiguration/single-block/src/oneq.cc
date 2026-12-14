// Project the 207 component onto the seven non-frozen sites of D.
// Build the forbidden patterns from the exact domains and the
// mathematical definition. All counts fit below 2^63.
#include <cstdint>
#include <vector>
#include <utility>
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
using M=uint64_t;using Count=long long;
constexpr int Q[7]={2,52,57,171,176,179,180};
M site[208],alt[2],seven;
int choices[208],safe[208];
Count freq[128],nodes,leaves;
using Edge=pair<M,int>;using List=vector<Edge>;
int pc(M u){return __builtin_popcountll(u);}
int project(M u){
 int r=0;
 for(int j=0;j<7;j++)if(u&site[Q[j]])r|=1<<j;
 return r;
}
void rec(M a,M b,M assigned,const List& E){
 nodes++;M avail[2]={a,b};
 int score[60]={},best=0;M v=0;
 for(auto [p,c]:E)if((p&avail[c])==p){
  for(M z=p;z;z&=z-1){
   int i=__builtin_ctzll(z);int t=(score[i]+=4-pc(p));
   if(t>best){best=t;v=z&-z;}
  }
 }
 if(!v){
  leaves++;
  Count w=1;
  for(M z=(a|b)&~seven;z;z&=z-1)w*=1+!!((z&-z)&a)+!!((z&-z)&b);
  int forced=project(assigned),flex=project(a);
  assert(!(forced&flex)&&!(seven&b));
  for(int t=flex;;t=(t-1)&flex){freq[forced|t]+=w;if(!t)break;}
  return;
 }
 for(int x=0;x<=2;x++){
  if(x<2&&!(v&avail[x]))continue;
  M rest[2]={a&~v,b&~v};bool ok=true;List next;next.reserve(E.size());
  for(auto [p,c]:E){
   if(p&v){if(c!=x)continue;p^=v;}
   if((p&rest[c])!=p)continue;
   if(!p){ok=false;break;}
   if(pc(p)==1)rest[c]&=~p;else next.push_back({p,c});
  }
  if(ok)rec(rest[0],rest[1],x==0?assigned|v:assigned,next);
 }
}
int main(){
 int h=0;
 for(int i=1;i<=207;i++){
  assert(scanf("%d%d",&choices[i],&safe[i])==2);
  assert(choices[i]>>safe[i]&1);
  if(i==192||i==204){assert(choices[i]==12);continue;}
  if(pc(choices[i])==1)continue;
  site[i]=M(1)<<h++;
  for(int c=0;c<5;c++)if(c!=safe[i]&&(choices[i]>>c&1)){
   assert(c==2||c==3);alt[c-2]|=site[i];
  }
 }
 assert(h==60);
 for(int x:Q){assert(site[x]&&choices[x]==6&&safe[x]==1);seven|=site[x];}
 for(int l:{2,3})for(int r:{2,3}){
  choices[192]=1<<l;choices[204]=1<<r;
  List e;
  bool ok=true;M avail[2]={alt[0],alt[1]};
  for(int x=1;x<=103;x++)for(int y=x+1;x+y<=207;y++){
   int z=x+y;
   for(int c=0;c<5;c++)if(choices[x]&choices[y]&choices[z]&(1<<c)){
    M u=site[x]|site[y]|site[z];if(!u){ok=false;continue;}
    assert(c==2||c==3);
    for(int i:{x,y,z})if(site[i])assert(safe[i]!=c);
    if(pc(u)==1)avail[c-2]&=~u;else e.emplace_back(u,c-2);
   }
  }
  sort(e.begin(),e.end());e.erase(unique(e.begin(),e.end()),e.end());
  if(ok)rec(avail[0],avail[1],0,e);
 }
 Count total=0,k=0;
 for(int i=0;i<128;i++){printf("%d %lld\n",i,freq[i]);total+=freq[i];k+=!!freq[i];}
 fprintf(stderr,"nodes=%lld leaves=%lld total=%lld projections=%lld allD=%lld\n",nodes,leaves,total,k,freq[0]);
 assert(total==7291238011864LL&&freq[0]==434593817406LL);
}
