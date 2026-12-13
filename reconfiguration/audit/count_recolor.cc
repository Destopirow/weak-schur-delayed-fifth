// Exact domain-count search, independent of the component discovery or SAT.
#include <array>
#include <iostream>
#include <algorithm>
#include <cstdint>
#include <vector>
#include <stdexcept>
#include <string>
using Count=__uint128_t; using Mask=std::uint64_t;
constexpr int K=62;
struct Edge{int s;std::array<int,3>x{},c{};};
using Dom=std::array<int,K>;
std::vector<Edge> original;
long long visits=0, splits=0;
int n;
int rank(int x){return __builtin_popcount(unsigned(x));}
int first(Mask x){return __builtin_ctzll(x);}
Count count(Dom d,Mask active,const std::vector<Edge>& E) {
 ++visits;
 std::vector<Edge> edges;
 bool change=true;
 while(change){
  change=false;
  edges.clear();
  for(auto e:E){
   bool impossible=false;
   Edge other{};
   for(int k=0;k<e.s;k++){
    const int i=e.x[k], c=e.c[k];
    if(!(d[i]&c)){impossible=true;break;}
    if(d[i]!=c){
     other.x[other.s]=i;other.c[other.s++]=c;
    }
   }
   if(impossible)continue;
   if(other.s==0)return 0;
   if(other.s==1){
    const int i=other.x[0],c=other.c[0];
    d[i]^=c;
    if(!d[i])return 0;
    change=true;
   }else edges.push_back(other);
  }
 }
 for(Mask q=active;q;q&=q-1)if(rank(d[first(q)])<=1)active&=~(Mask(1)<<first(q));
 if(!active)return 1;
 std::array<Mask,K> G{};
 std::array<int,K> weight{};
 for(auto &e:edges){
  Mask v=0;
  for(int k=0;k<e.s;k++)v|=Mask(1)<<e.x[k];
  for(int k=0;k<e.s;k++){
   G[e.x[k]]|=v;
   weight[e.x[k]]+=e.s==2?4:1;
  }
 }
 std::vector<Mask> comps;
 for(Mask q=active;q;){
  Mask C=0,todo=Mask(1)<<first(q);
  while(todo){
   int i=first(todo);
   todo&=todo-1;
   C|=Mask(1)<<i;
   todo|=G[i]&~C;
  }
  if(C&~active)throw std::runtime_error("active assumption violated");
  comps.push_back(C);
  q &= ~C;
 }
 if(comps.size()>1){
  ++splits;
  Count sol=1;
  for(auto C:comps){
   std::vector<Edge> sub;
   for(auto &e:edges)if(C&(Mask(1)<<e.x[0]))sub.push_back(e);
   Count f=count(d,C,sub);
   if(!f)return 0;
   sol*=f;
  }
  return sol;
 }
 if(!(active&(active-1)))return rank(d[first(active)]);
 int best=-1,var=-1;
 for(Mask q=active;q;q&=q-1){
  int i=first(q),score=weight[i]*6/rank(d[i]);
  if(score>best){best=score;var=i;}
 }
 Count sol=0;
 int D=d[var];
 for(int opts=D;opts;opts&=opts-1){
  d[var]=opts&-opts;
  sol+=count(d,active,edges);
 }
 return sol;
}
std::string dec(Count a){
 if(!a)return "0";
 std::string s;
 for(;a;a/=10)s.push_back('0'+unsigned(a%10));
 std::reverse(s.begin(),s.end());return s;
}
int main(){
 int m;
 if(!(std::cin>>n>>m)||n<=0||n>K||m<0)return 2;
 Dom d{};
 for(int i=0;i<n;i++)if(!(std::cin>>d[i])||d[i]<=0||d[i]>=32)return 2;
 for(int j=0;j<m;j++){
  Edge e;
  if(!(std::cin>>e.s)||e.s<1||e.s>3)return 2;
  for(int k=0;k<e.s;k++){
   if(!(std::cin>>e.x[k]>>e.c[k])||e.x[k]<0||e.x[k]>=n||e.c[k]<0||e.c[k]>4)return 2;
   e.c[k]=1<<e.c[k];
  }
  original.push_back(e);
 }
 auto v=count(d,(Mask(1)<<n)-1,original);
 std::cout<<dec(v)<<" nodes="<<visits<<" splits="<<splits<<'\n';
}
