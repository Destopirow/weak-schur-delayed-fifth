// Unbounded three-colour, no E, one residual singleton and one ray.
// Exact rational enumeration. No SAT solver. Print survivors for replay.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <set>
#include <numeric>
#include <ctime>
using namespace std;
using L=long long;using I=__int128;
L nrows,scales,sieved,calls,closed,bad;
int k,row,Q[10];L u0,v0;
I M;int countX;I V[32];int flags[32];int freeL;
int findx(I x){for(int i=0;i<countX;i++)if(V[i]==x)return i;return -1;}
bool mark(I x,int b){
 int i=findx(x);
 if(i<0){if(countX==30)return false;i=countX++;V[i]=x;flags[i]=0;}
 if(flags[i]&b)return false;
 flags[i]|=b;return true;
}
void remove(I x,int b,int prev){
 int i=findx(x);assert(i>=0&&(flags[i]&b));flags[i]^=b;
 if(i==prev){assert(i==countX-1&&!flags[i]);countX--;}
}
struct Tri{int a,b,c;};
bool ramsey(){
 I Y[30];copy(V,V+30,Y);sort(Y,Y+30);
 Tri A[435];int n=0,d[30]={};
 for(int i=0;i<30;i++)for(int j=i+1;j<30;j++){
  I z=2*Y[j]-Y[i];int k=lower_bound(Y+j+1,Y+30,z)-Y;
  if(k==30||Y[k]!=z)continue;
  A[n++]={i,j,k};d[i]++;d[j]++;d[k]++;
 }
 for(int it=0;it<13&&n;it++){
  int q=max_element(d,d+30)-d,l=0;
  for(int j=0;j<n;j++){
   auto t=A[j];if(t.a==q||t.b==q||t.c==q){d[t.a]--;d[t.b]--;d[t.c]--;}else A[l++]=t;
  }
  n=l;
 }
 return n==0;
}
string i2s(I x){if(x<10)return to_string((int)x);return i2s(x/10)+char('0'+x%10);}
void record(){
 assert(countX==30);closed++;
 if(ramsey())return;
 bad++; cout<<row<<" "<<u0<<" "<<v0;
 for(int j=0;j<30;j++)cout<<" "<<i2s(V[j]);cout<<"\n";
}
void visit(){
 calls++;
 int best=100,bi=-1,side=-1;I x1=-1,x2=-1;
 for(int i=0;i<countX;i++)if(flags[i]!=3){
  int b=flags[i]^3;assert(b==1||b==2);
  I x=V[i],d=b==1?x:M-x;
  assert(d>0);
  I f=2*d<=M?(b==1?2*d:M-2*d):-1,g=d%2==0?(b==1?d/2:M-d/2):-1;
  int opts=(b==1&&freeL);
  for(I*z:{&f,&g})if(*z>=0){
   int j=findx(*z);
   if(j>=0?(flags[j]&b)!=0:countX==30)*z=-1;else opts++;
  }
  if(!opts)return;
  if(opts<best){bi=i;side=b;best=opts;x1=f;x2=g;}
 }
 if(bi<0){
  if(freeL)return;
  if(countX==30)record();
  if(countX==28&&findx(M/3)<0&&findx(2*M/3)<0){
   V[countX++]=M/3;V[countX++]=2*M/3;record();countX=28;
  }
  return;
 }
 flags[bi]|=side;
 for(I t:{x1,x2})if(t>=0){
  int n=countX;
  bool z=mark(t,side);assert(z);visit();remove(t,side,n);
 }
 if(side==1&&freeL){freeL=0;visit();freeL=1;}
 flags[bi]^=side;
}
void scale(L u,L v){
 scales++;
 I c=I(3)<<30;M=c*v;u0=u;v0=v;countX=0;freeL=1;
 if(!mark(0,1)||!mark(M,2))abort();
 for(int i=0;i<k;i++)if(!mark(M-c*u*Q[i],2))return;
 sieved++;visit();
}
L A(int a){return (1LL<<(a+1))/3;}
void work(){
 set<pair<L,L>> D;
 D.emplace(1,Q[k-1]);
 int maxlen=(57-k)/(k-1);
 for(int i=0;i<k;i++)for(int j=0;j<i;j++)
  for(int a=0;a<=maxlen;a++)for(int b=0;a+b<=maxlen;b++)if((a+b)%2){
   L u=A(a)-A(b),v=(L(Q[i])<<a)-(L(Q[j])<<b);
   if(v<0){u=-u;v=-v;}
   if(u<=0||u*Q[k-1]>=v)continue;
   L g=gcd(u,v);D.emplace(u/g,v/g);
  }
 for(auto [u,v]:D)scale(u,v);
}
void stats(){
 cerr<<row<<" rows="<<nrows<<" scales="<<scales<<" sieved="<<sieved<<" visits="<<calls<<" closed="<<closed<<" bad="<<bad<<" sec="<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
#ifndef SHARED
int main(int argc,char**argv){
 int first=argc>1?atoi(argv[1]):0,last=argc>2?atoi(argv[2]):1900;
 for(row=0;cin>>k;row++){
  assert(k==5||k==7||k==9);
  for(int i=0;i<k;i++){cin>>Q[i];assert(cin&&Q[i]>0&&Q[i]<=10000&&(!i||Q[i]>Q[i-1]));}
  if(row<first||row>=last)continue;
  nrows++;work();if(nrows%20==0)stats();
 }
 stats();
}

#endif
