// All rank-two intersections of guard equations for three dyadic rays.
// Output candidate scales requiring further numerical verification.
#include <bits/stdc++.h>
using namespace std;
using V=array<int,3>;using W=uint64_t;using Mask=bitset<135>;
struct Row{V v;Mask extra;vector<pair<int,int>> links;};
struct Rec{V v;int n;bool operator<(const Rec&o)const{return v<o.v||(v==o.v&&n<o.n);}};
V cross(V a,V b){
 V p;for(int i=0;i<3;i++)p[i]=a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3];
 if(p[0]<0)for(int&x:p)x=-x;
 if(*min_element(p.begin(),p.end())<=0)return {0,0,0};
 int d=gcd(p[0],gcd(p[1],p[2]));for(int&x:p)x/=d;return p;
}
struct State{
 W adj[64];int n;
 int color(W u){
  int count=0;
  while(u){
   W r=u;count++;
   while(r){
    int x=__builtin_ctzll(r);
    u^=W(1)<<x;r&=u&~adj[x];
   }
  }
  return count;
 }
 bool has(W v,int k){
  if(k<=0)return true;
  while(__builtin_popcountll(v)>=k&&color(v)>=k){
   int t=__builtin_ctzll(v);
   if(has(v&adj[t],k-1))return true;
   v^=W(1)<<t;
  }
  return false;
 }
};
string w;V L;Mask base;
bool fit(V t){
 int A[10],n=0;
 for(int i=0;i<3;i++)for(int j=0;j<L[i];j++)A[n++]=t[i]*(2<<j);
 assert(n==10);
 pair<int,int> P[55];int c=0;
 for(auto x:A)P[c++]={x,0};
 int r=0;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
  int d=abs(A[i]-A[j]);if(!d)return false;
  P[c++]={d,w[r++]-'0'};
 }
 sort(P,P+c);
 for(int i=1;i<c;i++)if(P[i].first==P[i-1].first&&P[i].second!=P[i-1].second)return false;
 c=unique(P,P+c)-P;
 for(int i=0;i<c;i++){
  int k=i+2;
  for(int j=i+1;j<c;j++)if(P[j].second==P[i].second){
   int d=P[i].first+P[j].first;while(k<c&&P[k].first<d)k++;
   if(k==c)break;
   if(P[k].first==d&&P[k].second==P[i].second)return false;
  }
 }
 return true;
}
int main(){
 int n;cin>>n;assert(n==3);for(int&i:L)cin>>i;
 cin>>w;assert(w.size()==45);
 State F{};cin>>F.n;assert(F.n>0&&F.n<63);
 int where[135];fill(where,where+135,-1);
 for(int i=0;i<F.n;i++){int x;cin>>x;where[x]=i;base.set(x);}
 for(int i=0;i<F.n;i++){
  cin>>n;
  while(n--){int v;cin>>v;assert(where[v]>=0&&where[v]!=i);F.adj[i]|=W(1)<<where[v];}
 }
 int m;cin>>m;vector<Row>B(m);
 for(auto&b:B){
  for(int&x:b.v)cin>>x;
  cin>>n;while(n--){int x;cin>>x;b.extra.set(x);}
  cin>>n;while(n--){int x,y;cin>>x>>y;assert(where[x]>=0&&where[y]>=0);b.links.emplace_back(where[x],where[y]);}
  string status;int need;cin>>status>>need;assert(cin);
 }
 vector<Rec> T;
 // Any line (positive ray) lying on two distinct guard planes is the
 // cross product of the two normals. Record each index which has a
 // nonparallel partner. For a group with two distinct planes this
 // recovers every incident plane, including a duplicate if present.
 for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){
  V v=cross(B[i].v,B[j].v);if(!v[0])continue;
  T.push_back({v,i});T.push_back({v,j});
 }
 sort(T.begin(),T.end());int lines=0,heavy=0,valid=0;
 W mask=(W(1)<<F.n)-1;
 int target=15;
 assert(!F.has(mask,target));
 for(int i=0;i<(int)T.size();){
  V t=T[i].v;lines++;
  Mask extra;State f=F;
  while(i<(int)T.size()&&T[i].v==t){
   const Row&r=B[T[i].n];extra|=r.extra;
   for(auto [x,y]:r.links){f.adj[x]|=W(1)<<y;f.adj[y]|=W(1)<<x;}
   i++;
  }
  if(!f.has(mask,target-(int)extra.count()))continue;
  heavy++;
  if(!fit(t))continue;
  valid++;
  cout<<t[0]<<' '<<t[1]<<' '<<t[2]<<' ';
  auto I=extra|base;
  for(int j=0;j<135;j++)if(I[j])cout<<j<<' ';
  cout<<'\n';
 }
 cerr<<m<<" "<<T.size()<<" "<<lines<<" "<<heavy<<" "<<valid<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
