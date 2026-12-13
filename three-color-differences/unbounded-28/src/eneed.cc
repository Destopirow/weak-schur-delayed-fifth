// Project mixed AP incidence demand on E versus a colour-2 nine-packet.
#include <bits/stdc++.h>
using namespace std;using I=long long;using V=array<I,3>;using U=array<I,2>;
template<class T>T norm(T x){I g=0;for(auto z:x)g=gcd(g,z);if(g)for(auto&z:x)z/=g;return x;}
const int E[2][10]={{9,10,11,12,13,14,15,16,17,18},{9,10,12,13,14,15,16,17,18,20}};
vector<pair<int,int>>G[2];map<array<int,3>,long long>C;
string w;U v[9];int n,id;
bool order(I u,I z){
 I p=0;
 for(auto x:v){I y=x[0]*u+x[1]*z;if(y<=p)return false;p=y;}
 return true;
}
bool positive(V l){
 // exists u,v>0 with lu+mv>0, Y ascending
 I a=0,b=1,c=1,d=0;U y{};
 for(int j=0;j<=9;j++){
  I r,s;if(j==9)r=l[0],s=l[1];else{r=v[j][0]-y[0];s=v[j][1]-y[1];y=v[j];}
  if(r<=0&&s<=0)return false;
  if(r>0&&s<0&&a*r < -s*b)a=-s,b=r;
  if(r<0&&s>0&&(-r)*c>s*d)c=s,d=-r;
 }
 return a*d<c*b;
}
void process(int e){
 int m=e?3:4;int h=9*m;vector<pair<int,int>>F;int k=0;
 for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)if(w[k++]=='0')F.emplace_back(i,j);
 int a=0;for(int s=0;s<512;s++)if(__builtin_popcount(s)>a){
  bool ok=true;for(auto [x,y]:F)if((s>>x&s>>y&1)){ok=false;break;}
  if(ok)a=__builtin_popcount(s);
 }
 assert(a<=4);int goal=h-2*m*a;
 map<V,int>P;
 auto add=[&](I x,I y,I d,int wt){
  if(x<=0&&y<=0)return;
  V q=norm(V{x,y,d});if(n==1||positive(q))P[q]+=wt;
 };
 for(auto x:v)for(auto [d,b]:G[e])add(2*x[0],2*x[1],d,b);
 for(auto [i,j]:F)for(int p=0;p<2*m;p++){
  I z=(e?12:10)+p;
  for(auto [u,t]:{pair<int,int>{1,1},{4,-2},{-2,4}})add(u*v[i][0]+t*v[j][0],u*v[i][1]+t*v[j][1],2*z,1);
 }
 C[{e,n,0}]+=P.size();
 vector<pair<V,int>>R;
 for(auto [r,b]:P){
  if(b>=goal){
   C[{e,n,1}]++;cout<<id<<' '<<e<<' '<<n<<' '<<r[0]<<' '<<r[1]<<' '<<r[2]<<'\n';
  }else if(n==2)R.push_back({r,b});
 }
 if(n==1)return;
 vector<pair<U,int>>T;T.reserve(R.size());
 for(int j=0;j<(int)R.size();j++){
  auto [p,b]=R[j];T.clear();
  for(int k=j+1;k<(int)R.size();k++){
   auto [q,g]=R[k];I x=p[0]*q[2]-q[0]*p[2],y=p[1]*q[2]-q[1]*p[2];
   if(!x||!y||((x>0)==(y>0)))continue;
   x=abs(x);y=abs(y);
   if(p[0]*y+p[1]*x<=0||!order(y,x))continue;
   T.push_back({norm(U{y,x}),g});
  }
  sort(T.begin(),T.end());
  for(int s=0;s<(int)T.size();){
   auto u=T[s].first;int wt=b;
   while(s<(int)T.size()&&T[s].first==u)wt+=T[s++].second;
   if(wt<goal)continue;
   auto r=norm(V{u[0]*p[2],u[1]*p[2],p[0]*u[0]+p[1]*u[1]});
   C[{e,n,2}]++;cout<<id<<' '<<e<<" 3 "<<r[0]<<' '<<r[1]<<' '<<r[2]<<'\n';
  }
 }
}
int main(){
 for(auto&g:G){int k;cin>>k;g.resize(k);for(auto&[a,b]:g)cin>>a>>b;}
 int N;cin>>N;
 for(id=0;id<N;id++){
  cin>>n>>w;for(auto&a:v){cin>>a[0];a[1]=0;if(n==2)cin>>a[1];}assert(cin);
  process(0);process(1);
  if(id%500==0)cerr<<id<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 for(auto [q,x]:C)cerr<<q[0]<<" "<<q[1]<<" "<<q[2]<<" : "<<x<<endl;
}
