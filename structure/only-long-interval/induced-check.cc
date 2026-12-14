// Independent checker: build the induced additive hypergraph first.
// Use colour-symmetry branching with domains obtained from pair incidences.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using M=__uint128_t;
using namespace std;
constexpr int Max=105;
M xblock[Max][Max],odd=0;
M bit(int i){return M(1)<<i;}
int count(M z){return __builtin_popcountll(uint64_t(z))+__builtin_popcountll(uint64_t(z>>64));}
int first(M z){assert(z);uint64_t q=z;return q?__builtin_ctzll(q):64+__builtin_ctzll(uint64_t(z>>64));}
struct State{array<M,4> set{}, bad{};M free;int used=0;};
uint64_t nodes=0,cap=0;
int go(const State& a){
 if(++nodes>cap)return -1;
 if(!a.free)return 1;
 const M f=a.free;const auto b=a.bad;
 const M c01=b[0]&b[1],c23=b[2]&b[3];
 if((c01&c23)&f)return 0;
 const M one=f&((c01&(b[2]|b[3]))|(c23&(b[0]|b[1])));
 const M two=f&(c01|c23|((b[0]|b[1])&(b[2]|b[3])));
 M p=one?one:two?two:f;
 if(!one){
   const M used=a.set[0]|a.set[1]|a.set[2]|a.set[3];
   // Do not let low-numbered even or odd sites lag far behind the other parity.
   int o=count(used&odd),e=count(used&~odd);
   if(2*o+1<e&&(f&odd)) p=two&odd?two&odd:f&odd;
   if(2*e+1<o&&(f&~odd)) p=two&~odd?two&~odd:f&~odd;
 }
 const int x=first(p);
 const M bx=bit(x);
 State w=a;w.free^=bx;
 const int k=min(4,a.used+1);
 for(int c=0;c<k;++c)if(!(b[c]&bx)){
   M ban=b[c];
   for(M y=a.set[c];y;y&=y-1) ban |= xblock[x][first(y)];
   w.set[c]=a.set[c]|bx;w.bad[c]=ban;w.used=max(a.used,c+1);
   int r=go(w);
   if(r!=0)return r;
   w.set[c]=a.set[c];w.bad[c]=b[c];
 }
 return 0;
}
int main(int argc,char** argv){
 assert(argc>=4);
 int n=atoi(argv[1]);cap=strtoull(argv[2],nullptr,10);
 assert(n>0&&n<Max);
 State init;init.free=0;
 for(int i=1;i<=n;++i){init.free|=bit(i);if(i%2)odd|=bit(i);}
 for(int i=3;i<argc;++i){int x=atoi(argv[i]);assert(x>=1&&x<=n&&(init.free&bit(x)));init.free^=bit(x);}
 unsigned edges=0;
 for(int x=1;x<=n;++x)if(init.free&bit(x))for(int y=x+1;x+y<=n;++y)if((init.free&bit(y))&&(init.free&bit(x+y))){
   const int z=x+y;
   xblock[x][y]|=bit(z);xblock[y][x]|=bit(z);
   xblock[x][z]|=bit(y);xblock[z][x]|=bit(y);
   xblock[y][z]|=bit(x);xblock[z][y]|=bit(x);
   ++edges;
 }
 int r=go(init);
 cout<<"n="<<n<<" edges="<<edges<<" excluded=";
 for(int i=3;i<argc;++i)cout<<argv[i]<<",";
 cout<<" result="<<r<<" nodes="<<nodes<<"\n";
 return r==0?0:2;
}
