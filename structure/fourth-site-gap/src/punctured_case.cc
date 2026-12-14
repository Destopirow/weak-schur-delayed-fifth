// Weak four-colouring of [n] minus a specified hole g, with
// extensions through [127]. Report exact orbit counts for each
// endpoint as well as canonical domain unions at the base n.
#define main onegap_main
#include "onegap.cc"
#undef main
#include <map>
#include <array>

using Key=std::array<int,4>;
struct Box{
 C count=0;
 B domain[4]{};
};
std::map<Key,Box> hull;
int g,precision;
C frequency[128];
void profiles(int x){
 assert(frequency[x]<std::numeric_limits<C>::max());
 if(!frequency[x]++){
  printf("witness %d %d ",x,g);int color[128];
  for(int i=1;i<=x;i++){
   int c=0;while(c<4&&!(used[c]>>i&1))c++;
   assert((c==4)==(i==g));color[i]=c;putchar(c==4?'-':'0'+c);
  }
  for(int i=1;i<=x;i++)for(int j=i+1;j+i<=x;j++)
   assert(color[i]!=color[j]||color[i]!=color[i+j]);
  puts("");fflush(stdout);
 }
 if(x==n){
  std::array<int,4> order={0,1,2,3};
  std::sort(order.begin(),order.end(),[](int i,int j){return first(used[i])<first(used[j]);});
  int sig=0;
  for(int i=1;i<=precision;i++)if(i!=g){
   int j=0;while(j<4&&!(used[order[j]]>>i&1))j++;assert(j<4);
   sig=4*sig+j;
  }
  Key key={first(used[order[1]]),first(used[order[2]]),first(used[order[3]]),sig};
  auto&r=hull[key];r.count++;
  for(int i=0;i<4;i++)r.domain[i]|=used[order[i]];
 }
 if(x>=endat)return;
 for(int i=0;i<4;i++)if(!(forbid[i]>>(x+1)&1)){
  B old=forbid[i];put(x+1,i);profiles(x+1);take(x+1,i,old);
 }
}
bool walk(B free,int names){
 if(++seen>cap)return false;
 if(seen%1000000000==0)fprintf(stderr,"progress %llu %.3f\n",seen,(double)clock()/CLOCKS_PER_SEC);
 if(!free){assert(names==4);profiles(n);return true;}
 B a=forbid[0],b=forbid[1],c=forbid[2],d=forbid[3];
 B ab=a&b,cd=c&d;if(free&ab&cd)return true;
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
 for(int i=0;i<std::min(4,names+1);i++)if(!(forbid[i]&bit)){
  B old=forbid[i];put(x,i);
  if(!walk(free,std::max(names,i+1)))return false;
  take(x,i,old);
 }
 return true;
}

int main(int argc,char**argv){
 assert(argc==6);
 n=atoi(argv[1]);g=atoi(argv[2]);precision=atoi(argv[3]);
 endat=atoi(argv[4]);cap=strtoull(argv[5],0,10);
 assert(0<g&&g<=n&&n<=endat&&endat<=127&&0<=precision&&precision<=15&&precision<=n);
 k=4;U=(((B(1)<<n)-1)<<1)^(B(1)<<g);
 if(!walk(U,0)){puts("incomplete");return 2;}
 for(auto &kv:hull){
  auto a=kv.first;auto &r=kv.second;
  printf("bin %d %d %d %d %llu ",a[0],a[1],a[2],a[3],r.count);
  for(int i=1;i<=n;i++){
   int m=0;for(int j=0;j<4;j++)if(r.domain[j]>>i&1)m|=1<<j;
   assert((m==0)==(i==g));putchar("0123456789abcdef"[m]);
  }
  puts("");
 }
 for(int x=n;x<=endat&&frequency[x];x++)printf("count %d %d %llu\n",x,g,frequency[x]);
 printf("complete hole=%d n=%d end=%d precision=%d visits=%llu cpu=%.3f\n",g,n,endat,precision,seen,(double)clock()/CLOCKS_PER_SEC);
}
