// One-block halo verifier. Input as onebit-4, followed by a set
// S of erased points. Fifth colour is forbidden on U minus S only;
// all positions of [N] are retained for weak triple propagation.
#include <algorithm>
#include <bitset>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <ctime>
using namespace std;
using M=bitset<256>;
int N,K,blocks;M U,X,group[4];
const M odd=[](){M m;for(int i=1;i<256;i+=2)m.set(i);return m;}();
int bal=2;
unsigned long long visits,pruned,limit;
mt19937 rnd(704023);
M read(){
 int h;assert(scanf("%d",&h)==1);M S;
 for(int i=0;i<h;i++){
  int x;assert(scanf("%d",&x)==1&&x>=1&&x<=208);if(x>N)continue;
  assert(!S[x]);S[x]=1;
 }
 return S;
}
struct State{
 M D[5],A[5],R[5],singles,queue;
 int seen=16;
 inline M effects(int x,int c)const{
  M z=((A[c]<<x)|(A[c]>>x)|(R[c]>>(255-x)))&D[c];
  // The x/2 target from y=x/2 would repeat an addend.
  // Retain a second, legitimate witness y=3x/2 if present.
  z.reset(x);
  if (!(x&1) && A[c][x/2] && (x+x/2>=256 || !A[c][x+x/2])) z.reset(x/2);
  return z;
 }
 int mask(int x)const{return D[0][x]+2*D[1][x]+4*D[2][x]+8*D[3][x]+16*D[4][x];}
 void force(int x,int c){
  assert(!singles[x]&&D[c][x]);for(int j=0;j<5;j++)if(j!=c)D[j].reset(x);
  singles.set(x);queue.set(x);
 }
 bool propagate(){
  while(queue.any()){
   int x=queue._Find_first();queue.reset(x);int c=__builtin_ctz(mask(x));
   M z=effects(x,c);if((singles&z).any())return false;
   A[c].set(x);R[c].set(255-x);seen|=1<<c;
   D[c]&=~z;
   M p=D[(c+1)%5],q=D[(c+2)%5],r=D[(c+3)%5],s=D[(c+4)%5];
   M units=z&~((p&q)|(r&s)|((p|q)&(r|s)));
   singles|=units;queue|=units;
  }
  return true;
 }
 bool known()const{
  if(!blocks||singles.count()<110)return false;
  int used=0;
  for(int j=0;j<4;j++){
   int x=group[j]._Find_first();if(!singles[x])return false;
   int c=__builtin_ctz(mask(x));if((used>>c&1)||(group[j]&~A[c]).any())return false;
   used|=1<<c;
  }
  return true;
 }
 void witness()const{
  int val[209]={};
  for(int x=1;x<=N;x++){val[x]=U[x]?__builtin_ctz(mask(x)):4;assert(!U[x]||singles[x]);}
  for(int x=1;x<=N;x++)for(int y=x+1;x+y<=N;y++)assert(val[x]!=val[y]||val[x]!=val[x+y]);
  printf("WITNESS ");for(int i=1;i<=N;i++)printf("%d",val[i]);puts("");fflush(stdout);
 }
 int choose()const{
  M search=(X&~singles).any()?X:U;
  if(blocks&&singles.count()>=21){
   M extra;
   int used=0;bool viable=true;
   for(int j=0;j<4;j++){
    int m=0;for(int c=0;c<4;c++)if((group[j]&A[c]).any())m|=1<<c;
    if((m&(m-1))||(m&used)){viable=false;break;}
    extra|=group[j];used|=m;
   }
   if(viable&&(extra&search&~singles).any())search&=extra;
  }
  // To avoid spending unbounded time colouring just one residue,
  // prefer parity diversity. This affects only the choice of pivot.
  int left=(singles&odd).count(),right=singles.count()-left;
  if(left*bal+1<right&&(search&~singles&odd).any())search&=odd;
  if(right*bal+1<left&&(search&~singles&~odd).any())search&=~odd;
  M Q=D[0]&D[1],S=D[2]&D[3],P=D[0]|D[1],T=D[2]|D[3];
  M all=Q&S,many=(Q&T)|(P&S)|(D[4]&(Q|S|(P&T))),two=U&~(singles|many);
  M pool=two&search;if(pool.none())pool=many&~all&search;if(pool.none())pool=all&search;
  assert(pool.any());
  unsigned long long best=0;int j=0;
  int m=K;
  for(int x=pool._Find_first();x<=N&&m>0;x=pool._Find_next(x),--m){
   unsigned long long score=1;
   for(int c=0;c<5;c++)if(D[c][x]){
    M z=effects(x,c);
    score*=8+48*(z&two).count()+3*(z&many).count()-2*(z&all).count();
   }
   if(score>best){best=score;j=x;}
  }
  assert(j);return j;
 }
 int solve(int depth=0){
  if(++visits>limit)return -1;
  if(visits%10000000==0){fprintf(stderr,"progress %llu %llu %.3f\n",visits,pruned,(double)clock()/CLOCKS_PER_SEC);fflush(stderr);}
  if(!propagate())return 0;
  if(known()){++pruned;return 0;}
  if(U==singles){witness();return 1;}
  int x=choose(),z=mask(x),a=z&~seen;
  for(int bits=(z&seen)|(a&-a);bits;bits&=bits-1){
   State child=*this;
   child.force(x,__builtin_ctz(bits));
   int r=child.solve(depth+1);
   if(depth<3){
    fprintf(stderr,"depth %d x %d c %d result %d visits %llu sec %.2f\n",depth,x,__builtin_ctz(bits),r,visits,(double)clock()/CLOCKS_PER_SEC);
    fflush(stderr);
   }
   if(r)return r;
  }
  return 0;
 }
 double sample(){
  double a=1,b=1;
  for(;;){
   visits++;
   if(!propagate()||known())return b;
   if(U==singles){witness();return b;}
   int x=choose(),z=mask(x),t=z&~seen;
   int bits=(z&seen)|(t&-t),k=__builtin_popcount(bits);a*=k;b+=a;
   for(int h=rnd()%k;h;--h)bits&=bits-1;
   force(x,__builtin_ctz(bits));
  }
 }
};
int main(int argc,char**argv){
 assert(argc>=5);N=atoi(argv[1]);K=atoi(argv[2]);limit=strtoull(argv[3],0,10);int mc=atoi(argv[4]);
 assert(0<N&&N<=208&&K>0);X=read();for(int i=1;i<=N;i++)U.set(i);assert(scanf("%d",&blocks)==1&&(blocks==0||blocks==4));
 for(int i=0;i<blocks;i++){group[i]=read();assert(group[i].any()&&(group[i]&~U).none());}
 X&=~read();
 State q;for(auto&d:q.D)d=U;q.D[4]&=~X;
 for(int i=5;i<argc;i++){
  int t=atoi(argv[i]);assert(t>0&&t/10<=N&&t%10<5);q.force(t/10,t%10);
 }
 if(mc){
  vector<double>avg;for(int i=0;i<mc;i++){State r=q;avg.push_back(r.sample());}
  sort(avg.begin(),avg.end());printf("samples %d mode %d median %.7g q99 %.7g mean %.7g max %.7g visits %llu cpu %.3f\n",mc,K,avg[mc/2],avg[mc*99/100],accumulate(avg.begin(),avg.end(),0.0)/mc,avg.back(),visits,(double)clock()/CLOCKS_PER_SEC);
 }else{
  int r=q.solve();printf("N %d mode %d blocks %d size %zu result %d visits %llu pruned %llu cpu %.3f\n",N,K,blocks,X.count(),r,visits,pruned,(double)clock()/CLOCKS_PER_SEC);
 }
return 0;
}
