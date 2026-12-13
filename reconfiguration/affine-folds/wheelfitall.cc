// Exact finite computation for the antipodal palettes.
// The palette 31 (all colours) is used on the zero residue.
// Up to two unrestricted sites: first prove the claim without any
// exceptional site, keeping a (not necessarily minimum) subset of the
// restrictions sufficient for this proof. Retry relaxing each one, iterating once for two unrestricted sites.
#include <array>
#include <bitset>
#include <cassert>
#include <algorithm>
#include <cstdlib>
#include <cstdio>
#include <ctime>
#include <numeric>
using namespace std;
using Mask=bitset<208>;
static int B[420],image[420],N;
static int mod,mult,phase,except_site;
static bool feasible;
static long long steps,nodes,cases,relax,solved,peak;
struct None{void set(int){};void reset(){};void operator|=(None){};};
template<class R>struct State {
 unsigned char D[208]{},Q[208]{},prior[208]{},heads[32]{};
 int len=0,done=0;
 R T[208];
 R check(){
  nodes++;
  while(done<len){
   int x=Q[done++],c=D[x];steps++;
   for(int y=heads[c];y;y=prior[y])for(int z:{x+y,abs(y-x)}){
    if(z>N||z==x||z==y||!(D[z]&c))continue;
    T[z]|=T[x];T[z]|=T[y];
    D[z]^=c;
    if(!D[z])return T[z];
    if(!(D[z]&(D[z]-1))){assert(len<N);Q[len++]=z;}
   }
   prior[x]=heads[c];heads[c]=x;
  }
  R C{};
  if(len==N){
   for(int x=1;x<=N;x++){
    printf("%d",__builtin_ctz(D[x]));
    for(int y=x+1;y<=N-x;y++)assert(D[x]!=D[y]||D[y]!=D[x+y]);
   }
   printf("\nFOUND %d %d %d %d %d\n",N,mod,mult,phase,except_site);feasible=true;solved++;return C;
  }
  int best=6,i=-1;
  for(int x=1;x<=N;x++){
   int n=__builtin_popcount(D[x]);
   if(n>=2&&n<best){best=n;i=x;if(best==2)break;}
  }
  assert(i!=-1);
  // Prefer a two-colour site that propagates most in both directions.
  if(best==2){
   int top=-1;
   for(int x=1;x<=N;x++)if(__builtin_popcount(D[x])==2){
    int score=1;
    for(int b=D[x];b;b&=b-1){
     int c=b&-b,hit=8;
     for(int y=heads[c];y;y=prior[y]){
      for(int z:{x+y,abs(y-x)}){
       if(z>N||z==x||z==y||!(D[z]&c))continue;
       hit+=__builtin_popcount(D[z])==2?8:1;
      }
     }
     score*=hit;
    }
    if(score>top){top=score;i=x;}
   }
  }
  C|=T[i]; // All colours omitted at i are excluded by these premises.
  for(int b=D[i];b;b&=b-1){
   State s=*this;
   s.D[i]=b&-b;s.T[i].reset(); // this particular branch hypothesis
   s.Q[s.len++]=i;
   C|=s.check();if(feasible)break;
  }
  return C;
 }
 R process(int m,int u,int r,int ignore,int ignore2=0){
  for(int i=1;i<=N;i++){
   r+=u;if(r>=m)r-=m;int x=D[i]=(i==ignore||i==ignore2)?31:image[r];
   if(x!=31)T[i].set(i);
   if(!(x&(x-1)))Q[len++]=i;
  }
  return check();
 }
};
int main(int argc,char**argv){
 assert(argc==5);
 N=atoi(argv[1]);int k=atoi(argv[2]),lo=atoi(argv[3]),hi=atoi(argv[4]);
 assert(1<=N&&N<=207&&lo>=208&&hi<=415&&k==1);
 for(int i=1;i<=207;i++){
  int t=scanf("%d",&B[i]);assert(t==1&&B[i]>0&&B[i]<=31);
 }
 for(int m=lo;m<=hi;m++){
  for(int j=1;j<m;j++){image[j]=B[j]|B[m-j];assert(image[j]>0);}
  image[0]=31;
  for(int u=1;2*u<m;u++)if(gcd(u,m)==1)
   for(int v=0;v<m;v++){
    if(u==1&&v==0)continue;mod=m;mult=u;phase=v;
    cases++;auto start=nodes;
    if(k){
     feasible=false;except_site=0;
     auto C=State<Mask>{}.process(m,u,v,0);assert(!feasible);
     for(int x=1;x<=N;x++)if(C[x]){
      relax++;
      if(k==1){feasible=false;except_site=x;State<None>{}.process(m,u,v,x);}
      else{
       auto E=State<Mask>{}.process(m,u,v,x);
       assert(!E[x]);
       for(int y=1;y<=N;y++)if(E[y]){
        relax++;State<None>{}.process(m,u,v,x,y);
       }
      }
     }
    }else State<None>{}.process(m,u,v,0);
    peak=max(peak,nodes-start);
   }
  printf("CLEAR %d %lld %lld %lld %lld %lld %lld %.3f\n",m,cases,relax,nodes,steps,solved,peak,clock()/double(CLOCKS_PER_SEC));
  fflush(stdout);
 }
 printf("FINISHED %d %d %d %d %lld %lld %lld\n",N,k,lo,hi,cases,relax,nodes);
}
