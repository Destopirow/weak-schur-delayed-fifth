// All three-anchor ten-element patterns admitting a pure core of size Q
// and a disjoint matching of (10-Q) old edges into that core.
// For each step use only mandatory linear equations, strict positivity
// and colours of position-sets forced by old edges. Exact homogeneous
// arithmetic; compile with -ftrapv. Unused anchor colours are omitted.
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using I=long long;
constexpr int N=10;
int Q,stop=10;
I hits[11],stars[11],tried[11],calls[11],passed[11],ranked[11][11];
using V=array<I,N>;
V sub(const V&a,const V&b){V v{};for(int i=0;i<N;i++)v[i]=a[i]-b[i];return v;}
V add(const V&a,const V&b){V v{};for(int i=0;i<N;i++)v[i]=a[i]+b[i];return v;}
I divisor(V v){I g=0;for(auto a:v)if(a){g=gcd(g,a);if(g==1)break;}return g;}
void divide(V&v,I s){if(s!=1)for(auto&x:v)x/=s;}
V linear(const V&a,I p,const V&b,I q){V v{};for(int i=0;i<N;i++)v[i]=a[i]*p-b[i]*q;return v;}
bool zero(const V&v){for(auto x:v)if(x)return false;return true;}
struct Lin{
 V x[N]{};int d=0;
 void fresh(int n){assert(d<N);x[n]={};x[n][d++]=1;}
 // Return false for an equation reducing the space to zero.
 bool impose(V v,int n){
  int k=d-1;while(k>=0&&!v[k])k--;
  if(k<0)return true;
  if(d==1)return false;
  if(v[k]<0)for(auto&t:v)t=-t;
  divide(v,divisor(v));
  I g=0;
  for(int i=0;i<n;i++){
   auto &p=x[i];p=linear(p,v[k],v,p[k]);p[k]=p[d-1];p[d-1]=0;
   if(g!=1)g=gcd(g,divisor(p));
  }
  if(g>1)for(int i=0;i<n;i++)divide(x[i],g);
  return --d>0;
 }
};
bool pos(vector<V>a,int d){
 for(int k=d-1;k>=0;k--){
  int best=1000000,l=0;
  for(int h=0;h<=k;h++){
   int A=0,B=0;for(auto&v:a){A+=(v[h]>0);B+=(v[h]<0);}
   if(A*B<best){best=A*B;l=h;}
  }
  vector<V>b;
  for(const V&v:a)if(v[l]==0){
   if(zero(v))return false;
   V t=v;t[l]=v[k];t[k]=0;b.push_back(t);
  }
  if(best)for(auto&u:a)if(u[l]>0)for(auto&v:a)if(v[l]<0){
   V t=linear(u,-v[l],v,-u[l]);t[l]=t[k];t[k]=0;
   if(zero(t))return false;
   divide(t,divisor(t));
   if(find(b.begin(),b.end(),t)==b.end())b.push_back(t);
  }
  if(b.empty())return true;
  swap(a,b);
 }
 return a.empty();
}
struct Graph{
 // point labels in insertion order, order[] holds their true ordering
 int id[10]={},n=0,order[N]={},e[N][N]={},deg[N][3]={};
 bool matching()const{
  int m=n-Q;
  for(int w=1;w<(1<<m);w++){
   int z=0;
   for(int i=0;i<m;i++)if(w>>i&1)for(int j=0;j<Q;j++)if(e[Q+i][j]==2)z|=1<<j;
   int a=__builtin_popcount(w), b=__builtin_popcount(z);
   if(a>b)return false;
   if(a==b){
    bool independent=true;
    for(int i=0;i<m;i++)if(w>>i&1)for(int j=0;j<i;j++)if((w>>j&1)&&e[Q+i][Q+j]==2)independent=false;
    if(independent)for(int h=0;h<n;h++){
     int x=order[h];
     if(x<Q){if(z>>x&1)break;}
     else if(w>>(x-Q)&1)return false;
    }
   }
  }
  return true;
 }
 bool eq(Lin&l,int start)const{
  for(int h=start;h<n;h++)for(int i=0;i<h;i++)for(int j=i+1;j<h;j++){
   int c=e[h][i];
   if(c>=2||e[h][j]!=c||e[i][j]!=c)continue;
   int mid=-1;
   for(int a=0;a<n;a++)if(order[a]==i||order[a]==j||order[a]==h){
    if(mid<0)mid=order[a];else{mid=order[a];break;}
   }
   V v=sub(add(l.x[h],add(l.x[i],l.x[j])),add(l.x[mid],add(l.x[mid],l.x[mid])));
   if(!l.impose(v,n))return false;
  }
  return true;
 }
};
void accept(const Graph&,const Lin&);
struct Palette{
 V a[45];int n=0;
 int hit(const V&v)const{for(int i=0;i<n;i++)if(a[i]==v)return i;return -1;}
 void addv(V v){if(hit(v)<0)a[n++]=v;}
};
void solve(const Graph&g,Lin l){
 int n=g.n;calls[n]++;
 auto retry=[&](V v){Lin b=l;if(b.impose(v,n))solve(g,b);};
 // Express coordinates in their true order.
 V X[N];for(int i=0;i<n;i++)X[i]=l.x[g.order[i]];
 if(l.d==1){
  int a=X[1][0]>X[0][0]?1:-1;
  for(int i=1;i<n;i++)if(a*X[i][0]<=a*X[i-1][0])return;
  if(a<0)for(int i=0;i<n;i++)X[i][0]=-X[i][0];
 }else for(int i=1;i<n;i++)if(X[i]==X[i-1])return;
 Palette D[5],S;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){
  int c=g.e[g.order[i]][g.order[j]];
  if(c<2)D[c].addv(sub(X[j],X[i]));
  else S.addv(sub(X[j],add(X[i],X[i])));
 }
 if(S.n>3){
  for(int i=0;i<4;i++)for(int j=0;j<i;j++)retry(sub(S.a[i],S.a[j]));
  return;
 }
 for(int i=0;i<S.n;i++){
  for(int j=0;j<n;j++)D[2+i].addv(add(X[j],S.a[i]));
  if(l.d==1&&D[2+i].a[0][0]<=0)return;
 }
 for(int i=0;i<S.n+2;i++)for(int j=0;j<i;j++)for(int k=0;k<D[i].n;k++){
  if(D[j].hit(D[i].a[k])>=0){
   if(j>=2)retry(sub(S.a[i-2],S.a[j-2]));
   return;
  }
 }
 if(l.d>1){
  vector<V> t;
  for(int i=1;i<n;i++)t.push_back(sub(X[i],X[i-1]));
  for(int i=0;i<S.n;i++)t.push_back(D[2+i].a[0]);
  if(!pos(t,l.d))return;
 }
 for(int c=0;c<2+S.n;c++)for(int i=1;i<D[c].n;i++)for(int j=0;j<i;j++){
  if(D[c].hit(add(D[c].a[i],D[c].a[j]))>=0){
   retry(sub(D[c].a[i],D[c].a[j]));return;
  }
 }
 passed[n]++;ranked[n][l.d]++;
 if(n==10){
  cout<<l.d<<" "<<S.n<<" ";
  for(int i=0;i<n;i++)for(int k=0;k<l.d;k++)cout<<X[i][k]<<",";
  cout<<" ";
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)cout<<g.e[g.order[i]][g.order[j]];
  cout<<" ";
  for(int i=0;i<S.n;i++)for(int k=0;k<l.d;k++)cout<<S.a[i][k]<<",";
  cout<<"\n";return;
 }
 if(n<stop)accept(g,l);
}
struct Row{int r[N],k;};
vector<Row> rows[N];
void prepare(){
 for(int n=Q;n<10;n++){
  int lim=1;for(int i=0;i<n;i++)lim*=3;
  for(int k=0;k<=n;k++)for(int z=0;z<lim;z++){
   Row R{};R.k=k;int cnt[3]={},left=0,x=z;
   for(int i=0;i<n;i++){
    int c=R.r[i]=x%3;x/=3;
    if(i<k)left+=(c==2);else cnt[c]++;
   }
   if(left<=3&&cnt[2]<=1&&left+cnt[2]&&cnt[0]<=4&&cnt[1]<=4)rows[n].push_back(R);
  }
 }
}
void singles(const Graph&g,const Lin&l){
 int n=g.n;
 int start=0;
 if(n>Q)while(g.order[start++]!=n-1){}
 for(auto&R:rows[n]){
  if(R.k<start)continue; // insert extras from left to right
  hits[n+1]++;
  bool ok=true,has=false;
  for(int i=0;i<n;i++){
   int x=g.order[i],c=R.r[i];
   if(i<R.k&&g.deg[x][c]==(c==2?1:4)){ok=false;break;}
   has|=(x<Q&&c==2);
  }
  if(!ok||!has)continue;
  stars[n+1]++;
  Graph h=g;h.n++;
  for(int i=0;i<n;i++){
   int x=g.order[i],c=R.r[i];
   if(i<R.k)h.deg[x][c]++;else h.deg[n][c]++;
   h.e[n][x]=h.e[x][n]=c;
  }

  for(int i=n;i>R.k;i--)h.order[i]=h.order[i-1];
  h.order[R.k]=n;
  if(!h.matching())continue;
  Lin p=l;p.fresh(n);
  if(!h.eq(p,n))continue;
  tried[n+1]++;
  solve(h,p);
 }
}
