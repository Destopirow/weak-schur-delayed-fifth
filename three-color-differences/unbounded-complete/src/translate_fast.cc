// One translated packet t+s*T vs a ray z*R, with optional singleton.
// Exact path arrangement. The three unknowns are t,s,z.
// Speed variant, rank-complete remaining matching filter and modulo 3.
#define main six_main
#include "twofree.cc"
#undef main
#include <tuple>
struct Ray{int n,k[9],h;};
vector<Ray>rays;
struct P{L x,y,z;};
struct Eq{P p;L r;int i,j,a,b,len;};
struct Step{int n;L y[28];};
long long runs,firsts,seconds,arrangements,passed,touch,viable,kept,thirds,reps;
int extras,flagsfree;
int n1,cut,nm,mx[2],coeff[24],side[24],budget,mode,hmin;
int arm[24];vector<Eq>eqs[24];bool ready[24];
P pt[24];
L dot(P p,P q){return p.x*q.x+p.y*q.y+p.z*q.z;}
P cross(P p,P q){return {p.y*q.z-p.z*q.y,p.z*q.x-p.x*q.z,p.x*q.y-p.y*q.x};}
P add(P p,P q){return {p.x+q.x,p.y+q.y,p.z+q.z};}
P mul(P p,L z){return {p.x*z,p.y*z,p.z*z};}
bool zero(P p){return !p.x&&!p.y&&!p.z;}
void gen(int i){
 if(ready[i])return;
 ready[i]=true;auto&V=eqs[i];V.clear();
 for(int j=0;j<nm;j++)if(i!=j)for(int a=0;a<=arm[i];a++){
  bool same=side[i]==side[j];
  for(int b=same^(a&1);b<=arm[j]&&a+b<=budget;b+=2){
   int sign=same?-1:1;
   P p=add(mul(pt[i],1LL<<a),mul(pt[j],sign*(1LL<<b)));
   L r=A(a)+sign*A(b)+!same;
   if(!r)abort();
   if(r<0)p=mul(p,-1),r=-r;
   if(p.z==0&&p.x*mx[0]<r*mx[0]&&p.y<r*mx[0])continue;
   if(!p.x&&!p.y&&p.z<r*mx[1])continue;
   V.push_back({p,r,i,j,a,b,a+b});
  }
 }
}
bool canpair(int M,int*G,int extra){
 if(!M)return true;
 int i=__builtin_ctz(M);M^=1<<i;
 if(extra&&canpair(M,G,extra-1))return true;
 for(int J=G[i]&M;J;J&=J-1)
  if(canpair(M^(J&-J),G,extra))return true;
 return false;
}
bool match(P p,L w,int mask,int left,int count){
 Step E[24];int G[24]={};int nl=0,missing=0;int maxlow=(__builtin_popcount(mask)+count)/2;
 for(int si=mask;si;si&=si-1){
  int i=__builtin_ctz(si);
  L y=dot(pt[i],p);
  if(2*y<w&&++nl>maxlow)return false;
  E[i].n=0;
  for(int a=0;a<=left&&y>=0&&y<=w;a++){
   E[i].y[E[i].n++]=side[i]?w-y:y;
   y=2*y-((a&1)?0:w);
  }
 }
 touch++;
 for(int si=mask;si;si&=si-1){
  int i=__builtin_ctz(si);
  for(int sj=si&(si-1);sj;sj&=sj-1){
   int j=__builtin_ctz(sj);
   bool ok=false;
   for(int a=0;a<E[i].n&&!ok;a++){
    int b0=(side[i]==side[j])^(a&1);
    for(int b=b0;b<E[j].n&&a+b<=left;b+=2)if(E[i].y[a]==E[j].y[b]){ok=true;break;}
   }
   if(ok)G[i]|=1<<j,G[j]|=1<<i;
  }
  if(!G[i]&&++missing>count)return false;
 }
 viable++;
 return canpair(mask,G,count);
}
set<array<L,4>> cached;
P sumcoeff;
void process(P p,L w,int mask,int left,int count){
 if(!extras){
  L mod=dot(p,sumcoeff)%3;
  if(mod&&mod!=w%3)return;
 }
 if(!match(p,w,mask,left,count))return;
 L g=gcd(gcd(p.x,p.y),gcd(p.z,w));
 p.x/=g;p.y/=g;p.z/=g;w/=g;
 if(!cached.insert({p.x,p.y,p.z,w}).second)return;
 passed++;
 I c=I(3)<<30;M=w*c;u0=p.x;v0=p.y;countX=0;freeL=flagsfree;
 assert(mark(0,1)&&mark(M,2));
 for(int i=0;i<cut;i++){
  I x=c*dot(pt[i],p);
  assert(mark(side[i]?M-x:x,1<<side[i]));
 }
 visit();
}
inline bool check(const Eq&e,P p,L w){
 if(e.i<0)return true;
 for(int z=0;z<2;z++){
  int i=z?e.j:e.i,a=z?e.b:e.a;
  I y=(I(dot(pt[i],p))<<a)-I(A(a))*w;
  if(y<0||y>w)return false;
 }
 return true;
}
struct Line{
 // On the line of the first two equations, solution V=(U+t*N)/W,
 // with W>0, t a chosen site variable. The other two coordinates
 // are obtained from 2-by-2 determinants.
 P N,U,mom;L W,lo,den,hi,den2;
 bool restrict1(L a,L b){ // a+t*b>=0
  if(!b)return a>=0;
  if(b>0){
   if(-I(a)*den>I(lo)*b)lo=-a,den=b;
  }else if(I(a)*den2<I(hi)*(-b))hi=a,den2=-b;
  return I(lo)*den2<=I(hi)*den;
 }
 bool ok()const{
  if(I(lo)*den2<I(hi)*den)return true;
  I x=I(U.x)*den+I(N.x)*lo,y=I(U.y)*den+I(N.y)*lo,z=I(U.z)*den+I(N.z)*lo,w=I(W)*den;
  return x>0&&y>0&&z>0&&(mode||(x+y*mx[0]<w&&z*mx[1]<w));
 }
 bool impose(const Eq&e){
  if(e.i<0)return true;
  for(int s=0;s<2;s++){
   P r=pt[s?e.j:e.i];int a=s?e.b:e.a;L h=1LL<<a;
   L c=dot(r,U)*h-A(a)*W,d=dot(r,N)*h;
   if(!restrict1(c,d)||!restrict1(W-c,-d))return false;
  }
  return ok();
 }
 bool init(P n,P m,const Eq&e,const Eq&f){
  N=n;mom=m;
  if(n.z)U={-m.y,m.x,0},W=n.z;
  else if(n.x)U={0,-m.z,m.y},W=n.x;
  else U={m.z,0,-m.x},W=n.y;
  if(W<0)W=-W,N=mul(N,-1),U=mul(U,-1);
  lo=0;den=hi=den2=1;
  if(!restrict1(U.x,N.x)||!restrict1(U.y,N.y)||!restrict1(U.z,N.z))return false;
  if(!restrict1(W-U.x-U.y*mx[0],-N.x-N.y*mx[0])||!restrict1(W-U.z*mx[1],-N.z*mx[1]))return false;
  if(hmin>0){
   int j=9-hmin;
   if(!restrict1(2*dot(U,pt[j])-W,2*dot(N,pt[j])))return false;
  }
  return impose(e)&&impose(f)&&ok();
 }
};
set<array<L,7>> lines;
int score(int i){
 return arm[i]*1000+(side[i]?0:500)+coeff[i];
}
void third(int mask,int left,int count,const Eq&e,const Eq&f,P n,P m,const Line&D){
 int i=-1,best=1000000;
 for(int j=0;j<cut;j++)if(!(mask>>j&1)&&dot(n,pt[j])){
  int h=score(j);if(h<best)best=h,i=j;
 }
 if(i==-1){
  if(!extras&&mask==((1<<nm)-1)&&left>2)return;
  L g=gcd(gcd(gcd(D.W,D.N.x),gcd(D.N.y,D.N.z)),gcd(gcd(D.U.x,D.U.y),D.U.z));
  array<L,7> Q={D.W/g,D.U.x/g,D.U.y/g,D.U.z/g,D.N.x/g,D.N.y/g,D.N.z/g};
  if(lines.insert(Q).second){
   cerr<<"LINE "<<row<<" "<<mode<<" "<<mask<<" "<<left;
   for(L q:Q)cerr<<" "<<q;cerr<<endl;
  }
  return;
 }
 if(count)third(mask|(1<<i),left,count-1,e,f,n,m,D);
 gen(i);
 for(const Eq&g:eqs[i])if(!(mask>>g.j&1)&&g.len<=left){
  thirds++;
  L w=dot(n,g.p);
  P p=add(mul(n,g.r),cross(g.p,m));
  if(!w){
   if(zero(p)){Line Z=D;if(Z.impose(g))third(mask|(1<<i)|(1<<g.j),left-g.len,count,e,f,n,m,Z);}
   continue;
  }
  if(w<0)p=mul(p,-1),w=-w;
  if(p.x<=0||p.y<=0||p.z<=0||p.x+p.y*mx[0]>w||p.z*mx[1]>w)continue;
  if(!mode&&(p.x+p.y*mx[0]==w||p.z*mx[1]==w))continue;
  if(!check(e,p,w)||!check(f,p,w)||!check(g,p,w))continue;
  for(auto h:{e,f,g})assert(I(h.p.x)*p.x+I(h.p.y)*p.y+I(h.p.z)*p.z==I(w)*h.r);
  arrangements++;process(p,w,((1<<nm)-1)^(mask|(1<<i)|(1<<g.j)),left-g.len,count);
 }
}
void second(int mask,int left,int count,const Eq&e){
 int i=-1,best=1000000;
 for(int j=0;j<cut;j++)if(!(mask>>j&1)&&!zero(cross(e.p,pt[j]))){
  int h=score(j);if(h<best)best=h,i=j;
 }
 assert(i>=0);
 if(count)second(mask|(1<<i),left,count-1,e);
 gen(i);
 for(const Eq&f:eqs[i])if(!(mask>>f.j&1)&&f.len<=left){
  seconds++;P n=cross(e.p,f.p);P m=add(mul(e.p,f.r),mul(f.p,-e.r));
  if(zero(n)){
   if(zero(m))second(mask|(1<<i)|(1<<f.j),left-f.len,count,e);
   continue;
  }
  Line D;
  if(!D.init(n,m,e,f))continue;
  kept++;
  third(mask|(1<<i)|(1<<f.j),left-f.len,count,e,f,n,m,D);
 }
}
void start(int mask,int count){
 int i=-1,best=1000000;
 for(int j=0;j<cut;j++)if(!(mask>>j&1)){
  int h=score(j);if(h<best)best=h,i=j;
 }
 assert(i>=0);
 if(count)start(mask|(1<<i),count-1);
 gen(i);
 for(const Eq&e:eqs[i])if(!(mask>>e.j&1)){
  firsts++;
  second(mask|(1<<e.i)|(1<<e.j),budget-e.len,count,e);
 }
}
void launch(int r,int t,int md){
 mode=md;auto&Y=rays[t];n1=Y.n;cut=9+n1;
 extras=(n1==6);flagsfree=2*extras;nm=cut+(mode?2:0);budget=29-(cut+extras)/2-(mode?0:2);
 runs++;row=r*10000+t;cached.clear();lines.clear();
 int T[9]={0,6,8,10,11,12,14,16,22};
 mx[0]=r?22:8;mx[1]=Y.k[n1-1];hmin=(nm-extras)/2-Y.h;
 for(int i=0;i<nm;i++){
  coeff[i]=i>=cut?0:i<9?(r?T[i]:i):Y.k[i-9];
  side[i]=i>=cut?i-cut:i>=9;
  pt[i]=i>=cut?P{}:i<9?P{1,coeff[i],0}:P{0,0,coeff[i]};
  ready[i]=false;arm[i]=budget;
  if(side[i]||i>=cut)for(int a=1;a<=budget;a++)if((L(coeff[i])<<a)<A(a)*mx[side[i]]){arm[i]=a-1;break;}
 }
 sumcoeff={};for(int i=0;i<cut;i++)sumcoeff=add(sumcoeff,pt[i]);
 if(hmin>9)return;
 if(mode&&!extras){
  second(0,budget,0,{pt[8],1,-1,-1,0,0,0});
  second(0,budget,0,{pt[cut-1],1,-1,-1,0,0,0});
 }else start(0,extras);
}
void stats(int r){
 cerr<<r<<" run "<<runs<<" first "<<firsts<<" second "<<seconds<<" kept "<<kept<<" third "<<thirds<<" arr "<<arrangements<<" touch "<<touch<<" viable "<<viable<<" match "<<passed<<" visits "<<calls<<" done "<<closed<<" bad "<<bad<<" sec "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(int argc,char**argv){
 int n;
 while(cin>>n){
  Ray X{};X.n=n;assert(n==5||n==7||n==9);
  for(int i=0;i<n;i++){cin>>X.k[i];assert(cin&&0<X.k[i]&&X.k[i]<=256&&(!i||X.k[i]>X.k[i-1]));}
  for(int i=0;i<n;i++)X.h+=X.k[i]*2>=X.k[n-1];
  rays.push_back(X);
 }
 assert(rays.size()==1892);rays.push_back({6,{4,8,10,16,21,32},3});
 int start=argc>=2?atoi(argv[1]):0,stop=argc>=3?atoi(argv[2]):rays.size();
 for(int r=start;r<stop;r++){
  for(int t=0;t<2;t++)for(int m=0;m<=1;m++)launch(t,r,m);
  if((r+1)%20==0)stats(r);
 }
 stats(stop);
}
