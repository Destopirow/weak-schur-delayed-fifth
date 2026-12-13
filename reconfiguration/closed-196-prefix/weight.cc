// Hypergraph recursion, one hash table per special-site assignment.
#include <bits/stdc++.h>
using namespace std;using I=uint64_t;using B=__uint128_t;
B one(int i){return B(1)<<i;}
int idx(B m){assert(m);return I(m)?__builtin_ctzll(I(m)):64+__builtin_ctzll(I(m>>64));}
int card(B m){return __builtin_popcountll(m)+__builtin_popcountll(m>>64);}
string dec(B n){return n<10?string(1,'0'+int(n)):dec(n/10)+char('0'+int(n%10));}
B read(){I x,y;cin>>x>>y;return (B(x)<<64)+y;}
int pos[120],color[120],normal[120],n,k,gen;
B adj[120],special;
vector<B> links[120],triples;
I calls,hits,tasks;
I mix(I z){z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
constexpr int P=15;
int mode;
int shift(int i){return mode==5?1:(color[i]==mode)-(normal[i]==mode);}
struct Poly{
 int lo,hi;B a[133];
 Poly():lo(0),hi(0){a[66]=1;}
 B &operator[](int i){assert(abs(i)<=66);return a[i+66];}
 Poly(const Poly&y):lo(y.lo),hi(y.hi){copy(y.a+66+lo,y.a+67+hi,a+66+lo);}
 Poly&operator=(const Poly&y){if(&y==this)return *this;lo=y.lo;hi=y.hi;copy(y.a+66+lo,y.a+67+hi,a+66+lo);return *this;}
 void add(Poly x,int b){
  while(lo>x.lo+b)(*this)[--lo]=0;
  while(hi<x.hi+b)(*this)[++hi]=0;
  for(int i=x.lo;i<=x.hi;i++)(*this)[i+b]+=x[i];
 }
 friend Poly operator*(Poly x,Poly y){
  Poly r;r.lo=x.lo+y.lo;r.hi=x.hi+y.hi;
  for(int i=r.lo;i<=r.hi;i++)r[i]=0;
  for(int i=x.lo;i<=x.hi;i++)for(int j=y.lo;j<=y.hi;j++)r[i+j]+=x[i]*y[j];
  return r;
 }
};
struct Entry{B m,j;Poly r;int gen;};
Entry cache[1<<P];
Poly solve(B m,B j){
 ++calls;
 if(!m)return Poly();
 j&=special;
 B needed=0;
 for(B q=j;q;q&=q-1){
  int i=idx(q);for(B f:links[i])if((m&f)==f){needed|=one(i);break;}
 }
 j=needed;
 I hash=mix(I(m)+0x61c8864680b583ebULL*I(m>>64)+0x839dea0f31a53f85ULL*I(j)+0x94d049bb133111ebULL*I(j>>64));
 auto &e=cache[hash>>(64-P)];
 if(e.gen==gen&&e.m==m&&e.j==j){++hits;return e.r;}
 B all=m|j,alive=m;int best=0,at=-1;B avoid=0,nb[120];
 for(B q=m;q;q&=q-1){
  int i=idx(q);B a=m&adj[i],b=0;
  for(B t:links[i])if((all&t)==t){
   if(j&t)a|=m&t;else b|=t;
  }
  nb[i]=a|b;
  int d=4*card(a)+card(b);
  if(!d)alive^=one(i);
  else if(d>best){best=d;at=i;avoid=a;}
 }
 Poly r;
 if(best){
  B q=one(at),left=alive^q;
  while(q&&left){int i=idx(q);q&=q-1;B y=left&nb[i];left^=y;q|=y;}
  if(left)r=solve(left,j)*solve(alive^left,j);
  else{
   ++tasks;B t=alive^one(at);
   r=solve(t,j);r.add(solve(t&~avoid,j|one(at)),shift(at));
  }
 }
 for(B z=m^alive;z;z&=z-1)r.add(r,shift(idx(z)));
 e={m,j,r,gen};return r;
}
int main(int argc,char**argv){mode=atoi(argv[1]);
 cin>>n>>k;assert(n<=119);
 for(int i=0;i<n;i++)cin>>pos[i]>>color[i]>>normal[i];
 B sum=0;
 for(gen=1;gen<=k;gen++){
  string label;int l;cin>>label>>l;B m=read();
  fill(adj,adj+120,0);special=0;for(auto&v:links)v.clear();
  while(l--){
   B e=read();assert((e&m)==e);
   if(card(e)==2){int i=idx(e),j=idx(e^one(i));adj[i]|=one(j);adj[j]|=one(i);}
   else {assert(card(e)==3);special|=e;for(B q=e;q;q&=q-1){int i=idx(q);links[i].push_back(e^one(i));}}
  }
  Poly t=solve(m,0);B cnt=0;
  cout<<label<<" "<<t.lo<<" "<<t.hi;
  for(int i=t.lo;i<=t.hi;i++){cnt+=t[i];cout<<" "<<dec(t[i]);}
  cout<<endl;sum+=cnt;
  cerr<<label<<" "<<dec(cnt)<<" nodes "<<calls<<" cached "<<hits<<" pivots "<<tasks<<" sec "<<double(clock())/CLOCKS_PER_SEC<<endl;
 }
 cerr<<"total "<<dec(sum)<<" labelled "<<dec(sum*120)<<endl;
}
