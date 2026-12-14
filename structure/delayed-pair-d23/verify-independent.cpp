#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

constexpr int X=208;
using Bits=std::bitset<X+1>;
const std::array<int,9> kernel{24,27,30,51,54,78,81,105,132};
const std::array<int,9> zero{54,23,15,9,7,5,4,2,0};
const std::array<int,9> bounds{54,49,52,46,47,45,43,41,36};
int demand(int l) {
  const std::array<int,9> cap{17,19,21,22,23,25,28,31,43};
  for(int b=0;b<=8;b++)if(l<=cap[b])return b;
  return std::max(9,(8*l-136+26)/27);
}
struct Triple {int i,j,k;};
void check_kernel(){
  const std::array<int,9> a{1,1,1,2,2,3,3,4,5},b{-1,0,1,-1,0,-1,0,-1,-1};
  std::vector<Triple> E;
  for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int k=j+1;k<9;k++)
    if(kernel[i]+kernel[j]==kernel[k]){
      assert(a[i]+a[j]==a[k]&&b[i]+b[j]==b[k]);
      E.push_back({i,j,k});
    }
  assert(E.size()==12);
  for(int c=0;c<512;c++){
    bool hit=false;
    for(const auto &e:E)if(((c>>e.i)&1)==((c>>e.j)&1)&&((c>>e.j)&1)==((c>>e.k)&1)){hit=true;break;}
    assert(hit);
  }
}
std::vector<std::string> get_words(){
  std::vector<std::string> words;
  std::string w;
  auto go=[&](auto&& self,int m)->void{
    if(w.size()==23){words.push_back(w);return;}
    int p=int(w.size())+1;
    for(int c=0;c<3&&c<=m;c++){
      bool ok=true;
      for(int j=1;j<p-j;j++)if(w[j-1]=='0'+c&&w[p-j-1]=='0'+c){ok=false;break;}
      if(ok){w.push_back(char('0'+c));self(self,m+(c==m));w.pop_back();}
    }
  };
  go(go,0);
  assert(words==std::vector<std::string>({"00101110220222202212101","00101110220222220212101","00101110220222222212101"}));
  for(const auto& w1:words){
    for(int t=24;t<=30;t++){
      int banned=0;
      for(int i=1;i<t-i;i++)if(t-i<=23&&w1[i-1]==w1[t-i-1])banned|=1<<(w1[i-1]-'0');
      assert((banned&6)==6);
      if(t==24||t==26||t==30)assert(banned==7);
    }
    const std::array<int,4> other{25,27,28,29};
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=j+1;k<4;k++)
      assert(w1[other[j]-other[i]-1]=='0'||w1[other[k]-other[i]-1]=='0'||w1[other[k]-other[j]-1]=='0');
  }
  assert(demand(178)==48);
  return words;
}
struct Stats {std::uint64_t n=0;int deep=0;};
Stats exclude(const std::string& w,int n,int budget){
  Stats stats;
  Bits km;for(int p:kernel)km.set(p);
  std::array<Bits,3> used{},barred{};
  for(int t=1;t<=23;t++){
    const int c=w[t-1]-'0';
    assert(!barred[c].test(t));
    barred[c]|=used[c]<<t;
    used[c].set(t);
  }
  auto visit=[&](auto&& self,int t,int h,const std::array<Bits,3>& ban,Bits holes)->void{
    ++stats.n;stats.deep=std::max(stats.deep,t-1);
    const Bits mandatory=ban[0]&ban[1]&ban[2];
    // Evaluate every possible disjoint-suffix cut, not just cuts at new holes.
    int x=h;
    for(int cut=t-1;cut<=n;cut++){
      if(cut>=t&&mandatory.test(cut))++x;
      if(x+demand(n-cut)>budget)return;
    }
    if(n==208&&((mandatory|holes)&km)==km)return;
    if(t>n){std::cerr<<"incomplete certificate "<<w<<" n="<<n<<'\n';std::exit(1);}
    for(int c=0;c<3;c++)if(!ban[c].test(t)){
      auto next=ban;
      next[c]|=used[c]<<t;
      used[c].set(t);
      self(self,t+1,h,next,holes);
      used[c].reset(t);
    }
    holes.set(t);
    self(self,t+1,h+1,ban,holes);
  };
  visit(visit,24,0,barred,Bits{});
  return stats;
}
int main(){
  check_kernel();
  const auto W=get_words();
  std::uint64_t pairs=0;
  for(int d=1;d<=9;d++){
    // Group physical sites by residue pair. The non-self-opposite row order
    // is recovered from the unique representative x or -x congruent to r.
    std::array<int,X+1> seen{};
    auto checkSite=[&](int x){assert(1<=x&&x<=X&&++seen[x]==1);};
    for(int x=d;x<=X;x+=d)checkSite(x);
    int total=zero[d-1],n=X/d;
    const std::array<std::vector<int>,9> lengths{{{}, {104}, {139}, {104,52}, {83,84}, {69,70,35}, {59,60,60}, {52,52,52,26}, {47,46,46,46}}};
    std::cout<<"d="<<d<<" N="<<n<<" rows";
    for(int r=1;r<=d/2;r++){
      std::vector<int> signed_sites;
      for(int x=1;x<=X;x++){
        if(x%d==r)signed_sites.push_back(x);
        else if((d-x%d)%d==r)signed_sites.push_back(-x);
      }
      std::sort(signed_sites.begin(),signed_sites.end());
      int len=int(signed_sites.size());
      assert(len==lengths[d-1][r-1]);
      total+=demand(len);
      for(int i=0;i<len;i++){
        int u=std::abs(signed_sites[i]);checkSite(u);
        for(int j=i+1;j<len&&j-i<=23;j++){
          int v=std::abs(signed_sites[j]), a=d*(j-i);
          assert(u!=v&&u!=a&&v!=a);
          assert(u+v==a||std::abs(u-v)==a);
          assert(u+v==a?u+v<=X:std::max(u,v)<=X);
          ++pairs;
        }
      }
      std::cout<<' '<<len;
    }
    for(int x=1;x<=X;x++)assert(seen[x]==1);
    assert(total==bounds[d-1]);
    std::cout<<" total="<<total<<" raw passes";
    if(zero[d-1])for(const auto& w:W){
      const auto s=exclude(w,n,zero[d-1]-1);
      std::cout<<' '<<s.n<<':'<<s.deep;
    }
    std::cout<<std::endl;
  }
  std::cout<<"physical pairs="<<pairs<<'\n';
}
