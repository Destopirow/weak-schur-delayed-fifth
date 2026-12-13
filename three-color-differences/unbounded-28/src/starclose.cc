// Formal weak-colouring test on two- and three-parameter flats,
// collecting all equalities relevant to applied weak triples.
#define main flat_main
#include "starflat.cc"
#undef main
using Bits=bitset<135>;
using Key=array<I,10>;
set<Key>cache;
vector<array<int,5>>group;
void initgroup(){
 array<int,5>p={0,1,2,3,4};int k=0;char e[5][5]{};
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++,k++)if(!(i%2)&&!(j%2))e[i/2][j/2]=e[j/2][i/2]=w[k];
 do{
  bool ok=true;
#ifndef FOUR
  bool flip=e[p[0]][p[1]]!=e[0][1];
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if((e[p[i]][p[j]]!=e[i][j])!=flip)ok=false;
#else
  if(p!=array<int,5>{0,1,2,3,4})ok=false;
#endif
  if(ok)group.push_back(p);
 }while(next_permutation(p.begin(),p.end()));
}
V canon(V t){
 V h=t;
 for(auto p:group){
  if(t[p[0]]>h[0])continue;
  V v;for(int j=0;j<5;j++)v[j]=t[p[j]];h=min(h,v);
 }
 return h;
}
Key key(const B&b){
 assert(b.size()==2);Key best;best.fill(LLONG_MAX);
 for(auto p:group){
  Key a;int k=0;
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)a[k++]=b[0][p[i]]*b[1][p[j]]-b[1][p[i]]*b[0][p[j]];
  a=norm(a);for(I x:a)if(x){if(x<0)for(auto&v:a)v=-v;break;}
  best=min(best,a);
 }
 return best;
}
long long statis[4][9]{},passes=0,open=0;
I rad,A[10];int dim;
struct Mark{I z,x,y;int c;};Mark marks[135];
vector<V>exc;
void root(I x){
 V r{};for(int j=0;j<dim;j++){
  I t=x%rad;if(t>=rad/2)t-=rad;if(t< -rad/2)t+=rad;r[j]=t;x=(x-t)/rad;
 }
 assert(!x);
 if(mixed(r))exc.push_back(norm(orient(r)));
}
void clash(I x,I y,I z){
 if(dim==1)return;
 for(auto [a,b]:{pair<I,I>{x,y},{y,z},{z,x}})root(a+b),root(a-b);
}
struct Entry{I d;int fixed,block;I first[3],second[3];};
constexpr int SZ=8192;
Entry T[SZ];int tick,seen[SZ],L[80],nl;
int idx(I x,bool add=false){
 unsigned i=(x*0x9e3779b97f4a7c15ULL)>>51;
 while(seen[i]==tick&&T[i].d!=x)i=(i+1)&(SZ-1);
 if(seen[i]==tick)return i;
 if(!add)return -1;
 seen[i]=tick;T[i]={};T[i].d=x;return i;
}
bool setup(const B&b){
 tick++;nl=0;dim=b.size();rad=dim==3?1000000:1000000000;
 auto claim=[&](I x,int c){
  if(!x)return false;
  int k=idx(abs(x),true);if(!T[k].fixed){L[nl++]=k;T[k].fixed=c;}
  return T[k].fixed==c;
 };
 for(int i=0;i<5;i++){
  I t=0;for(int j=dim-1;j>=0;j--){
   assert(dim==1||abs(b[j][i])*100<rad);t=t*rad+b[j][i];
  }
  A[2*i]=2*t;A[2*i+1]=4*t;
 }
 for(I a:A)if(!claim(a,1))return false;
 int k=0;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
  int c=1<<(w[k/3]-'0');I x=A[i],y=A[j];
  if(!claim(x-y,c))return false;
  for(I z:{(x+y)/2,2*x-y,2*y-x})marks[k++]={z,x,y,c};
 }
 for(int i=0;i<nl;i++)for(int j=0;j<i;j++){
  auto&r=T[L[i]];auto&s=T[L[j]];
  if(r.fixed!=s.fixed)continue;
  int c=r.fixed,h=__builtin_ctz(c);
  for(I z:{r.d+s.d,abs(r.d-s.d)}){
   if(z==r.d||z==s.d)continue;
   auto&t=T[idx(z,true)];
   if(t.fixed==c){clash(r.d,s.d,z);return false;}
   t.block|=c;t.first[h]=r.d;t.second[h]=s.d;
  }
 }
 return true;
}
struct State{unsigned char a[24]{};};
struct CSP{
 int n=0;I D[24];State S;
 bool add(I x,int c){
  if(!x)return false;
  x=abs(x);int k=idx(x);
  if(k>=0&&T[k].fixed)return T[k].fixed&c;
  for(int i=0;i<n;i++)if(D[i]==x)return (S.a[i]&=c)!=0;
  D[n]=x;
  if(k>=0){
   auto&r=T[k];
   for(int q=c&r.block;q;q&=q-1){
    int j=__builtin_ctz(q);clash(x,r.first[j],r.second[j]);
   }
   c&=~r.block;
  }
  S.a[n++]=c;return c;
 }
 bool extend(int n){
  auto [z,x,y,c]=marks[n];if((dim==1&&z<=0)||!add(z,6))return false;
  // Witness distances first; all remaining variable distances unrestricted.
  if(!add(z-x,c)||!add(z-y,c))return false;
  for(I v:A)if(v!=x&&v!=y&&!add(z-v,7))return false;
  return true;
 }
 struct E{int i,j,c;I z;};struct Tri{int i,j,k;};
 E edges[600];Tri tri[300];int ne=0,nt=0;
 bool dfs(State s){
  int pick=-1;bool change=true;
  while(change){
   change=false;pick=-1;
   for(int h=0;h<ne;h++){
    auto [i,j,c,z]=edges[h];if(!(s.a[i]&s.a[j]&c))continue;
    if(s.a[i]==c||s.a[j]==c){
     int k=s.a[i]==c?j:i;clash(D[i],D[j],z);
     if(!(s.a[k]^=c))return false;
     change=true;
    }else pick=i;
   }
   for(int h=0;h<nt;h++){
    auto [i,j,k]=tri[h];int m=s.a[i]&s.a[j]&s.a[k];if(!m)continue;
    int q=(s.a[i]==m)+(s.a[j]==m)+(s.a[k]==m);
    if(m&(m-1)){pick=i;continue;}
    int v=s.a[i]!=m?i:s.a[j]!=m?j:k;
    if(q<2)pick=v;
    else{clash(D[i],D[j],D[k]);if(!(s.a[v]^=m))return false;change=true;}
   }
  }
  if(pick<0)return true;
  assert(s.a[pick]&(s.a[pick]-1));
  for(int m=s.a[pick];m;m&=m-1){s.a[pick]=m&-m;if(dfs(s))return true;}
  return false;
 }
 bool check(int i,int j){
  if(!extend(i))return false;
  if(j>=0&&(!extend(j)||!add(marks[i].z-marks[j].z,7)))return false;
  for(int u=0;u<n;u++)for(int v=0;v<u;v++){
   int m=S.a[u]&S.a[v];if(!m)continue;
   I x=D[u],y=D[v];
   for(I z:{x+y,abs(x-y)})if(z!=x&&z!=y){
    int k=idx(z);if(k>=0&&(T[k].fixed&m))edges[ne++]={u,v,T[k].fixed,z};
   }
   for(int k=0;k<n;k++)if(x+y==D[k]&&(S.a[k]&m))tri[nt++]={u,v,k};
  }
  return dfs(S);
 }
};
Bits graph[135];
bool reaches(Bits s,int k){
 if(k<=0)return true;
 if((int)s.count()<k)return false;
 Bits r=s;int j=0;
 while(r.any()&&j<k){
  Bits t=r;j++;
  while(t.any()){int x=t._Find_first();r.reset(x);t&=r&~graph[x];}
 }
 if(j<k)return false;
 while((int)s.count()>=k){int x=s._Find_first();s.reset(x);if(reaches(s&graph[x],k-1))return true;}
 return false;
}
bool check(int i,int j=-1){
 CSP m;
 return m.check(i,j);
}
void emit(V t,bool raw){
 t=norm(t);
 if(!raw){
  if(*min_element(t.begin(),t.end())<=0||!valid(t))return;
 }
 t=canon(t);
 for(int j=0;j<5;j++)cout<<t[j]<<(j==4?'\n':' ');
 passes++;
}
void visit(B b){
 int d=b.size();statis[d][0]++;
 if(d==2&&!cache.insert(key(b)).second)return;
 statis[d][1]++;
 set<V>avoid;if(!base(b,avoid))return;
 statis[d][2]++;
 exc.clear();
 vector<V>follow;
 if(!setup(b)){statis[d][3]++;follow=exc;}
 else{
  map<V,int>hits;Bits U;
  for(int i=0;i<135;i++){
   exc.clear();graph[i].reset();
   if(check(i))U.set(i);
   else{uniqcount(exc);for(auto v:exc)hits[v]++;}
  }
  int k=U.count();
  if(k>=18){
   statis[d][4]++;
   for(int i=U._Find_first();i<135;i=U._Find_next(i))
    for(int j=U._Find_next(i);j<135;j=U._Find_next(j)){
     exc.clear();
     if(check(i,j)){graph[i].set(j);graph[j].set(i);}
     else{uniqcount(exc);for(auto v:exc)hits[v]++;}
    }
   if(reaches(U,18)){
    cerr<<"OPEN "<<d;for(auto v:b)for(auto x:v)cerr<<" "<<x;cerr<<endl;open++;return;
   }
  }
  for(auto&[v,n]:hits)if(d>2||k+n>=18)follow.push_back(v);
 }
 uniqcount(follow);statis[d][5]+=follow.size();
 for(auto v:follow){
  auto t=reduce(b,v);
  if(d==2)emit(t[0],false);else visit(t);
 }
}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);initgroup();
 string tag;long long n=0;
 while(cin>>tag){
  int d=2;if(tag=="OPEN")cin>>d;else if(tag=="N")d=1;else assert(tag=="P");
  B b(d);for(auto&v:b)for(auto&x:v)cin>>x;assert(cin);
#ifdef FOUR
  for(auto&v:b)assert(v[4]==4*v[3]);
#endif
  if(d==1)emit(b[0],true);else visit(b);
  if(++n%5000==0&&d>1)cerr<<n<<" "<<cache.size()<<" "<<passes<<" "<<open<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 for(int d=2;d<=3;d++){cerr<<d<<":";for(auto x:statis[d])cerr<<" "<<x;cerr<<endl;}
 cerr<<"end "<<n<<" "<<passes<<" "<<open<<" "<<group.size()<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
