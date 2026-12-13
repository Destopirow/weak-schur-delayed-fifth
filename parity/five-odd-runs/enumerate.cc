#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <algorithm>
#include <cstdint>
using namespace std;
using bits=__uint128_t;
array<int,5> latest{1,3,9,24,67};
bits ban[5]{},obs[5]{},rev[5]{},evenMask;
int M,L;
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
  if(nr==5 && left>latest[prev]-width)return;
  for(int c=0;c<5;c++){
    const bool same=c==prev;
    if((same&&width>=latest[c])||(!same&&nr>=5))continue;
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
 if(argc!=2)return 2;
 int N=stoi(argv[1]);assert(N==158||N==159);
 L=N/2;M=N-L;
 evenMask=bit(L)-1;
 visit(0,0,-1,0);
}
