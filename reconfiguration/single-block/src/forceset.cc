// Count subpalettes directly forcing every forbidden site. No SAT.
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <vector>
#include <algorithm>
#include <array>
#include <ctime>
using namespace std;
using U=unsigned long long;
int h,T[42],n;
U pos[209],hist[43],mini[43],example[43],nodes,choose[43][43];
vector<vector<U>> obs;
static bool covers(U s){
 for(auto&L:obs){
  bool ok=false;
  for(U b:L)if(!(b&~s)){ok=true;break;}
  if(!ok)return false;
 }
 return true;
}
static void dfs(U fixed,U possible){
 nodes++;
 U add=0;int score[42]{};bool done=true;
 for(auto&L:obs){
  U all=~0ULL,bits=0;int k=0;bool hit=false;
  for(U b:L){
   if(b&~possible)continue;
   if(!(b&~fixed)){hit=true;break;}
   k++;all&=b;bits|=b;
  }
  if(hit)continue;
  if(k==0)return;
  add|=all;done=false;
  if(add&~fixed)continue;
  for(U a=bits&~fixed;a;a&=a-1)score[__builtin_ctzll(a)]+=2048/(k*k);
 }
 if(done){
  int k=__builtin_popcountll(fixed),q=__builtin_popcountll(possible&~fixed);
  for(int j=0;j<=q;j++)hist[k+j]+=choose[q][j];
  for(U a=fixed;a;a&=a-1)if(covers(fixed^(a&-a)))return;
  if(!mini[k])example[k]=fixed;
  mini[k]++;return;
 }
 if(add&~fixed){dfs(fixed|add,possible);return;}
 int j=max_element(score,score+h)-score;
 assert(score[j]>0&&!(fixed>>j&1)&&(possible>>j&1));
 dfs(fixed,possible^(1ULL<<j));dfs(fixed|(1ULL<<j),possible);
}
int main(int argc,char**argv){
 assert(argc==2);n=atoi(argv[1]);assert(n==207||n==208);
 for(int k=0;k<=42;k++){
  choose[k][0]=1;for(int j=1;j<=k;j++)choose[k][j]=choose[k-1][j]+choose[k-1][j-1];
 }
 int x;U allow=0;
 while(scanf("%d",&x)==1){
  assert(x!=0&&abs(x)<=n&&h<42&&!pos[abs(x)]);T[h]=abs(x);
  pos[abs(x)]=1ULL<<h;if(x>0)allow|=1ULL<<h;h++;
 }
 assert(h==42);
 for(int z=1;z<=n;z++)if(!pos[z]){
  obs.emplace_back();
  for(int i=0;i<h;i++)for(int j=0;j<i;j++)if(T[i]+T[j]==z||abs(T[i]-T[j])==z)obs.back().push_back(pos[T[i]]|pos[T[j]]);
  assert(!obs.back().empty());
 }
 sort(obs.begin(),obs.end(),[](auto&a,auto&b){return a.size()<b.size();});
 dfs(0,allow);
 printf("n=%d h=%d eligible=%d nodes=%llu cpu=%.3f\n",n,h,__builtin_popcountll(allow),nodes,(double)clock()/CLOCKS_PER_SEC);
 for(int k=0;k<=h;k++)if(hist[k]){
  printf("%d %llu %llu",k,hist[k],mini[k]);
  for(int i=0;i<h;i++)if(example[k]>>i&1)printf(" %d",T[i]);
  puts("");
 }
}
