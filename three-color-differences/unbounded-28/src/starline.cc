// Five dyads. Contact equations projected onto families with two free
// positive parameters. No assumptions on scale size; emit any family
// where the number of identically possible contacts reaches 13.
#include <bits/stdc++.h>
using namespace std;
using I=long long;using V=array<I,5>;using W=array<I,2>;
template<class T>T norm(T t){I g=0;for(auto x:t)g=gcd(g,x);if(g)for(auto&x:t)x/=g;return t;}
template<class T>T sub(T a,T b){for(size_t i=0;i<a.size();i++)a[i]-=b[i];return a;}
template<class T>T mul(T a,I t){for(auto&v:a)v*=t;return a;}
template<class T>bool positive(const T&a){for(auto x:a)if(x>0)return true;return false;}
template<class T>bool mixed(const T&a){return positive(a)&&positive(mul(a,-1));}
struct Contact{V z;int u,v;};
struct Row{V t;vector<Contact> cs;};
vector<Row>R;
void input(){
 int n;cin>>n;R.resize(n);
 for(auto&r:R){
  for(I&x:r.t)cin>>x;
  int k;cin>>k;r.cs.resize(k);
  for(auto&c:r.cs){for(I&x:c.z)cin>>x;cin>>c.u>>c.v;}
 }
 assert(cin);
}
#ifdef FOUR
constexpr int GOAL=4;
const string w="011112222111122220221122221122022112211011010";
#else
constexpr int GOAL=8;
const string w="011112222111122220221122221122022112211011110";
#endif
template<class T>int uniqcount(vector<T>&Y){sort(Y.begin(),Y.end());Y.erase(unique(Y.begin(),Y.end()),Y.end());return Y.size();}
long long n2=0,nf=0,high=0,realn=0,success=0;
set<V>allT;
bool avoid(V t,vector<I>&cand){
 sort(cand.begin(),cand.end());cand.erase(unique(cand.begin(),cand.end()),cand.end());
 int count=0;
 for(I y:cand){
  if(y<=0)continue;
  bool go=true;
  for(auto x:t)if(y==2*x||y==4*x||y==6*x){go=false;break;}
  if(go)count++;
 }
 return count<GOAL;
}
bool valid(V t){
 I A[10];for(int i=0;i<10;i++)A[i]=t[i/2]*(1+i%2);
 map<I,int>P;
 for(I a:A)P[a]=0;
 if(P.size()<10)return false;
 int k=0;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
  I d=abs(A[i]-A[j]);int c=w[k++]-'0';
  if(P.count(d)&&P[d]!=c)return false;
  P[d]=c;
 }
 for(auto [x,c]:P)for(auto [y,d]:P)if(x<y&&c==d&&P.count(x+y)&&P[x+y]==c)return false;
 return true;
}
void test(V t){
 realn++;
 if(!valid(t))return;
 vector<I>Y;for(auto&r:R)if(inner_product(t.begin(),t.end(),r.t.begin(),0LL)==0)
  for(auto&c:r.cs)Y.push_back(inner_product(t.begin(),t.end(),c.z.begin(),0LL));
 if(!avoid(t,Y)){allT.insert(t);success++;}
}
struct Plane{
 V a,b;
 W eval(const V&z)const{
  W v{};for(int j=0;j<5;j++){v[0]+=a[j]*z[j];v[1]+=b[j]*z[j];}
  return v;
 }
 bool use(const W&z)const{
  if(!positive(z))return false;
  for(int i=0;i<5;i++)for(int c:{2,4,6})if(z[0]==c*a[i]&&z[1]==c*b[i])return false;
  return true;
 }
 void solve()const{
  n2++;
  vector<W>Y;vector<pair<W,int>>T;
  for(int j=0;j<5;j++)if(a[j]<=0&&b[j]<=0)return;
  for(auto&r:R){
   W v=eval(r.t);
   if(v==W{}){
    for(auto&p:r.cs){W z=eval(p.z);if(use(z))Y.push_back(z);}
   }else if(mixed(v)){
    W root=norm(W{abs(v[1]),abs(v[0])});T.push_back({root,(int)r.cs.size()});
   }
  }
  int k=uniqcount(Y);
  if(k>=GOAL){
   high++;cout<<"P";for(auto t:{a,b})for(I x:t)cout<<' '<<x;cout<<'\n';return;
  }
  sort(T.begin(),T.end());nf+=T.size();
  for(int i=0;i<(int)T.size();){
   W v=T[i].first;int count=k;
   while(i<(int)T.size()&&v==T[i].first){count+=T[i].second;i++;}
   if(count<GOAL)continue;
   V t;for(int j=0;j<5;j++)t[j]=v[0]*a[j]+v[1]*b[j];
   if(*min_element(t.begin(),t.end())>0)test(norm(t));
  }
 }
};
#ifndef EMBED
int main(int argc,char**argv){
 input();ifstream f(argv[1]);string line;
 while(getline(f,line))if(!line.empty()&&line[0]=='T'){
  istringstream s(line.substr(1));Plane p{};
  for(int j=0;j<4;j++)s>>p.a[j];assert(s);p.b[4]=1;p.solve();
 }
 cerr<<n2<<" "<<nf<<" "<<high<<" "<<realn<<" "<<success<<" "<<allT.size()<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 for(auto&t:allT){cout<<"N";for(auto x:t)cout<<" "<<x;cout<<"\n";}
}
#endif
