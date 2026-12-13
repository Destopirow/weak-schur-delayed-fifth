// Residual affine flats from starbase, including rank 1 and 2.
#define EMBED
#include "starline.cc"
using B=vector<V>;
using D=array<I,3>;
V eval(const B&b,const V&r){
 V s{};
 for(int j=0;j<(int)b.size();j++)s[j]=inner_product(b[j].begin(),b[j].end(),r.begin(),0LL);
 return s;
}
V orient(V d){
 for(I x:d)if(x)return x>0?d:mul(d,-1);
 return d;
}
B reduce(const B&b,V e){
 e=norm(orient(e));assert(e!=V{});
 int j=0;while(!e[j])j++;I g=0;
 B t;for(int k=0;k<(int)b.size();k++)if(k!=j){
  V a=sub(mul(b[k],e[j]),mul(b[j],e[k]));
  for(I v:a)g=gcd(g,v);t.push_back(a);
 }
 if(g>1)for(auto&u:t)for(I&x:u)x/=g;
 return t;
}
bool base(const B&b,set<V>&avoid){
 V A[10]{};
 for(int i=0;i<10;i++){
  for(int j=0;j<(int)b.size();j++)A[i][j]=(1+i%2)*b[j][i/2];
  if(!positive(A[i]))return false;
  for(int k=0;k<i;k++)if(A[k]==A[i])return false;
  if(i%2==0)for(int c:{2,4,6})avoid.insert(mul(A[i],c));
 }
 map<V,char>P;for(auto a:A)P[orient(a)]='0';
 int k=0;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++,k++){
  V d=orient(sub(A[i],A[j]));
  auto p=P.emplace(d,w[k]);if(!p.second&&p.first->second!=w[k])return false;
 }
 return true;
}
struct Bucket{
 set<V>z;array<int,10>hits{};
};
long long n3=0,n4=0,skip=0,nh=0;
map<pair<int,int>,int>hist;
void solve(B b){
 int d=b.size();assert(2<=d&&d<=4);
 set<V>avoid;if(!base(b,avoid)){skip++;return;}
 if(d==2){Plane{b[0],b[1]}.solve();return;}
 if(d==4)n4++;else n3++;
 set<V>U;map<V,Bucket>G;
 for(auto&r:R){
  V e=eval(b,r.t);
  if(e==V{}){
   for(auto&c:r.cs){
    auto z=eval(b,c.z);
    if(positive(z)&&!avoid.count(z))U.insert(z);
   }
  }else if(mixed(e)){
   auto&g=G[norm(orient(e))];
   for(auto&c:r.cs){
    V z=eval(b,c.z);
    if(!positive(z)||avoid.count(z))continue;
    g.z.insert(z);g.hits[c.u]++;g.hits[c.v]++;
   }
  }
 }
 int k=U.size();hist[{d,k}]++;
 if(k>=GOAL){
  nh++;cout<<"OPEN "<<d;for(auto a:b)for(auto x:a)cout<<" "<<x;cout<<'\n';return;
 }
 if(d==4){
  #ifdef FOUR
  for(auto&[e,g]:G)if(!g.z.empty())solve(reduce(b,e));
  return;
#endif
  int h=(2*(GOAL-k)+9)/10;
  vector<pair<V,Bucket*>>rows;
  for(auto&[e,g]:G){
   if(*max_element(g.hits.begin(),g.hits.end())>=h)solve(reduce(b,e));
   else if(!g.z.empty())rows.push_back({e,&g});
  }
  if(h<=1)return;
  for(int i=0;i<(int)rows.size();i++){
   auto [s,v]=rows[i];auto b1=reduce(b,s);int p=0;while(!s[p])p++;
   for(int j=0;j<i;j++){
    auto [t,u]=rows[j];bool ok=false;
    for(int a=0;a<10;a++)if(v->hits[a]&&u->hits[a])ok=true;
    if(!ok)continue;
    V m{};for(int x=0,y=0;x<4;x++)if(x!=p)m[y++]=s[p]*t[x]-s[x]*t[p];
    if(mixed(m))solve(reduce(b1,m));
   }
  }
  return;
 }
 // d=3. If any single projected equation could already recover
 // enough contacts, examine the entire corresponding plane.
 struct Item{D e;int count;bool full;};
 vector<Item>rows;
 for(auto&[e,g]:G)if(!g.z.empty()){
  bool full=k+g.z.size()>=GOAL;
  if(full)solve(reduce(b,e));
  else rows.push_back({{e[0],e[1],e[2]},(int)g.z.size(),false});
 }
 // For each first active equation, sort intersections with all later
 // equations in the one remaining positive ratio.
 auto cmp=[](const pair<W,int>&x,const pair<W,int>&y){return x.first<y.first;};
 vector<pair<W,int>>T;T.reserve(rows.size());
 for(int i=0;i<(int)rows.size();i++){
  auto [e,q,unused]=rows[i];T.clear();
  int p=e[0]?0:1,u=p==0?1:0,v=2;
  for(int j=i+1;j<(int)rows.size();j++){
   auto&t=rows[j].e;
   I x=e[p]*t[u]-e[u]*t[p],y=e[p]*t[v]-e[v]*t[p];
   if(!x||!y||((x>0)==(y>0)))continue;
   x=abs(x);y=abs(y);
   I s=-e[u]*y-e[v]*x;if(s<=0)continue;
   I g=gcd(x,y);T.push_back({{y/g,x/g},rows[j].count});
  }
  sort(T.begin(),T.end(),cmp);
  for(int j=0;j<(int)T.size();){
   W a=T[j].first;int c=q+k;
   while(j<(int)T.size()&&T[j].first==a)c+=T[j++].second;
   if(c<GOAL)continue;
   I s=-e[u]*a[0]-e[v]*a[1];V t;
   for(int j=0;j<5;j++)t[j]=b[p][j]*s+(b[u][j]*a[0]+b[v][j]*a[1])*e[p];
   if(*min_element(t.begin(),t.end())>0)test(norm(t));
  }
 }
}
int main(int argc,char**argv){
 input();ifstream f(argv[1]);string line;int low=atoi(argv[2]),up=atoi(argv[3]),l=0;
 #ifdef FOUR
 B ini(4);for(int i=0;i<4;i++)ini[i][i]=1;ini[3][4]=4;
 solve(ini);
#else
 while(getline(f,line))if(!line.empty()&&line[0]=='S'){
  if(l<low||l>=up){l++;continue;}l++;
  istringstream s(line.substr(1));B b(5);for(int i=0;i<5;i++)b[i][i]=1;
  int k;s>>k;
  for(int j=0;j<k;j++){V a{};for(int i=0;i<(argc>4?5:4);i++)s>>a[i];b=reduce(b,eval(b,a));}
  assert(s);solve(b);
  if(l<=14||l%200==0)cerr<<l<<" "<<n4<<" "<<n3<<" "<<n2<<" "<<skip<<" "<<realn<<" "<<allT.size()<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
#endif
 cerr<<"final "<<n4<<" "<<n3<<" "<<n2<<" "<<skip<<" "<<nh<<" "<<high<<" "<<realn<<" "<<success<<" "<<allT.size()<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 for(auto [e,n]:hist)cerr<<e.first<<":"<<e.second<<"="<<n<<" ";cerr<<endl;
 for(auto&t:allT){cout<<"N";for(auto x:t)cout<<" "<<x;cout<<"\n";}
}
