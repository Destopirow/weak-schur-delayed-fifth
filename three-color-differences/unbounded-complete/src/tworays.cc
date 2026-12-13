// Exact pair arrangement, unbounded 30 positions: two Q rays.
#define main six_main
#include "twofree.cc"
#undef main
#include <tuple>
struct Ray{int n,k[9],h;};
vector<Ray> rays;
struct Arm{L p,c;int a;};
struct Eq{L a,b,c;int i,j,p,q,len;};
struct Scale{L u,v,w;
 auto as()const{return tie(u,v,w);}
 bool operator<(const Scale&r)const{return as()<r.as();}
 bool operator==(const Scale&r)const{return as()==r.as();}
};
struct Step{int n;L y[28];};
long long runs,firsts,seconds,arrangements,passed,touch,viable,trivial;
int n0,n1,cut,nm,mx[2],H[24],coeff[24],side[24],budget;
vector<Arm>arms[24];vector<Eq>eqs[24];bool ready[24];
vector<Scale>P;
void gen(int i){
 if(ready[i])return;
 ready[i]=true;auto&V=eqs[i];V.clear();
 for(int j=0;j<nm;j++)if(i!=j){
  bool same=side[i]==side[j];
  for(auto e:arms[i])for(auto f:arms[j]){
   int len=e.a+f.a;if(len>budget)break;
   if((len%2)!=same)continue;
   L a=e.p,b=f.p,c=1+e.c+f.c;
   if(same){
    L r=e.p-f.p,s=e.c-f.c;if(s<0)s=-s,r=-r;
    if(r<s*mx[side[i]])continue;
    a=r;b=0;c=s;
   }
   if(side[i])swap(a,b);
   V.push_back({a,b,c,i,j,e.a,f.a,len});
  }
 }
}
inline bool check(const Eq&e,L u,L v,L w){
 if(e.i<0)return true;
 for(int z=0;z<2;z++){
  int i=z?e.j:e.i,a=z?e.q:e.p;
  I y=(I(side[i]?v:u)*coeff[i]<<a)-I(A(a))*w;
  if(y<0||y>w)return false;
 }
 return true;
}
int choose(int mask,const Eq&e){
 int m=-1;L best=(1LL<<60);
 for(int i=0;i<cut;i++)if(!(mask>>i&1)){
  if(side[i]? !e.a : !e.b)continue;
  L cost=arms[i].size()*1000+coeff[i];
  if(cost<best)best=cost,m=i;
 }
 return m;
}
// If an equation is proportional, consume the actual two marks and
// continue imposing the same equation until another determines both scales.
void second(int mask,int left,const Eq&e,int mode){
 int i=choose(mask,e);if(i<0){
  cerr<<"LINE "<<row<<" "<<mask<<" "<<e.a<<" "<<e.b<<" "<<e.c<<endl;abort();
 }
 gen(i);
 for(const Eq&f:eqs[i]){
  if((mask>>f.j&1)||f.len>left)continue;
  seconds++;
  L w=e.a*f.b-f.a*e.b;
  L u=e.c*f.b-e.b*f.c,v=e.a*f.c-f.a*e.c;
  if(!w){
   if(!u&&!v)second(mask|(1<<f.i)|(1<<f.j),left-f.len,e,mode);
   continue;
  }
  if(w<0)w=-w,u=-u,v=-v;
  if(u<=0||v<=0||u*mx[0]>w||v*mx[1]>w)continue;
  if(mode==0&&(u*mx[0]==w||v*mx[1]==w))continue;
  if(!check(e,u,v,w)||!check(f,u,v,w))continue;
  arrangements++;
  L g=gcd(gcd(u,v),w);
  P.push_back({u/g,v/g,w/g});
 }
}
bool canpair(int M,int*G){
 if(!M)return true;
 int i=__builtin_ctz(M);M^=1<<i;
 for(int J=G[i]&M;J;J&=J-1)
  if(canpair(M^(J&-J),G))return true;
 return false;
}
bool match(Scale s){
 Step E[24];int G[24]={};
 int nl=0;
 for(int i=0;i<nm;i++){
  L y=coeff[i]*(side[i]?s.v:s.u);
  if(2*y<s.w&&++nl>nm/2)return false;
  E[i].n=0;
  for(int a=0;a<=budget&&y>=0&&y<=s.w;a++){
   E[i].y[E[i].n++]=side[i]?s.w-y:y;
   y=2*y-((a&1)?0:s.w);
  }
 }
 touch++;
 for(int i=0;i<nm;i++){
  for(int j=i+1;j<nm;j++){
   bool ok=false;
   for(int a=0;a<E[i].n&&!ok;a++){
    int b0=(side[i]==side[j])^(a&1);
    for(int b=b0;b<E[j].n&&a+b<=budget;b+=2)if(E[i].y[a]==E[j].y[b]){ok=true;break;}
   }
   if(ok)G[i]|=1<<j,G[j]|=1<<i;
  }
  if(!G[i])return false;
 }
 viable++;
 return canpair((1<<nm)-1,G);
}
void process(int mode){
 sort(P.begin(),P.end());P.erase(unique(P.begin(),P.end()),P.end());
 for(auto s:P){
  scales++;
  if(!match(s))continue;
  passed++;
  L u=s.u,v=s.v,w=s.w;
  I c=I(3)<<30;M=w*c;u0=u;v0=v;countX=0;freeL=0;
  assert(mark(0,1)&&mark(M,2));
  for(int i=0;i<cut;i++){
   I x=c*coeff[i]*(side[i]?v:u);
   assert(mark(side[i]?M-x:x,1<<side[i]));
  }
  visit();
 }
}
void launch(int r,int t,int mode){
 auto&X=rays[r];auto&Y=rays[t];
 n0=X.n;n1=Y.n;cut=n0+n1;
 nm=cut+(mode?2:0);budget=29-cut/2-(mode?0:2);
 if((X.h+Y.h)*2<nm)return;
 runs++;row=r*10000+t;P.clear();
 mx[0]=X.k[n0-1];mx[1]=Y.k[n1-1];
 for(int i=0;i<nm;i++){
  coeff[i]=i>=cut?0:i<n0?X.k[i]:Y.k[i-n0];
  side[i]=i>=cut?i-cut:i>=n0;
  ready[i]=false;arms[i].clear();
  for(int a=0;a<=budget;a++){
   L p=L(coeff[i])<<a;
   if(p<A(a)*mx[side[i]])break;
   arms[i].push_back({p,A(a),a});
  }
 }
 if(mode){
  for(int b=0;b<2;b++)second(0,budget,{b?0:mx[0],b?mx[1]:0,1,-1,-1,0,0,0},mode);
 }else{
  int i=choose(0,{1,1,1,0,0,0,0,0});
  gen(i);
  for(const auto&e:eqs[i]){
   firsts++;
   second((1<<e.i)|(1<<e.j),budget-e.len,e,mode);
  }
 }
 process(mode);
}
void stats(int r){
 cerr<<r<<" runs "<<runs<<" first "<<firsts<<" second "<<seconds<<" arr "<<arrangements<<" scales "<<scales<<" touch "<<touch<<" viable "<<viable<<" match "<<passed<<" visits "<<calls<<" done "<<closed<<" bad "<<bad<<" sec "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(int argc,char**argv){
 int n;
 while(cin>>n){
  Ray X{};X.n=n;assert(n==5||n==7||n==9);
  for(int i=0;i<n;i++){cin>>X.k[i];assert(cin&&0<X.k[i]&&X.k[i]<=256&&(!i||X.k[i]>X.k[i-1]));}
  for(int i=0;i<n;i++)X.h+=X.k[i]*2>=X.k[n-1];
  rays.push_back(X);
 }
 assert(rays.size()==1892);
 int start=argc>=2?atoi(argv[1]):0,stop=argc>=3?atoi(argv[2]):rays.size();
 for(int r=start;r<stop;r++){
  for(int t=0;t<=r;t++)for(int m=0;m<=1;m++)launch(r,t,m);
  if((r+1)%20==0)stats(r);
 }
 stats(stop);
}
