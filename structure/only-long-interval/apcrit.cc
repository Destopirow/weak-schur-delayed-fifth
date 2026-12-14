#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <ctime>
using namespace std;
using W=__uint128_t;
using L=unsigned long long;
W A[4],B[4],R[4],universe;L ticks,cap;
inline int first(W z){assert(z);return L(z)?__builtin_ctzll(L(z)):64+__builtin_ctzll(L(z>>64));}
inline int pc(W z){return __builtin_popcountll(L(z))+__builtin_popcountll(L(z>>64));}
int solve(W open,int seen){
   if(++ticks>cap)return -1;
   W a=B[0],b=B[1],c=B[2],d=B[3],ab=a&b,cd=c&d;
   if((ab&cd&open)!=0)return 0;
   if(!open){
      for(int x=1;x<=127;x++)if(universe>>x&1)
        for(int y=x+1;x+y<=127;y++)
          for(int c=0;c<4;c++)assert(!((A[c]>>x)&(A[c]>>y)&(A[c]>>(x+y))&1));
      printf("WITNESS ");
      for(int x=1;x<=127;x++){
        if(!(universe>>x&1))putchar('-');
        for(int c=0;c<4;c++)if(A[c]>>x&1)putchar('0'+c);
      }puts("");return 1;
   }
   W unit=((ab&(c|d))|(cd&(a|b)))&open;
   W pool=unit;
   if(!pool){
      constexpr W odds=~W(0)/3*2;
      int r=pc((universe^open)&odds),s=pc((universe^open)&~odds);
      W choose=open;
      if(r*2+1<s && (open&odds))choose&=odds;
      if(s*2+1<r && (open&~odds))choose&=~odds;
      W two=(ab|cd|((a|b)&(c|d)))&choose;
      pool=two?two:choose;
   }
   int x=first(pool);
   W m=W(1)<<x,j=W(1)<<(127-x);
   for(int i=0;i<min(4,seen+1);i++)if(!(B[i]&m)){
      W prev=B[i];
      B[i]|=A[i]<<x | A[i]>>x | R[i]>>(127-x);
      A[i]|=m;R[i]|=j;
      int t=solve(open^m,max(seen,i+1));
      A[i]^=m;R[i]^=j;B[i]=prev;
      if(t)return t;
   }
   return 0;
}
int main(int argc,char**argv){
 assert(argc>=3);int n=atoi(argv[1]);cap=strtoull(argv[2],0,10);
 assert(n>=1&&n<=127);
 universe=((W(1)<<n)-1)<<1;
 for(int i=3;i<argc;i++){
    int x=atoi(argv[i]);assert(1<=x&&x<=n);
    universe&=~(W(1)<<x);
 }
 int result=solve(universe,0);
 printf("n=%d size=%d result=%d ticks=%llu cpu=%.3f\n",n,pc(universe),result,ticks,(double)clock()/CLOCKS_PER_SEC);
}
