#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
#include <fstream>
#include <algorithm>
#include <cstdint>
using namespace std;
using bits=__uint128_t;
array<int,5> latest{1,3,9,24,67};
bits ban[5]{},obs[5]{},rev[5]{},evenMask;
int M,L,budget;
vector<array<bits,5>> previously_excluded;
string s;
bits bit(int i){assert(0<=i&&i<128); return bits(1)<<i;}
int low(bits x){assert(x); uint64_t a=x; return a?__builtin_ctzll(a):64+__builtin_ctzll(uint64_t(x>>64));}
bool support(){
  bits earlier=0;
  int g=-1;
  for(int c=0;c<5;c++){
    const bits allowed=evenMask&~ban[c];
    const bits options=allowed&~(bit(g+1)-1);
    if(!options)return false;
    g=low(options);
    if(g>=latest[c] || (earlier&(bit(g)-1))!=bit(g)-1)return false;
    earlier |= allowed;
  }
  return earlier==evenMask;
}
void visit(int i,int nr,int prev,int width){
  if(i==M){
    if(nr!=budget)return;
    for(const auto &m:previously_excluded)
      if((m[0]&ban[0])==m[0]&&(m[1]&ban[1])==m[1]&&(m[2]&ban[2])==m[2]&&(m[3]&ban[3])==m[3]&&(m[4]&ban[4])==m[4])return;
    cout<<s<<" ";
    for(int k=0;k<L;k++){
      int m=0;
      for(int c=0;c<5;c++) if(!(ban[c]&bit(k)))m|=1<<c;
      cout<<"0123456789abcdefghijklmnopqrstuv"[m];
    }
    cout<<"\n";
    return;
  }
  assert(int(s.size())==i);
  const int left=M-i;
  if(nr==budget && left>latest[prev]-width)return;
  constexpr int endcap[8]={0,34,67,67,76,79,82,86};
  if(i && i>endcap[nr])return;
  for(int c=0;c<5;c++){
    const bool same=c==prev;
    if((same&&width>=latest[c])||(!same&&nr>=budget)||i+1>endcap[nr+!same])continue;
    if(nr+!same==7 && M-i+(same?width:0)>latest[c])continue;
    bits old=ban[c];
    if(obs[c]){assert(i>=1);ban[c]|=(obs[c]<<i)|(rev[c]>>(127-i+1));}
    if(support()){
      obs[c]|=bit(i);rev[c]|=bit(127-i);
      s.push_back(char('0'+c));
      visit(i+1,nr+!same,c,same?width+1:1);
      s.pop_back();obs[c]^=bit(i);rev[c]^=bit(127-i);
    }
    ban[c]=old;
  }
}
int main(int argc,char**argv){
 if(argc!=5)return 2;
 int N=stoi(argv[1]);budget=7;assert(N==170 || N==171);
 for(int z=2;z<5;++z){
   ifstream f(argv[z]);assert(f);string hex;
   while(f>>hex){
     array<bits,5>A{};int pos=0;
     for(auto i=hex.rbegin();i!=hex.rend();++i){
       int v=*i>='a'?*i-'a'+10:*i-'0';assert(0<=v&&v<=15);
       for(int k=0;k<4;k++,pos++)if(v>>k&1){assert(pos<5*(N/2));A[pos%5]|=bit(pos/5);}
     }
     previously_excluded.push_back(A);
   }
 }
 assert(previously_excluded.size()==205+589+17);
 L=N/2;M=N-L;evenMask=bit(L)-1; visit(0,0,-1,0);
}
