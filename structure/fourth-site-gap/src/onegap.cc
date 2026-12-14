// Exhaustive k-colour search with one arbitrary hole in [n].
// A solution with no hole is counted separately and signals that
// extending the census by plain no-hole branching would be incomplete.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <limits>
using B=__uint128_t;
using C=unsigned long long;
int n,k,mode,endat;
C seen,cap,tot[128][128];
B used[4],rev[4],forbid[4],U;
const B odd=~B(0)/3*2;
int first(B z){
 assert(z);return (C)z?__builtin_ctzll(C(z)):64+__builtin_ctzll(C(z>>64));
}
void put(int x,int c){
 forbid[c]|=(used[c]<<x)|(used[c]>>x)|(rev[c]>>(127-x));
 used[c]|=B(1)<<x;rev[c]|=B(1)<<(127-x);
}
void take(int x,int c,B b){
 used[c]^=B(1)<<x;rev[c]^=B(1)<<(127-x);forbid[c]=b;
}
void record(int m,int gap,int names){
 auto &z=tot[m][gap];assert(z<std::numeric_limits<C>::max());z++;
 if(z==1){
  int vals[128];printf("witness %d %d ",m,gap);
  for(int i=1;i<=m;i++){
   vals[i]=-1;for(int c=0;c<k;c++)if(used[c]>>i&1){assert(vals[i]==-1);vals[i]=c;}
   assert((vals[i]==-1)==(i==gap));
   putchar(vals[i]==-1?'-':'0'+vals[i]);
  }
  for(int i=1;i<=m;i++)for(int j=i+1;j+i<=m;j++)
   assert(vals[i]<0||vals[i]!=vals[j]||vals[i]!=vals[i+j]);
  puts("");fflush(stdout);
 }
 if(!gap||m>=endat)return;
 int x=m+1;
 for(int c=0;c<std::min(k,names+1);c++)if(!(forbid[c]>>x&1)){
  B b=forbid[c];put(x,c);record(x,gap,std::max(names,c+1));take(x,c,b);
 }
}
bool go(B free,int gap,int names){
 if(++seen>cap)return false;
 if(seen%1000000000==0){
  fprintf(stderr,"progress %llu %.3f\n",seen,(double)clock()/CLOCKS_PER_SEC);fflush(stderr);
 }
 B a=forbid[0],b=forbid[1],c=forbid[2],d=forbid[3];
 B ab=a&b,cd=c&d,dead=free&ab&cd;
 if(dead){
  if(gap||(dead&(dead-1))||(mode==2&&(dead&2)))return true;
  gap=first(dead);free^=dead;
 }
 if(!free){record(n,gap,names);return true;}
 B one=free&((ab&(c|d))|(cd&(a|b)));
 B two=free&(ab|cd|((a|b)&(c|d)));
 B pool=one?one:two?two:free;
 if(!one){
  B taken=U^free;
  int p=__builtin_popcountll(C(taken&odd))+__builtin_popcountll(C((taken&odd)>>64));
  int q=__builtin_popcountll(C(taken&~odd))+__builtin_popcountll(C((taken&~odd)>>64));
  if(2*p+1<q&&(free&odd))pool=two&odd?two&odd:free&odd;
  if(2*q+1<p&&(free&~odd))pool=two&~odd?two&~odd:free&~odd;
 }
 int x=first(pool);B bit=B(1)<<x;free^=bit;
 for(int i=0;i<std::min(k,names+1);i++)if(!(forbid[i]&bit)){
  B old=forbid[i];put(x,i);
  if(!go(free,gap,std::max(names,i+1)))return false;
  take(x,i,old);
 }
 return gap||(mode==2&&x==1)||go(free,x,names);
}
int main(int argc,char**argv){
 assert(argc==6);k=atoi(argv[1]);n=atoi(argv[2]);mode=atoi(argv[3]);
 cap=strtoull(argv[4],0,10);endat=atoi(argv[5]);
 assert(1<=k&&k<=4&&n>=1&&n<=endat&&endat<=127&&0<=mode&&mode<=2);
 U=((B(1)<<n)-1)<<1;
 for(int c=k;c<4;c++)forbid[c]=~B(0);
 if(mode==1)U^=2;
 bool complete=go(U,mode==1,0);
 printf("k=%d n=%d branch=%d complete=%d visits=%llu cpu=%.3f\n",k,n,mode,complete,seen,(double)clock()/CLOCKS_PER_SEC);
 if(!complete)return 2;
 for(int m=n;m<=endat;m++)for(int i=0;i<=n;i++)if(tot[m][i])printf("count %d %d %llu\n",m,i,tot[m][i]);
 assert(!tot[n][0]);return 0;
}
