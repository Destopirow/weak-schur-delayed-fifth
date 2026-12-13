// Independence polynomial by cached vertex deletion, independent of the
// source count's branch accumulators. Edges are generated from even labels.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using M=__uint128_t;
using U=uint64_t;
using P=std::vector<U>;
constexpr int N=67;
std::array<M,N> graph;
std::map<M,P> memory;
const M all=(M(1)<<N)-1;
int first(M s){assert(s);return U(s)?__builtin_ctzll(U(s)):64+__builtin_ctzll(U(s>>64));}
int size(M s){return __builtin_popcountll(U(s))+__builtin_popcountll(U(s>>64));}
M bit(int x){assert(0<=x&&x<N);return M(1)<<x;}
void edge(int i,int j){assert(i!=j);graph[i]|=bit(j);graph[j]|=bit(i);}
P multiply(const P& p,const P& q){
 P r(p.size()+q.size()-1);
 for(size_t i=0;i<p.size();++i)for(size_t j=0;j<q.size();++j){
  M v=M(p[i])*q[j]+r[i+j];assert(v==U(v));r[i+j]=U(v);
 }
 return r;
}
P solve(M s){
 if(!s)return {1};
 if(size(s)==1)return {1,1};
 auto pos=memory.find(s);
 if(pos!=memory.end())return pos->second;
 M comp=bit(first(s)), frontier=comp;
 while(frontier){
  int i=first(frontier);frontier^=bit(i);
  M add=(s&graph[i])&~comp;comp|=add;frontier|=add;
 }
 P r;
 if(comp!=s){
  r=multiply(solve(comp),solve(s^comp));
 }else{
  int p=-1,deg=-1;
  for(M q=s;q;q^=bit(first(q))){
   int i=first(q),d=size(graph[i]&s);
   if(d>=deg){deg=d;p=i;}
  }
  M a=s^bit(p);
  P no=solve(a),yes=solve(a&~graph[p]);
  no.resize(std::max(no.size(),yes.size()+1));
  for(size_t j=0;j<yes.size();++j){
   M v=M(no[j+1])+yes[j];assert(v==U(v));no[j+1]=U(v);
  }
  r=std::move(no);
 }
 memory.emplace(s,r);return r;
}
int main(){
 std::string palette;int multiplicity,k=0;
 while(std::cin>>palette>>multiplicity){
  assert(palette.size()==66&&multiplicity>0);
  memory.clear();graph.fill(0);
  for(int b=1;b<=66;++b)if(palette[b-1]=='1'){
   for(int i=0;i+b<N;++i)edge(i,i+b); // difference = b
   for(int i=0;i<b-1-i;++i)edge(i,b-1-i); // zero-based i+j = b-1
  }
  P p=solve(all);
  assert(p[0]==1&&p[1]==67&&p.back()>0);
  std::cout<<palette<<" "<<multiplicity;
  for(size_t i=1;i<p.size();++i)std::cout<<" "<<p[i];
  std::cout<<"\n";
  if(++k%500==0)std::cerr<<k<<" masks\n";
 }
 assert(k==3029);
}
