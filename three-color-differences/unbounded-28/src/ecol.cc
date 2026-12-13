// One E packet and nine positive positions all of colour 2.
// Given a two-parameter branch, record specialization equations for
// every formal weak triple that was actually used by propagation.
#include <bits/stdc++.h>
using namespace std;using I=long long;using U=array<I,2>;using V=array<I,3>;
const int E[2][10]={{9,10,11,12,13,14,15,16,17,18},{9,10,12,13,14,15,16,17,18,20}};
constexpr int N=191;
constexpr I M=1000000000;
template<class T>T norm(T x){I g=0;for(auto z:x)g=gcd(g,z);if(g)for(auto&z:x)z/=g;return x;}
struct Row{int n;string w;U a[9];};vector<Row>R;
struct B{unsigned char v[N];};
vector<pair<int,int>>H[N];I D[N];B init;
long long st[2][5],nodes;
int id,e,n,total;bool gen;
vector<U>roots;
void root(I x){
 // orient by nearest quotient modulo M
 I r=(x%M+M)%M;if(r>M/2)r-=M;I s=(x-r)/M;
 if(r&&s&&(r>0)!=(s>0))roots.push_back(norm(U{abs(s),abs(r)}));
}
void use(int i,int j,int k){
 if(!gen)return;
 for(auto [u,v]:{pair<int,int>{i,j},{j,k},{k,i}}){root(D[u]+D[v]);root(D[u]-D[v]);}
}
bool solve(B d,vector<int>Q){
 nodes++;
 while(!Q.empty()){
  int i=Q.back();Q.pop_back();int b=d.v[i];assert(b&&(b&(b-1))==0);
  for(auto [j,k]:H[i]){
   int h;
   if(!(d.v[j]&d.v[k]&b))continue;
   if(d.v[j]==b)h=k;else if(d.v[k]==b)h=j;else continue;
   use(i,j,k);if(!(d.v[h]^=b))return false;
   if(!(d.v[h]&(d.v[h]-1)))Q.push_back(h);
  }
 }
 int pick=-1,best=0;
 for(int i=0;i<total;i++)if(d.v[i]&(d.v[i]-1)){
  int x=H[i].size()+(d.v[i]==7?0:500);
  if(x>best)best=x,pick=i;
 }
 if(pick<0)return true;
 for(int s=d.v[pick];s;s&=s-1){
  d.v[pick]=s&-s;
  if(solve(d,{pick}))return true;
 }
 return false;
}
// open addressing index for up to 190 distinct positive differences
I K[1024];int J[1024],seen[1024],tick=0;
int find(I x,bool add=false){
 unsigned r=(x*0x9e3779b97f4a7c15ULL)>>54;
 while(seen[r]==tick&&K[r]!=x)r=(r+1)&1023;
 if(seen[r]==tick)return J[r];
 if(!add)return -1;
 assert(total<N);seen[r]=tick;K[r]=x;D[total]=x;init.v[total]=7;return J[r]=total++;
}
bool forced(int&at,int&end){
 for(int i=at;i<end;i++)for(int j=0;j<i;j++)if(init.v[i]==init.v[j]){
  int k=find(D[i]+D[j]);
  if(k>=0&&init.v[k]==init.v[j]){use(i,j,k);return false;}
 }
 return true;
}
bool trial(I u,I v,I p){
 total=0;tick++;
 auto&r=R[id];I A[10],Y[9];
 if(!gen){
  if(p<=0)return false;
  I prev=0;for(int i=0;i<9;i++){
   I y=r.a[i][0]*u+r.a[i][1]*v;if(y<=prev)return false;prev=y;
  }
 }
 for(int i=0;i<10;i++)A[i]=E[e][i]*p;
 for(int i=0;i<9;i++)Y[i]=r.a[i][0]*u+r.a[i][1]*v;
 auto claim=[&](I d,int b)->bool{
  if(!d)return false;
  return init.v[find(abs(d),true)]&=b;
 };
 for(int x:E[e])if(!claim(x*p,1))return false;
 for(int x:{1,2,4,8})if(!claim(x*p,2))return false;
 if(e&&!claim(11*p,2))return false;
 for(int x:{3,5,6,7})if(!claim(x*p,4))return false;
 for(auto y:Y)if(!claim(y,4))return false;
 int k=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)if(!claim(Y[j]-Y[i],1<<(r.w[k++]-'0')))return false;
 int start=0;if(!forced(start,total))return false;
 const int fixed=total;
 for(I x:A)for(I y:Y){
  if(x==y)return false;
  find(abs(x-y),true);
 }
 for(int i=0;i<total;i++)H[i].clear();
 for(int i=0;i<total;i++)for(int j=0;j<i;j++){
  if(!(init.v[i]&init.v[j]))continue;
  int k=find(D[i]+D[j]);
  if(k>=0&&(init.v[i]&init.v[j]&init.v[k])){
   H[i].emplace_back(j,k);H[j].emplace_back(i,k);H[k].emplace_back(i,j);
  }
 }
 vector<int>Q;for(int j=0;j<fixed;j++)Q.push_back(j);
 return solve(init,Q);
}
int main(int argc,char**argv){
 ifstream f(argv[1]);Row r;
 while(f>>r.n>>r.w){
  for(auto&t:r.a){t[1]=0;f>>t[0];if(r.n==2)f>>t[1];}assert(f);R.push_back(r);
 }
 int old=-1;set<V>U;long long C=0;
 while(cin>>id>>e>>n){
  if(id*2+e!=old){assert(id*2+e>old);U.clear();old=id*2+e;}
  I a,b,d;cin>>a>>b>>d;assert(cin);
  vector<V>rays;
  if(n==2){
   st[e][0]++;gen=true;roots.clear();
   // At all generic positions each coefficient is bounded by M/20.
   assert(abs(a)*20<M/20&&abs(b)*20<M/20);
   for(auto v:R[id].a)for(auto x:v)assert(abs(x*d)<M/20);
   if(trial(d,d*M,a+b*M)){cout<<"OPEN "<<id<<' '<<e<<' '<<a<<' '<<b<<' '<<d<<endl;st[e][1]++;continue;}
   sort(roots.begin(),roots.end());roots.erase(unique(roots.begin(),roots.end()),roots.end());
   for(auto [u,v]:roots)if(a*u+b*v>0)rays.push_back(norm(V{d*u,d*v,a*u+b*v}));
  }
  if(n==1)rays.push_back({d,0,a});
  if(n==3)rays.push_back({a,b,d});
  gen=false;
  for(auto q:rays)if(U.insert(q).second){
   auto [u,v,p]=q;st[e][2]++;
   if(trial(u,v,p)){
    st[e][3]++;cout<<"N "<<id<<' '<<e<<' '<<u<<' '<<v<<' '<<p<<endl;
   }
  }
  if(++C%100000==0)cerr<<C<<" "<<id<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 for(int c=0;c<2;c++){cerr<<c;for(auto k:st[c])cerr<<" "<<k;cerr<<endl;}
}
