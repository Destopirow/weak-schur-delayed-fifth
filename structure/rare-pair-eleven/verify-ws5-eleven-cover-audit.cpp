#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <functional>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>

constexpr int N=208,K=6561;
using Ints=std::vector<int>;
using Pairs=std::bitset<K>;
int greedy(const Ints& S){
  for(int u=1;u<=20;u++){
    std::bitset<N+1> bad;
    Ints chosen;
    for(int i=0;i<=N;i++){
      int a=u*i%(N+1);
      if(bad.test(a))continue;
      chosen.push_back(a);bad.set(a);
      for(int z:S){
        if(a>=z)bad.set(a-z);
        if(a+z<=N)bad.set(a+z);
      }
      if(chosen.size()==29){
        for(int t=0;t<29;t++)for(int s=t+1;s<29;s++){
          int d=std::abs(chosen[s]-chosen[t]);
          assert(d&&std::find(S.begin(),S.end(),d)==S.end());
        }
        return u;
      }
    }
  }
  return 0;
}
bool hits(int x,int d){return x>0&&x%d==0&&x/d<=9;}

struct Cover {
  bool miss16;
  Ints D;
  std::array<Ints,19> h;
  std::array<Ints,8> r;
  std::array<unsigned,N+1> tag{};
  std::array<bool,N+1> avail{};
  std::array<int,8> credit{};
  std::vector<int> cost;
  std::uint64_t visits=0;
  Ints S;
  Cover(bool m):miss16(m){
    for(int d=1;d<=19;d++)
      if(m?d!=16:(d!=11&&d!=13&&d!=17&&d!=19))D.push_back(d);
    std::set<unsigned> pat;
    for(int x=1;x<=N;x++)if(!(m&&hits(x,16))){
      avail[x]=true;
      if(m&&row(x)>0&&row(x)<8)r[row(x)].push_back(x);
      for(unsigned i=0;i<D.size();i++)if(hits(x,D[i])){
        h[i].push_back(x);tag[x]|=1u<<i;
      }
      pat.insert(tag[x]);
    }
    cost.resize(1u<<D.size(),99);cost[0]=0;
    for(unsigned J=1;J<cost.size();J++){
      unsigned bit=1u<<(31-__builtin_clz(J));
      for(unsigned a:pat)if(a&bit)cost[J]=std::min(cost[J],1+cost[J&~a]);
    }
  }
  static int row(int x){int a=x%16;return std::min(a,16-a);}
  static int weight(int x){int a=row(x);return x==a||x==16-a?2:1;}
  template<class F> void solve(int budget,F done){
    auto go=[&](auto&& self,unsigned J)->void{
      ++visits;
      int left=budget-int(S.size());
      if(cost[J]>left)return;
      const Ints* req=nullptr;
      int best=N+1;
      auto update=[&](const Ints& A){
        int count=0;
        for(int x:A)count+=avail[x];
        if(count<best){best=count;req=&A;}
      };
      for(unsigned j=0;j<D.size();j++)if((J>>j)&1)update(h[j]);
      if(miss16){
        auto j=std::find(D.begin(),D.end(),8)-D.begin();
        int need=(J>>j)&1;
        for(int u=1;u<=7;u++)if(credit[u]<2){++need;update(r[u]);}
        if(need>left)return;
      }
      if(!req){done(*this,left);return;}
      if(!left||!best)return;
      Ints reset;
      for(int x:*req)if(avail[x]){
        int r0=row(x),w=weight(x);
        if(miss16&&r0>=1&&r0<=7)credit[r0]+=w;
        avail[x]=false;reset.push_back(x);S.push_back(x);
        self(self,J&~tag[x]);
        S.pop_back();
        if(miss16&&r0>=1&&r0<=7)credit[r0]-=w;
      }
      for(int x:reset)avail[x]=true;
    };
    go(go,unsigned(cost.size()-1));
  }
};
int main(){
  Cover c(true);
  std::set<Ints> candidates;
  c.solve(10,[&](const Cover& c,int rem){
    assert(rem==0&&greedy(c.S)==1);
    Ints R=c.S;std::sort(R.begin(),R.end());assert(candidates.insert(R).second);
  });
  assert(candidates.size()==3016);
  std::cout<<"missing16 "<<c.visits<<" visits "<<candidates.size()<<" leaves\n";

  Cover other(false);
  std::set<Ints> bases;
  int c5=0,c6=0;
  other.solve(6,[&](const Cover& c,int rem){
    assert(rem==0||rem==1);
    auto put=[&](Ints R){std::sort(R.begin(),R.end());assert(bases.insert(R).second);};
    if(rem==0){put(c.S);++c6;}
    else{++c5;for(int x=1;x<=N;x++)if(c.avail[x]){Ints R=c.S;R.push_back(x);put(R);}}
  });
  assert(bases.size()==41450);
  std::cout<<"all-hit cover "<<other.visits<<" visits "<<c5<<" five "<<c6<<" six "<<bases.size()<<" bases\n";

  const std::array<int,4> P{11,13,17,19};
  std::array<std::array<int,4>,K> banks;
  for(int i=0;i<K;i++){
    int v=i;
    for(int j=0;j<4;j++){banks[i][j]=P[j]*(1+v%9);v/=9;}
  }
  struct Rule {std::bitset<N+1> okay;Pairs removes;};
  std::vector<Rule> rules;
  for(int q=2;q<=40;q++)for(int u=1;2*u<=q;u++)if(std::gcd(u,q)==1){
    Rule r;
    for(int x=1;x<=N;x++){
      int v=u*x%q;
      r.okay[x]=209*std::min(v,q-v)>28*q;
    }
    for(int i=0;i<K;i++)
      if(std::all_of(banks[i].begin(),banks[i].end(),[&](int t){return r.okay[t];}))r.removes.set(i);
    if(r.removes.any())rules.push_back(r);
  }
  std::array<int,21> count{};
  for(const Ints& a:bases){
    Pairs remaining;remaining.set();
    for(const Rule& r:rules)
      if(std::all_of(a.begin(),a.end(),[&](int x){return r.okay[x];})){
        remaining&=~r.removes;
        if(remaining.none())break;
      }
    if(remaining.none())continue;
    for(int i=0;i<K;i++)if(remaining[i]){
      Ints S=a;
      S.insert(S.end(),banks[i].begin(),banks[i].end());
      int u=greedy(S);
      assert(u);
      ++count[u];
    }
  }
  std::array<int,21> E{};E[1]=163371;E[2]=15;E[3]=13;E[4]=13;E[8]=1;
  assert(count==E);
  std::cout<<"modular rules "<<rules.size()<<" residual:";
  for(int i=1;i<=20;i++)if(count[i])std::cout<<' '<<i<<':'<<count[i];
  std::cout<<'\n';
}
