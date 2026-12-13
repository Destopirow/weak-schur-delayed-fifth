#include <array>
#include <cassert>
#include <iostream>
#include <cstdint>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
using U=uint64_t;
std::array<U,4> E[63];
int N;std::string s;
long long nodes,leaves;
void solve(std::array<U,4> a,U free){
   ++nodes;
   if((a[0]|a[1]|a[2]|a[3])!=free)return;
   if(!free){++leaves;std::cout<<s<<'\n';return;}
   int p=-1,n=5,deg=-1;
   for(U q=free;q;q&=q-1){
      int i=__builtin_ctzll(q), c=0, m=0;
      for(int k=0;k<4;k++)if(a[k]>>i&1){c++;m+=__builtin_popcountll(E[i][k]&a[k]);}
      if(c<n|| (c==n&&m>=deg)){p=i;n=c;deg=m;}
   }
   assert(p>=0);
   for(int k=0;k<4;k++)if(a[k]>>p&1){
      auto b=a;
      for(auto& x:b)x&=~(U(1)<<p);
      b[k]&=~E[p][k];
      s[p]=char('0'+k);
      solve(b,free^(U(1)<<p));
   }
}
int main(int argc,char**argv){
 if(argc!=2)return 2; N=stoi(argv[1]);assert(N==60||N==61);
 unsigned palette[67]{},layers=0;
 string w;while(cin>>w){
   assert(w.size()==66);
   for(int i=1;i<=66;i++){int c=w[i-1]-'0';assert(0<=c&&c<4);palette[i]|=1U<<c;}
   ++layers;
 }
 assert(layers==29931);
 for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
    const unsigned fixed=palette[j-i];
    if(__builtin_popcount(fixed)==1){int c=__builtin_ctz(fixed);E[i][c]|=U(1)<<j;E[j][c]|=U(1)<<i;}
 }
 U domain=(U(1)<<N)-1;s.resize(N);
 solve({domain,domain,domain,domain},domain);
 cerr<<"gap length "<<N<<" nodes "<<nodes<<" words "<<leaves<<endl;
}
