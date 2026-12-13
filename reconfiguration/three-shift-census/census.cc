#include <cstdlib>
// Count possible numbers of saturated three-anchor patterns in the
// labelled 207 component. Compile with -ftrapv.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
#include <unordered_map>
using namespace std;
using M=uint64_t;using I=long long;
M bit[208],other;int val[208],safe[208];M first[2];
struct Edge{M m;int c;};
using List=vector<Edge>;
struct Pair{M x,y;bool operator==(const Pair&v)const{return x==v.x&&y==v.y;}};
struct Hash{size_t operator()(const Pair&p)const{return (p.x*0x9e3779b97f4a7c15ull)^((p.y^p.y>>33)*0xc2b2ae3d27d4eb4full);}};
using Poly=vector<pair<int,I>>;
struct Track{
 int a,b;M scope=0;
 unordered_map<Pair,Poly,Hash> all;
 void init(int x,int y,int c){
  a=x;b=y;
  for(int i=x;i<=y;i+=4){assert(safe[i]==c);scope|=bit[i];}
 }
 const Poly&run(M fixed,M A,M B){
  // Cached states permit independent choices at each free site.
  Pair p;
  // A double-available site would collide with fixed statuses at
  // adjacent indices under shifting. Instead pack three disjoint
  // bitsets explicitly as a two-bit state per site.
  p={(fixed|(A&B))&scope,(A|B)&scope};
  auto found=all.find(p);
  if(found!=all.end())return found->second;
  I P[2][10][29]={};
  int old=0;P[0][0][0]=1;
  int w=0;
  for(int i=a;i<=b;i+=4){
   int u=1-old;int bad=!!(fixed&bit[i]),m=bad+!!(A&bit[i])+!!(B&bit[i]);
   for(int j=0;j<10;j++)for(int k=0;k<=w&&k<29;k++)if(I f=P[old][j][k]){
    P[old][j][k]=0;
    if(!bad)P[u][min(9,j+1)][k+(j==9)]+=f;
    if(m)P[u][0][k]+=m*f;
   }
   w=max(0,(i-a)/4-8);old=u;
  }
  Poly v;
  for(int k=0;k<=w;k++){I n=0;for(int j=0;j<10;j++)n+=P[old][j][k];if(n)v.push_back({k,n});}
  return all.emplace(p,move(v)).first->second;
 }
} track[3];
I T[2][29][25],nodes,leaves; int fixed52;
int pc(M x){return __builtin_popcountll(x);}
int id(M x){return __builtin_ctzll(x);}
void rec(M A,M B,M fixed,const List&E){
 nodes++;
 // A,B are unassigned variables still able to choose unsafe 2,3.
 // All unassigned sites can always choose their default.
 M avail[2]={A,B};int deg[62]={};int d=0;M x=0;
 for(auto [m,c]:E)if((m&avail[c])==m){
  for(M r=m;r;r&=r-1){
   int i=id(r);deg[i]+=4-pc(m);
   if(deg[i]>d){d=deg[i];x=1ull<<i;}
  }
 }
 if(!x){
  leaves++;
  I z=1;for(M w=other&(A|B);w;w&=w-1){M t=w&(-w);z*=1+!!(t&A)+!!(t&B);}
  auto&p=track[0].run(fixed,A,B);auto&q=track[1].run(fixed,A,B);auto&r=track[2].run(fixed,A,B);
  bool use[2]={!(fixed&bit[52]),bool((fixed|A)&bit[52])};
  if(fixed52){use[0]=(fixed52==1);use[1]=(fixed52==2);}
  for(int u=0;u<2;u++)if(use[u])
   for(auto [a,f]:p)for(auto [b,g]:q)for(auto [c,h]:r)T[u][a][b+c]+=z*f*g*h;
  return;
 }
 for(int v=0;v<3;v++){
  if(v<2&&!(avail[v]&x))continue;
  M rest[2]={A&~x,B&~x};List next;next.reserve(E.size());bool ok=true;
  for(auto [m,c]:E){
   if(m&x){if(v!=c)continue;m^=x;}
   if((rest[c]&m)!=m)continue;
   if(!m){ok=false;break;}
   if(!(m&(m-1))){rest[c]&=~m;continue;}
   next.push_back({m,c});
  }
  if(ok)rec(rest[0],rest[1],v<2?fixed|x:fixed,next);
 }
}
int main(int argc,char**argv){
 if(argc>1)fixed52=atoi(argv[1]);assert(0<=fixed52&&fixed52<=2);
 int k=0;
 for(int i=1;i<=207;i++){
  cin>>val[i]>>safe[i];assert(val[i]&(1<<safe[i]));
  if(i==52){
   assert(val[i]==6&&safe[i]==1);
   if(fixed52)val[i]=1<<fixed52;
  }else if(i>=36&&i<=72&&i%4==0)assert(val[i]==2);
  if(i==192||i==204){assert(val[i]==12);continue;}
  if(pc(val[i])>1){
   bit[i]=1ull<<k++;other|=bit[i];
   for(int a=0;a<5;a++)if(val[i]>>a&1 && a!=safe[i]){assert(a==2||a==3);first[a-2]|=bit[i];}
  }
 }
 assert(k==60-!!fixed52);other&=~bit[52];
 track[0].init(38,182,0);track[1].init(47,127,4);track[2].init(101,181,4);
 for(auto &t:track)other&=~t.scope;
 for(int p:{2,3})for(int q:{2,3}){
  val[192]=1<<p;val[204]=1<<q;
  vector<pair<M,int>> Y;
  for(int z=1;z<=207;z++)for(int i=1;2*i<z;i++)for(int a=0;a<5;a++){
   if(!(val[i]&val[z-i]&val[z]&(1<<a)))continue;
   M m=bit[i]|bit[z-i]|bit[z];
   assert(a==2||a==3);Y.push_back({m,a-2});
  }
  sort(Y.begin(),Y.end());Y.erase(unique(Y.begin(),Y.end()),Y.end());
  M a[2]={first[0],first[1]};bool ok=true;List L;
  for(auto [m,c]:Y){
   if(!m){ok=false;break;}
   if(pc(m)==1)a[c]&=~m;else L.push_back({m,c});
  }
  if(ok)rec(a[0],a[1],0,L);
  cerr<<p<<q<<" "<<ok<<" "<<nodes<<" "<<leaves;
  for(auto&t:track)cerr<<" "<<t.all.size();
  cerr<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 I sum=0;
 for(int u=0;u<2;u++){
  if(fixed52&&fixed52!=u+1)continue;
  I z=0,s=0,total=0;
  for(int i=0;i<=28;i++)for(int j=0;j<=24;j++){
   I y=T[u][i][j];
   z+=y;if(i&&j&&!u)s+=y;if(!u)total+=i*j*y;
   cout<<u+1<<" "<<i<<" "<<j<<" "<<y<<"\n";
  }
  cerr<<"counts "<<u+1<<" "<<z<<" "<<s<<" "<<total<<" "<<(u?0:T[u][28][24])<<" both-windows "<<T[u][28][24]<<endl;
  sum+=z;
 }
 if(!fixed52)assert(sum==7291238011864ll);
}
