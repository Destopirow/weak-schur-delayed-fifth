#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <vector>
struct Track {
  std::array<std::uint32_t,3> bits{};
  int hole=-1;
};
using Row=std::vector<int>;
int countD=0;
template<class F> void Words(int m,F visit) {
  std::string w;
  auto dfs=[&](auto&& self,int used)->void{
    if(int(w.size())==m){visit(w);return;}
    const int t=int(w.size())+1;
    for(int c=0;c<3&&c<=used;c++){
      bool valid=true;
      for(int i=1;i<t-i;i++)
        if(w[i-1]=='0'+c&&w[t-i-1]=='0'+c){valid=false;break;}
      if(!valid)continue;
      w.push_back(char('0'+c));
      self(self,used+(c==used));
      w.pop_back();
    }
  };
  dfs(dfs,0);
}
template<class F> void Search(const std::string& w,int n,int maxhole,int lo,int hi,F visit){
  const int m=w.size();
  const unsigned top=1u<<(m-1),keep=2*top-1;
  std::array<unsigned,3> mask{};
  for(int d=1;d<=m;d++)mask[w[d-1]-'0']|=1u<<(m-d);
  Track path;
  auto go=[&](auto&& self,int i,std::array<unsigned,3> f,int b)->void{
    if(i==n){visit(path,b);return;}
    std::array<unsigned,3> g;
    for(int c=0;c<3;c++)g[c]=(f[c]<<1)&keep;
    for(int c=0;c<3;c++)if(!(f[c]&top)){
      auto p=g;p[c]|=mask[c];
      if(i<32)path.bits[c]|=1u<<i;
      self(self,i+1,p,b);
      if(i<32)path.bits[c]^=1u<<i;
    }
    if(b<maxhole&&i>=lo&&i<=hi){
      int old=path.hole;path.hole=i;self(self,i+1,g,b+1);path.hole=old;
    }
  };
  go(go,0,{},0);
}
Row physical(int d,int r){
  Row R;
  for(int x=1;x<=208;x++){
    if(x%d==r)R.push_back(x);
    else if((d-x%d)%d==r)R.push_back(-x);
  }
  std::sort(R.begin(),R.end());return R;
}
struct Pair {
  int d;
  Row R,S;
  std::vector<int> target;
  std::uint64_t pass=0;
};
int main(){
  const std::array<int,19> demands{14,13,13,13,13,12,12,10,12,11,10,10,12,12,13,7,8,8,9};
  std::uint64_t paths=0;
  for(int d=1;d<=19;d++){
    std::array<int,209> seen{};
    auto site=[&](int p){assert(p>=1&&p<=208&&++seen[p]==1);};
    for(int i=1;i<=9;i++)site(i*d);
    std::vector<Row> rows(1);
    for(int x=10*d;x<=208;x+=d)rows[0].push_back(x);
    for(int r=1;r<=d/2;r++)rows.push_back(physical(d,r));
    int sum=0;
    for(const auto& R:rows){
      if(R.size()>=22)sum+=R.size()/14;
      for(int i=0;i<int(R.size());i++){
        int x=std::abs(R[i]);site(x);
        for(int j=i+1;j<int(R.size())&&j-i<=9;j++){
          int y=std::abs(R[j]),z=(j-i)*d;
          assert(x!=y&&x!=z&&y!=z);
          assert(x+y==z||std::abs(x-y)==z);++paths;
        }
      }
    }
    for(int i=1;i<=208;i++)assert(seen[i]==1);
    assert(sum==demands[d-1]);
  }

  std::set<std::vector<int>> keys;
  std::vector<Pair> pairs;
  for(int d=17;d<=19;d++)for(int r=1;r<d/2.0;r++){
    int s=std::min(2*r,d-2*r);
    if(s==r||2*s==d)continue;
    const Row R=physical(d,r),S=physical(d,s);
    std::vector<int> key{int(R.size()),int(S.size())},target;
    for(int a:R)for(int b:R){
      const auto v=std::find_if(S.begin(),S.end(),[&](int x){return std::abs(x)==std::abs(a+b);});
      target.push_back(v==S.end()?-1:int(v-S.begin()));
    }
    key.insert(key.end(),target.begin(),target.end());
    if(keys.insert(key).second)pairs.push_back({d,R,S,target,0});
    else assert(d!=19||R.size()==22);
  }

  std::uint64_t nw=0,nw14=0,n27=0;
  std::array<std::uint64_t,4> words{};
  Words(9,[&](const std::string& w){
    ++nw;
    Search(w,22,0,0,21,[](Track,int){assert(false);});
    Search(w,41,2,14,26,[](Track,int){assert(false);});
    Search(w,27,1,0,26,[&](Track a,int b){assert(b==1&&a.hole==13);++n27;});
    std::array<std::vector<Track>,4> by;
    for(int l=22;l<=25;l++)Search(w,l,1,0,l-1,[&](Track a,int b){
      assert(b==1);
      if(l>=24)assert(a.hole>=l-14 && a.hole<=13);
      by[l-22].push_back(a);++words[l-22];
    });
    for(auto& P:pairs){
      int L=P.R.size(),G=P.S.size();
      for(const auto& a:by[L-22]){
        std::array<std::uint32_t,3> forbid{};
        for(int c=0;c<3;c++){
          for(int i=0;i<L;i++)if((a.bits[c]>>i)&1)
            for(int j=i+1;j<L;j++)if((a.bits[c]>>j)&1){
              int k=P.target[i*L+j];
              if(k!=-1)forbid[c]|=1u<<k;
            }
        }
        for(const auto& b:by[G-22]){
          if((b.bits[0]&forbid[0])||(b.bits[1]&forbid[1])||(b.bits[2]&forbid[2]))continue;
          int x=std::abs(P.R[a.hole]),y=std::abs(P.S[b.hole]);
          assert(y==2*x);
          if(P.d==19)assert(y<=56&&b.hole>=8&&b.hole<=13);
          ++P.pass;
        }
      }
    }
  });
  Words(14,[&](const std::string& w){++nw14;Search(w,20,1,0,19,[](Track,int){assert(false);});});
  std::array<std::uint64_t,11> E{11564,8715,9589,630,87382,15300,15300,21527,13594,63777,63777};
  assert(nw==525&&nw14==2856&&n27==27&&pairs.size()==E.size());
  for(unsigned i=0;i<pairs.size();i++){assert(pairs[i].pass==E[i]);std::cout<<' '<<pairs[i].pass;}
  std::cout<<"\nphysical pairs "<<paths<<" normalized words "<<nw<<' '<<nw14<<" L27 "<<n27;
  for(auto w:words)std::cout<<' '<<w;
  std::cout<<'\n';
}
