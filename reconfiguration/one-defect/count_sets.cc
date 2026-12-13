// Exact independent-set count for systems of pairs and triples.
// The cache checks the full key; collisions evict, never identify, instances.
#include <bits/stdc++.h>
using namespace std;
using U=__uint128_t;
using vec=vector<uint16_t>;
struct memoentry{U v=0,n=0;vec d;};
unsigned long long calls=0,hits=0;
const int CAP=1<<21;
vector<memoentry>M(CAP);
U base[128];
struct tri{int a,b,c;U w;};
vector<tri> triples;
int n;
inline U bit(int x){return U(1)<<x;}
inline int pop(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
inline int fst(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}
inline int id(int a,int b){return min(a,b)*128+max(a,b);}
inline U pairmask(int c){return bit(c/128)|bit(c%128);}
inline U mul(U a,U b){U z;if(__builtin_mul_overflow(a,b,&z))abort();return z;}
inline U add(U a,U b){U z;if(__builtin_add_overflow(a,b,&z))abort();return z;}
string dec(U x){string z;do{z+=char(48+x%10);x/=10;}while(x);reverse(z.begin(),z.end());return z;}
U countis(U V,const vec&pairs){
 calls++;
 int size=pop(V);
 if(size<=1)return size+1;
 vec D;
 uint64_t k=uint64_t(V)^((uint64_t(V>>64)+1)*0x9e3779b97f4a7c15ULL);
 for(int p:pairs)if((V&pairmask(p))==pairmask(p)){D.push_back(p);k=(k^p)*0x9ddfea08eb382d69ULL;}
 k^=k>>30;k*=0xbf58476d1ce4e5b9ULL;k^=k>>27;k*=0x94d049bb133111ebULL;k^=k>>31;
 auto &mem=M[k&(CAP-1)];
 if(mem.v==V&&mem.d==D){hits++;return mem.n;}
 U B[128],A[128],used=0;
 int deg[128];
 for(U t=V;t;t&=t-1){int i=fst(t);B[i]=base[i]&V;}
 for(int p:D){int i=p/128,j=p%128;B[i]|=bit(j);B[j]|=bit(i);}
 for(U t=V;t;t&=t-1){int i=fst(t);A[i]=B[i];deg[i]=5*pop(B[i]);used|=B[i];}
 for(auto &e:triples)if((e.w&V)==e.w&&!(B[e.a]&e.w)&&!(B[e.b]&e.w)){
  used|=e.w;
  for(int i:{e.a,e.b,e.c}){A[i]|=e.w;++deg[i];}
 }
 U free=bit(pop(V^used));
 U result=1;
 if(used){
  U C=used&-used;
  for(U todo=C;todo;){
   int i=fst(todo);todo&=todo-1;
   todo|=A[i]&~C;C|=A[i];
  }
  if(C!=used)result=mul(countis(C,D),countis(used^C,D));
  else{
   int root=-1,best=0;
   for(U t=used;t;t&=t-1){int i=fst(t);if(deg[i]>best){best=deg[i];root=i;}}
   assert(root>=0);
   U rem=used^bit(root);U yes=rem&~B[root];
   U nogo=countis(rem,D);
   if(deg[root]==5*pop(B[root]))result=add(nogo,countis(yes,D));
   else{
    vec Z=D;
    for(const auto &e:triples)if((e.w&bit(root))&&((e.w&yes)==(e.w^bit(root)))){
     U q=e.w&yes;
     int x=fst(q),y=fst(q&(q-1));
     if(!(B[x]&bit(y)))Z.push_back(id(x,y));
    }
    sort(Z.begin(),Z.end());Z.erase(unique(Z.begin(),Z.end()),Z.end());
    result=add(nogo,countis(yes,Z));
   }
  }
 }
 result=mul(result,free);
 mem.v=V;mem.d=move(D);mem.n=result;
 return result;
}
int main(int argc,char**argv){
 int b,h,g;cin>>n>>b>>h>>g;assert(n>0&&n<128);
 while(b--){int i,j;cin>>i>>j;assert(0<=i&&i<j&&j<n);base[i]|=bit(j);base[j]|=bit(i);}
 while(h--){int i,j,k;cin>>i>>j>>k;assert(i>=0&&i<j&&j<k&&k<n);triples.push_back({i,j,k,bit(i)|bit(j)|bit(k)});}
 U totals[3]={};
 for(int u=0;u<g;u++){
  int label,mult,d,p;cin>>label>>mult>>d>>p;assert(label>=0&&label<3&&mult>0);
  U V=bit(n)-1;
  while(d--){int i;cin>>i;assert(0<=i&&i<n);V&=~bit(i);}
  vec D;while(p--){int x,y;cin>>x>>y;assert(0<=x&&x<y&&y<n);D.push_back(id(x,y));}
  U v=countis(V,D);totals[label]=add(totals[label],mul(mult,v));
  if(u<5||u%25==24)cout<<u<<" "<<label<<" "<<mult<<" "<<dec(v)<<" "<<calls<<" "<<hits<<" "<<double(clock())/CLOCKS_PER_SEC<<endl;
 }
 assert(cin);
 cout<<"TOT "<<argv[1];for(U t:totals)cout<<" "<<dec(t);cout<<" calls="<<calls<<" hits="<<hits<<" sec="<<double(clock())/CLOCKS_PER_SEC<<endl;
}
