// Unbounded singleton case versus one translated nine-point packet.
#define SHARED
#include "onering.cc"
#include <map>
struct Eq{L a,b,c;int mask,len;};
struct Triple{L u,v,w;
 bool operator<(Triple y)const{return u!=y.u?u<y.u:v!=y.v?v<y.v:w<y.w;}
};
set<Triple>S;
long long pairs;
void combine(Eq e,Eq f){
 L w=e.a*f.b-e.b*f.a;if(!w)return;
 L u=e.c*f.b-e.b*f.c,v=e.a*f.c-e.c*f.a;
 if(w<0)w=-w,u=-u,v=-v;
 if(u<=0||v<=0||u+v*Q[8]>w)return;
 pairs++;
 L g=gcd(gcd(u,v),w);
 S.insert({u/g,v/g,w/g});
}
bool match(const vector<int>&E,int h,int left,int mask){
 if(!left)return true;
 for(int i=h;i<(int)E.size();i++)
  if(!(E[i]&mask)&&match(E,i+1,left-1,mask|E[i]))return true;
 return false;
}
L discarded;
bool possible(Triple z){
 // In right-distance coordinates, follow the only possible directed
 // walk from each right mark toward its sink. Each internal path
 // requires two such walks to meet after an odd total length.
 L r[9][24];int n[9];vector<int> E;int links=0;
 for(int i=0;i<9;i++){
  n[i]=0;L y=z.u+z.v*Q[i];
  for(int a=0;a<=23&&0<=y&&y<=z.w;a++){
   r[i][n[i]++]=y;y=2*y-((a&1)?0:z.w);
  }
  for(int j=0;j<i;j++){
   bool ok=false;
   for(int a=0;a<n[i]&&!ok;a++)for(int b=1-(a&1);b<n[j];b+=2)if(r[i][a]==r[j][b]){ok=true;break;}
   if(ok){int mask=(1<<i)|(1<<j);E.push_back(mask);links|=mask;}
  }
 }
 int need=z.u+z.v*Q[8]==z.w?3:4;
 return __builtin_popcount(links)>=2*need&&match(E,0,need,0);
}
void run9(){
 S.clear();vector<Eq>eq;
 for(int n=1;n<=23;n+=2)for(int a=n/2+1;a<=n;a++){
  int b=n-a;
  for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(i!=j)
   eq.push_back({(1LL<<a)-(1LL<<b),(1LL<<a)*Q[i]-(1LL<<b)*Q[j],A(a)-A(b),(1<<i)|(1<<j),n});
 }
 map<array<L,3>,vector<int>> groups;
 for(auto e:eq){
  L g=gcd(gcd(e.a,e.b),e.c);
  groups[{e.a/g,e.b/g,e.c/g}].push_back(e.mask);
 }
 for(auto&it:groups)assert(!match(it.second,0,4,0));
 Eq last={1,Q[8],1,1<<8,0};
 for(auto e:eq){
  if(!(e.mask&(1<<8)))combine(last,e);
  if(e.len>5)continue;
  for(auto f:eq){
   if(f.len+e.len>22)break;
   if(!(e.mask&f.mask))combine(e,f);
  }
 }
 for(int a=0;a<=23;a++)for(int b=0;b+a<=23;b++)if((a+b)%2)
  for(int i=0;i<8;i++)combine(last,{1LL<<a,(1LL<<a)*Q[i],A(a)-A(b),0,0});
 cerr<<"eq "<<eq.size()<<" groups "<<groups.size()<<" pairs "<<pairs<<" points "<<S.size()<<endl;
 for(auto z:S){
  if(!possible(z)){discarded++;continue;}
  I c=I(3)<<30;M=c*z.w;u0=z.u;v0=z.v;countX=0;freeL=1;
  if(!mark(0,1)||!mark(M,2))abort();
  for(int i=0;i<9;i++)if(!mark(M-c*(z.u+z.v*Q[i]),2))abort();
  scales++;visit();if(scales%50000==0)stats();
 }
}
int main(){
 int W[9]={0,6,8,10,11,12,14,16,22};
 for(row=0;row<=1;row++){
  for(int i=0;i<9;i++)Q[i]=row==0?i:W[i];
  run9();stats();cerr<<"discarded "<<discarded<<endl;
 }
}
