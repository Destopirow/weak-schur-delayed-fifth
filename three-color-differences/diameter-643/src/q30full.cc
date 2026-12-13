// Exact covers at diameter at most 643, for 30 selected points.
// The mode gives the numbers of E packets on each side, or -1 for two singleton Q packets and no E.
#include <bits/stdc++.h>
using namespace std;
constexpr int MAXM=651;
int M,lim=30;
struct Signature{unsigned long long sum,xors;int mod;
 bool operator==(const Signature&B)const{return sum==B.sum&&xors==B.xors&&mod==B.mod;}
};
using ll=unsigned long long;
struct Hash{size_t operator()(const Signature&A)const{return A.sum*447201313119729827ULL+A.xors+173839LL*A.mod;}};
Signature sig[MAXM+1];
void pre(){
 mt19937_64 rng(777);
 for(int x=0;x<M;x++)sig[x]={0,0,0};
 for(int i=0;i<M;i++){
  if(sig[i].mod)continue;
  vector<int>v;int x=i;
  while(!sig[x].mod){v.push_back(x);sig[x].mod=-1;x=2*x%M;}
  if(sig[x].mod==-1){
   int k=v.end()-find(v.begin(),v.end(),x);
   ll z=rng()|1ULL;
   sig[x]=k%2?Signature{0,z,1}:Signature{z,0,1};
  }
  while(!v.empty()){
   int y=v.back();v.pop_back();int k=2*y%M;
   sig[y]={-sig[k].sum,sig[k].xors,1};
  }
 }
 sig[M]=sig[0];
 for(int x=0;x<=M;x++)assert(sig[x].sum+sig[2*x%M].sum==0&&sig[x].xors==sig[2*x%M].xors);
}
vector<vector<int>> rays;
struct Packet{int n=0,type=0;int v[10];Signature sign[2]={};};
vector<Packet>P;
struct Bucket{vector<int> all;unordered_map<int,vector<int>> ats;};
unordered_map<Signature,Bucket,Hash> table;
Bucket* bucket;
int countat(int x){auto it=bucket->ats.find(x);return it==bucket->ats.end()?0:it->second.size();}
vector<int> indexat[2][MAXM];
bool onlysingle;int mode,mxpk,nE[2],curE[2][2];
struct State{
 int n=0,got[2]={-1,-1};int v[32];
 unsigned char in[MAXM]={};
};
long long visits,sub,leaves,prim,dense,caps;
int selected[2];bool verbose;
inline int cv(int x,int side){return side?M-x:x;}
inline bool add(State& s,int x,int side){
 if(!s.in[x]){if(s.n==lim)return false;s.v[s.n++]=x;}
 if(s.in[x]&(2<<side))return false;
 s.in[x]|=1|(2<<side);return true;
}
inline void undo(State&s,int old,int x,int y,int side){
 s.in[x]&=~(2<<side);s.in[y]&=~(2<<side);
 while(s.n>old)s.in[s.v[--s.n]]=0;
}
bool assign(State&s,int pk,int side){
 auto&p=P[pk];int n=s.n;
 for(int i=0;i<p.n;i++){
  int x=cv(p.v[i],side);
  if(!add(s,x,side)){
   for(int j=0;j<i;j++)s.in[cv(p.v[j],side)]&=~(2<<side);
   while(s.n>n)s.in[s.v[--s.n]]=0;
   return false;
  }
 }
 s.got[side]=pk;return true;
}
void unassign(State&s,int pk,int side,int old){
 auto&p=P[pk];for(int i=0;i<p.n;i++)s.in[cv(p.v[i],side)]&=~(2<<side);
 while(s.n>old)s.in[s.v[--s.n]]=0;
 s.got[side]=-1;
}
#include "qew.inc"
void record(State&s){
 ++leaves;
 int g=M;
 for(int i=0;i<s.n;i++)g=gcd(g,s.v[i]);if(g!=1)return;++prim;
 Palette painter;
 if(!painter.check(s))return;
 ++caps;
 if(verbose){
  vector<int>X(s.v,s.v+s.n);sort(X.begin(),X.end());
  cout<<"C "<<M<<" "<<s.got[0]<<" "<<s.got[1];for(int x:X)cout<<" "<<x;cout<<"\n";
 }
}
void visit(State& s){
 ++visits;
 int bx=-1,bs=-1,bc=INT_MAX,b0=-1,b1=-1;
 for(int j=0;j<s.n;j++){
  int x=s.v[j];if(s.in[x]==7)continue;
  int side=!!(s.in[x]&2);assert(s.in[x]==(side?3:5));
  int d=cv(x,side);assert(d>0);
  int e=2*d<=M?cv(2*d,side):-1,f=d%2==0?cv(d/2,side):-1;
  if(e>=0&&((s.in[e]&(2<<side))||(!s.in[e]&&s.n==lim)))e=-1;
  if(f>=0&&((s.in[f]&(2<<side))||(!s.in[f]&&s.n==lim)))f=-1;
  int c=(e>=0)+(f>=0);
  if(s.got[side]<0)c+=countat(x);
  if(!c)return;
  if(c<bc){bc=c;bx=x;bs=side;b0=e;b1=f;}
 }
 if(bx<0){
  if(s.got[1]<0){
   for(int pk:bucket->all){
    if(P[pk].n+s.n>lim)continue;
    int n=s.n;if(assign(s,pk,1)){visit(s);unassign(s,pk,1,n);}
   }
  }else if(s.n==lim)record(s);
  else if(s.n==lim-2&&M%3==0&&!s.in[M/3]&&!s.in[2*M/3]){
   int n=s.n;for(int x:{M/3,2*M/3}){s.v[s.n++]=x;s.in[x]=7;}record(s);
   while(s.n>n)s.in[s.v[--s.n]]=0;
  }
  return;
 }
 for(int y:{b0,b1})if(y>=0){
  int n=s.n;bool ok=add(s,bx,bs)&&add(s,y,bs);assert(ok);visit(s);undo(s,n,bx,y,bs);
 }
 if(s.got[bs]<0){
  assert(bs==1);
  auto it=bucket->ats.find(bx);if(it==bucket->ats.end())return;for(int pk:it->second){
   int n=s.n;if(assign(s,pk,bs)){++sub;visit(s);unassign(s,pk,bs,n);}
  }
 }
}
void make(vector<int> w,int type){
 Packet p;p.n=w.size();p.type=type;
 sort(w.begin(),w.end());if(adjacent_find(w.begin(),w.end())!=w.end())return;
 for(int i=0;i<p.n;i++){
  int x=w[i];assert(x>0&&x<=M);p.v[i]=x;
  for(int s=0;s<2;s++){
   int z=cv(x,s);
   p.sign[s].sum+=sig[z].sum;p.sign[s].xors^=sig[z].xors;p.sign[s].mod=(p.sign[s].mod+(s?2:1)*x)%3;
  }
 }
 if(type==10){P.push_back(p);return;}for(int i=0;i<p.n;i++)indexat[0][p.v[i]].push_back(P.size());
 auto& b=table[p.sign[1]];
 b.all.push_back(P.size());
 for(int i=0;i<p.n;i++)b.ats[M-p.v[i]].push_back(P.size());
 P.push_back(p);
}
bool need(State&s,int side,int x){
 if(s.in[x]&(2<<side))return false;
 int d=cv(x,side);
 if(2*d<=M&&!(s.in[cv(2*d,side)]&(2<<side)))return false;
 if(d%2==0&&!(s.in[cv(d/2,side)]&(2<<side)))return false;
 return true;
}
bool holes(State&s,int side,int& singles){
 singles=0;int must=0;
 for(int i=0;i<s.n;i++){
  int x=s.v[i];if(s.in[x]&(2<<side))continue;
  int d=cv(x,side);bool impossible=true;
  if(2*d<=M){int a=cv(2*d,side);if(!(s.in[a]&(2<<side))){impossible=false;if(s.in[a])continue;}}
  if(d%2==0){int a=cv(d/2,side);if(!(s.in[a]&(2<<side))){impossible=false;if(s.in[a])continue;}}
  ++singles;must+=impossible;
 }
 return must<=9&&singles+s.n<=39;
}
void checkE(State&s,const Signature&ES){
 int a,b;if(!holes(s,0,a)||!holes(s,1,b))return;
 vector<int>*list=nullptr;
 for(int j=0;j<s.n;j++){
  int x=s.v[j];if(!need(s,0,x))continue;
  if(!list||list->size()>indexat[0][x].size())list=&indexat[0][x];
 }
 int end=list?list->size():mxpk;
 for(int k=0;k<end;k++){
  int pk=list?(*list)[k]:k;
  if(mode==0&&!onlysingle&&pk<M)continue;
  auto&p=P[pk];
  int hits=0;bool fail=false;
  for(int i=0;i<p.n;i++){
   int x=p.v[i];
   if(s.in[x]&2){fail=true;break;}
   hits+=!!s.in[x];
  }
  if(fail||s.n+a+p.n-2*hits>30)continue;
  Signature S=p.sign[0];S.sum+=ES.sum;S.xors^=ES.xors;
  auto it=table.find(S);if(it==table.end())continue;bucket=&it->second;
  int old=s.n;
  if(assign(s,pk,0)){
   bool ok=true;
   for(int i=0;i<old;i++)if(need(s,0,s.v[i])){ok=false;break;}
   if(ok&&holes(s,1,b))visit(s);
   unassign(s,pk,0,old);
  }
 }
}
void recurseE(State&s,int side,int idx,Signature ES){
 if(side==2){checkE(s,ES);return;}
 if(idx==nE[side]){recurseE(s,side+1,0,ES);return;}
 for(int i=idx?curE[side][idx-1]+1:mxpk;i<(int)P.size();i++){
  auto&p=P[i];int old=s.n;
  if(!assign(s,i,side))continue;
  s.got[side]=-1;curE[side][idx]=i;
  Signature G=ES;G.xors^=p.sign[side].xors;G.sum+=side?-p.sign[side].sum:p.sign[side].sum;
  assert(p.sign[side].mod==0);
  recurseE(s,side,idx+1,G);
  unassign(s,i,side,old);
 }
}
void solve(){
 auto start=clock();visits=sub=leaves=prim=dense=caps=0;P.clear();pre();table.clear();
 for(int i=0;i<=M;i++)for(int j=0;j<2;j++)indexat[j][i].clear();
 for(int i=1;i<=M;i++)make({i},1);
 if(!onlysingle)for(auto &r:rays)for(int d=1;d*r.back()<=M;d++){auto v=r;for(int&x:v)x*=d;make(v,2);}
 if(!onlysingle)for(vector<int> v:{vector<int>{0,1,2,3,4,5,6,7,8},vector<int>{0,6,8,10,11,12,14,16,22}}){
  for(int d=1;d*v.back()<M;d++)for(int a=1;a+d*v.back()<=M;a++){
   auto w=v;for(int&x:w)x=a+d*x;make(w,3);
  }
 }
 if(!onlysingle)for(int d=1;32*d<=M;d++)for(int i=1;i<=M;i++)make({i,4*d,8*d,10*d,16*d,21*d,32*d},4);
 mxpk=P.size();
 for(auto v:{vector<int>{9,10,11,12,13,14,15,16,17,18},vector<int>{9,10,12,13,14,15,16,17,18,20}})
  for(int d=1;d*v.back()<=M;d++){auto w=v;for(int&x:w)x*=d;make(w,10);}
 State s;add(s,0,0);add(s,M,1);
 nE[0]=mode/10;nE[1]=mode%10;
 assert(nE[1]<=nE[0]&&nE[0]<=2);
 recurseE(s,0,0,{0,0,0});
 cerr<<M<<" "<<P.size()<<" "<<visits<<" "<<sub<<" "<<leaves<<" "<<prim<<" "<<dense<<" "<<caps<<" "<<(clock()-start)*1./CLOCKS_PER_SEC<<endl;
}
int main(int argc,char **argv){
 ifstream in("out/pack-rays");int n;
 while(in>>n){vector<int>v(n);for(int&x:v)in>>x;rays.push_back(v);}
 assert(rays.size()==1892);
 mode=atoi(argv[3]);onlysingle=mode<0;if(onlysingle)mode=0;verbose=argc>=5;
 for(M=atoi(argv[1]);M<=atoi(argv[2]);M++)solve();
}
