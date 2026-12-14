// All weak 4-words on [n] with at most h deletions, no deletion before p.
// Choosing a fifth temporary label denotes a deleted site; there are
// deliberately no constraints between the deleted sites. GNU C++17.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <ctime>
using namespace std;
using U=__uint128_t;using L=unsigned long long;
L limit,ticks;
int n,p,h;
U F,E,A[4],R[4],B[4];
inline int pc(U x){return __builtin_popcountll(L(x))+__builtin_popcountll(L(x>>64));}
inline int first(U x){assert(x);return L(x)?__builtin_ctzll(L(x)):64+__builtin_ctzll(L(x>>64));}
void witness(U omit){
 assert(pc(omit)<=h&&!(omit&~E));
 printf("witness ");
 for(int x=1;x<=n;x++){
    int v=0;
    for(int k=0;k<4;k++){
      if((A[k]>>x)&1){v++;putchar('0'+k);}
      for(int y=x+1;x+y<=n;y++)
       assert(!((A[k]>>x)&(A[k]>>y)&(A[k]>>(x+y))&1));
    }
    if((omit>>x)&1){v++;putchar('-');}
    assert(v==1);
 }
 puts("");
}
int solve(U open,U omit,int rem,int names){
 if(++ticks>limit)return -1;
 U a=B[0],b=B[1],c=B[2],d=B[3],ab=a&b,cd=c&d;
 U dead=open&ab&cd;
 if(dead){
    if(!rem||(dead&~E)||pc(dead)>rem)return 0;
    open^=dead;omit|=dead;rem-=pc(dead);
 }
 if(!open){witness(omit);return 1;}
 U one=open&((ab&(c|d))|(cd&(a|b)));
 U pool=one;
 if(rem&&(pool&~E))pool&=~E;
 if(!pool){
    constexpr U odd=~U(0)/3*2;
    U used=F&~open&~omit;
    int x=pc(used&odd),y=pc(used&~odd);
    U choose=open;
    if(x*2+1<y&&(open&odd))choose&=odd;
    if(y*2+1<x&&(open&~odd))choose&=~odd;
    U two=choose&(ab|cd|((a|b)&(c|d)));
    pool=two?two:choose;
    if(rem&&(pool&~E))pool&=~E;
 }
 int x=first(pool);U bit=U(1)<<x,t=U(1)<<(127-x);
 for(int j=0;j<min(4,names+1);j++)if(!(B[j]&bit)){
    U old=B[j];B[j]|=(A[j]<<x)|(A[j]>>x)|(R[j]>>(127-x));
    A[j]|=bit;R[j]|=t;
    int z=solve(open^bit,omit,rem,max(names,j+1));
    A[j]^=bit;R[j]^=t;B[j]=old;
    if(z)return z;
 }
 if(rem&&(E&bit))return solve(open^bit,omit|bit,rem-1,names);
 return 0;
}
int main(int argc,char**argv){
 assert(argc==5);n=atoi(argv[1]);p=atoi(argv[2]);h=atoi(argv[3]);limit=strtoull(argv[4],0,10);
 assert(1<=p&&p<=n&&n<=127&&0<=h&&h<=n);
 F=((U(1)<<n)-1)<<1;E=F&(~U(0)<<p);
 int z=solve(F,0,h,0);
 printf("n %d first %d holes %d result %d ticks %llu cpu %.4f\n",n,p,h,z,ticks,double(clock())/CLOCKS_PER_SEC);
 return z==-1?2:0;
}
