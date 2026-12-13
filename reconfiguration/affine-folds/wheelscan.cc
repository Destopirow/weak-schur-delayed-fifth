// Exact horizon search over nontrivial restrictions from the 207 palettes.
// Input alphabet masks for 1..207; m=208,...,415 and 0<2u<m, gcd(u,m)=1.
#include <cassert>
#include <algorithm>
#include <cstdlib>
#include <cstdio>
#include <numeric>
#include <ctime>
using namespace std;
int palettes[416],part[416],N;
long long visited,nodes,steps;
struct State{
 unsigned char D[208]{},Q[208]{},next[208]{},head[32]{};
 int used=0,done=0;
 bool go(){
  ++nodes;
  while(done<used){
   int x=Q[done++],c=D[x];++steps;
   for(int y=head[c];y;y=next[y])for(int z:{x+y,abs(x-y)}){
    if(z>N||z==x||z==y||!(D[z]&c))continue;
    D[z]^=c;
    if(!D[z])return false;
    if(!(D[z]&(D[z]-1))){assert(used<N);Q[used++]=z;}
   }
   next[x]=head[c];head[c]=x;
  }
  if(used==N){
   for(int x=1;x<=N;x++){
    printf("%d",__builtin_ctz(D[x]));
    for(int y=x+1;y<=N-x;y++)assert(D[x]!=D[y]||D[x]!=D[x+y]);
   }
   printf("\n");return true;
  }
  int best=6,j=-1,top=-1;
  for(int i=1;i<=N;i++){
   int n=__builtin_popcount(D[i]);if(n<2||n>best)continue;
   int value=1;
   if(n==2)for(int b=D[i];b;b&=b-1){
    int c=b&-b,s=8;
    for(int y=head[c];y;y=next[y])for(int t:{i+y,abs(i-y)}){
     if(t<=N&&t!=i&&t!=y&&(D[t]&c))s+=__builtin_popcount(D[t])==2?8:1;
    }
    value*=s;
   }
   if(n<best||value>top){best=n;j=i;top=value;}
  }
  assert(j>=1);
  for(int b=D[j];b;b&=b-1){
   State s=*this;s.D[j]=b&-b;s.Q[s.used++]=j;
   if(s.go())return true;
  }
  return false;
 }
 bool root(int m,int u,int v){
  int b=v;
  for(int i=1;i<=N;i++){
   b+=u;if(b>=m)b-=m;
   int c=D[i]=part[b];assert(c);
   if(!(c&(c-1)))Q[used++]=i;
  }
  return go();
 }
};
int main(int argc,char**argv){
 assert(argc==3||argc==4);int count=0;
 N=atoi(argv[1]);int group=atoi(argv[2]);
 assert(N>=1&&N<=207&&group>=0&&group<=3);
 for(int i=1;i<=207;i++){
  int k=scanf("%d",palettes+i);assert(k==1&&palettes[i]>0&&palettes[i]<=31);
 }
 for(int m=208;m<=415;m++){
  for(int j=1;j<m;j++)part[j]=palettes[j]|palettes[m-j];
  part[0]=31;
  for(int u=1;2*u<m;u++)if(gcd(u,m)==1)
   for(int v=0;v<m;v++){
    if(u==1&&!v)continue;
    if(group==1&&v)continue; // linear, nontrivial u
    if(group==2&&u==1)continue; // nontrivial u, any phase
    if(group==3&&u!=1)continue; // pure phase
    visited++;
    if(State{}.root(m,u,v)){
     printf("SAT %d %d %d %d %d %lld %lld %lld %.3f\n",N,group,m,u,v,visited,nodes,steps,clock()/double(CLOCKS_PER_SEC));++count;if(argc==3)return 0;
    }
   }
 }
 if(count){printf("TOTAL %d %lld %lld %lld %.3f\n",count,visited,nodes,steps,clock()/double(CLOCKS_PER_SEC));return 0;}
 printf("UNSAT %d %d %lld %lld %lld %.3f\n",N,group,visited,nodes,steps,clock()/double(CLOCKS_PER_SEC));
}
