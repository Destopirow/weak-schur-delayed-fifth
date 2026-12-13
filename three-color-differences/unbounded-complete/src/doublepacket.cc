// Two translated pure packets on opposite sides of a 30-term diameter.
// All oriented alternating path equations, in order of path length.
// Exact rank tests by cofactors; no external libraries or SAT.
#define main six_main
#include "twofree.cc"
#undef main
using P=array<L,5>;
using Mat=array<P,5>;
P pt[20],base[4];Mat exterior;
int side[20],K[2],mults[2],shape[2],mode;
struct Eq{P p;int i,j,a,b,len,bits;};
vector<Eq> Vals;
Eq links[12];
long long branches[6],test[6],kept,passed,pencil,nodes;
set<P>cache;
L dot(P p,P q){L s=0;for(int i=0;i<5;i++)s+=p[i]*q[i];return s;}
P mul(P p,L z){for(L&x:p)x*=z;return p;}
P add(P p,P q){for(int i=0;i<5;i++)p[i]+=q[i];return p;}
bool zero(const P&p){return !p[0]&&!p[1]&&!p[2]&&!p[3]&&!p[4];}
bool feasible(const P&p){
 L a=p[0]*88,b=p[1]*mults[0],c=p[2]*88,d=p[3]*mults[1],r=-p[4]*88;
 return min(min(a,b),0LL)+min(min(c,d),0LL)<=r&&max(max(a,b),0LL)+max(max(c,d),0LL)>=r;
}
L det(const P&p,const P&q,const P&r,int i,int j,int k){
 return p[i]*(q[j]*r[k]-r[j]*q[k])-p[j]*(q[i]*r[k]-r[i]*q[k])+p[k]*(q[i]*r[j]-r[i]*q[j]);
}
int wedge(const P&p,const P&q,const P&r){
 bool nz=false,finite=false;
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
  int x[3],n=0;for(int a=0;a<5;a++)if(a!=i&&a!=j)x[n++]=a;
  L v=det(p,q,r,x[0],x[1],x[2]);
  if((i+j)&1)v=-v;
  exterior[i][j]=v;exterior[j][i]=-v;
  if(v)nz=true,finite|=j==4;
 }
 return finite?1:nz?-1:0;
}
P nullvec(const P&p){
 P q{};
 for(int i=0;i<5;i++)q[i]=dot(exterior[i],p);
 return q;
}
struct Line{
 P U,N;L W,lo=0,hi=1,l=1,h=1;
 bool nonneg(L u,L n){
  if(!n)return u>=0;
  if(n>0){if(-I(u)*l>I(lo)*n)lo=-u,l=n;}
  else if(I(u)*h<I(hi)*(-n))hi=u,h=-n;
  return I(lo)*h<=I(hi)*l;
 }
 bool impose(const Eq&e){
  for(int z=0;z<2;z++){
   int i=z?e.j:e.i,a=z?e.b:e.a;
   L u=dot(U,pt[i])*(1LL<<a)-A(a)*W,n=dot(N,pt[i])*(1LL<<a);
   if(!nonneg(u,n)||!nonneg(W-u,-n))return false;
  }
  return true;
 }
 bool init(int m){
  int j=0;while(!exterior[4][j])j++;assert(j<4);
  W=exterior[4][j];L sign=W<0?-1:1;W*=sign;
  for(int i=0;i<5;i++)U[i]=sign*exterior[i][j],N[i]=-sign*exterior[i][4];
  for(int i=0;i<4;i++)if(!nonneg(U[i],N[i]))return false;
  for(int i:{8,17})if(!nonneg(W-dot(U,pt[i]),-dot(N,pt[i])))return false;
  for(int i=0;i<m;i++)if(!impose(links[i]))return false;
  return true;
 }
};
bool match(int mask,int*G){
 if(!mask)return true;
 int i=__builtin_ctz(mask);mask^=1<<i;
 for(int Q=G[i]&mask;Q;Q&=Q-1)if(match(mask^(Q&-Q),G))return true;
 return false;
}
bool reach(P p,int mask,int left){
 if(!mask)return left==0||left==2;
 int G[20]={},n[20];L walk[20][22];
 int low=0;
 for(int s=mask;s;s&=s-1){
  int i=__builtin_ctz(s);L x=dot(p,pt[i]);
  if(x*2<p[4]&&++low>__builtin_popcount(mask)/2)return false;
  n[i]=0;
  for(int a=0;a<=left&&0<=x&&x<=p[4];a++){
   walk[i][n[i]++]=side[i]?p[4]-x:x;
   x=2*x-((a&1)?0:p[4]);
  }
 }
 for(int s=mask;s;s&=s-1){
  int i=__builtin_ctz(s);
  for(int t=s&(s-1);t;t&=t-1){
   int j=__builtin_ctz(t);bool ok=false;
   for(int a=0;a<n[i]&&!ok;a++){
    for(int b=(side[i]==side[j])^(a&1);b<n[j]&&a+b<=left;b+=2)
     if(walk[i][a]==walk[j][b]){ok=true;break;}
   }
   if(ok)G[i]|=1<<j,G[j]|=1<<i;
  }
  if(!G[i])return false;
 }
 return match(mask,G);
}
void full(P p,int dep,int mask,int left){
 if(p[4]<0)p=mul(p,-1);
 if(!p[4]||p[0]<=0||p[1]<=0||p[2]<=0||p[3]<=0)return;
 if(dot(p,pt[8])+(mode&1?0:1)>p[4]||dot(p,pt[17])+(mode&2?0:1)>p[4])return;
 for(int t=dep-1;t>=0;t--){
  auto&e=links[t];
  for(int z=0;z<2;z++){
   int i=z?e.j:e.i,a=z?e.b:e.a;
   I u=(I(dot(p,pt[i]))<<a)-I(A(a))*p[4];
   if(u<0||u>p[4])return;
  }
 }
 kept++;
 if(!reach(p,mask,left))return;
 L g=0;for(L x:p)g=gcd(g,x);for(L&x:p)x/=g;
 if(!cache.insert(p).second)return;
 passed++;
 I c=I(3)<<30;M=c*p[4];u0=p[0];v0=p[1];countX=0;freeL=0;
 assert(mark(0,1)&&mark(M,2));
 for(int i=0;i<18;i++){
  I x=c*dot(pt[i],p);
  assert(mark(side[i]?M-x:x,1<<side[i]));
 }
 visit();
}
void rec(int mask,int left,int d,int r,int first,const Line&D){
 branches[r]++;
 if(!mask){
  if(left==0||left==2){
   pencil++;
   cout<<"F "<<shape[0]<<" "<<shape[1]<<" "<<mode<<" "<<left<<" "<<r;
   for(int k=0;k<d;k++){auto&e=links[k];cout<<" "<<e.i<<" "<<e.j<<" "<<e.a<<" "<<e.b;}
   cout<<"\n";
  }
  return;
 }
 int pairs=__builtin_popcount(mask)/2,limit=left/pairs;
 if(first>=(int)Vals.size()||Vals[first].len>limit)return;
 bool equal=(Vals[first].len*pairs==left);
 int force=equal?(mask&-mask):0;
 for(int h=first;h<(int)Vals.size();h++){
  const Eq&e=Vals[h];if(e.len>limit)break;
  if((mask&e.bits)!=e.bits||(force&&!(force&e.bits)))continue;
  test[r]++;
  int next=equal?first:h+1,z=mask^e.bits,b=left-e.len;
  links[d]=e;const P&p=e.p;
  if(r==3){
   P q=nullvec(p);
   if(!zero(q)){full(q,d+1,z,b);continue;}
   Line T=D;if(T.impose(e))rec(z,b,d+1,r,next,T);
   continue;
  }
  if(r==2){
   int ok=wedge(base[0],base[1],p);
   if(ok<0)continue;
   if(!ok){rec(z,b,d+1,r,next,D);continue;}
   Line T;if(T.init(d+1)){base[2]=p;rec(z,b,d+1,r+1,next,T);}
   continue;
  }
  if(r==1){
   const auto&q=base[0];bool independent=false,good=true;
   for(int i=0;i<4;i++)if(p[i]||q[i]){
    P f=add(mul(p,q[i]),mul(q,-p[i]));
    if(!feasible(f)){good=false;break;}
    independent|=!zero(f);
   }
   if(!good)continue;
   if(!independent){rec(z,b,d+1,r,next,D);continue;}
  }
  base[r]=p;rec(z,b,d+1,r+1,next,D);
 }
}
void solve(int first,int second,int md){
 int T[9]={0,6,8,10,11,12,14,16,22};shape[0]=first;shape[1]=second;
 mode=md;row=first*10000+second;
 for(int i=0;i<20;i++){
  int b=side[i]=i>=18?i-18:i>=9;
  pt[i]={};
  K[b]=shape[b]?22:8;mults[b]=88/K[b];
  if(i<18)pt[i][2*b]=1,pt[i][2*b+1]=shape[b]?T[i%9]:i%9;
 }
 int mask=(1<<18)-1,r=0,budget=mode?20:18;
 if(mode){
  mask|=(3<<18);
  if(mode&1){mask^=(1<<8)|(1<<19);base[r]=pt[8];base[r++][4]=-1;}
  if(mode&2){mask^=(1<<17)|(1<<18);base[r]=pt[17];base[r++][4]=-1;}
 }
 cache.clear();Vals.clear();
 for(int n=0;n<=budget;n++)for(int a=0;a<=n;a++){
  int b=n-a;
  for(int i=0;i<20;i++)if((mask>>i&1)&&(i<18||!a))
   for(int j=i+1;j<20;j++)if((mask>>j&1)&&(j<18||!b)){
    bool same=side[i]==side[j];if((n%2)!=same)continue;
    int sign=same?-1:1;
    P p=add(mul(pt[i],1LL<<a),mul(pt[j],sign*(1LL<<b)));
    p[4]=-(A(a)+sign*A(b)+!same);
    if(feasible(p))Vals.push_back({p,i,j,a,b,n,(1<<i)|(1<<j)});
   }
 }
 rec(mask,budget,0,r,0,Line{});
 cerr<<first<<second<<" mode "<<mode<<" paths "<<Vals.size()<<" tests ";
 for(int i=0;i<4;i++)cerr<<test[i]<<" ";
 cerr<<"lines "<<pencil<<" kept "<<kept<<" match "<<passed<<" visits "<<calls<<" done "<<closed<<" bad "<<bad<<" sec "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(int argc,char**argv){
 int a=argc>1?atoi(argv[1]):0,b=argc>2?atoi(argv[2]):12;
 for(int i=a;i<b;i++)solve(i/8,(i/4)%2|(i/8),i%4);
}
