// Cases with singleton residuals on both sides and E on at least one.
// Exact rational arrangement, plus all directed doubling path covers.
#define main six_main
#include "twofree.cc"
#undef main
#include <map>
int E[2][10]={{9,10,11,12,13,14,15,16,17,18},{9,10,12,13,14,15,16,17,18,20}};
struct Eq{L a,b,c;int mask,len;};
bool match(const vector<int>&V,int h,int n,int taken){
 if(!n)return true;
 for(int i=h;i<(int)V.size();i++)if(!(V[i]&taken)&&match(V,i+1,n-1,taken|V[i]))return true;
 return false;
}
int Lp,Rp;
void go(L u,L v,L w){
 I c=I(3)<<30;M=w*c;u0=u;v0=v;countX=0;freeL=3;
 assert(mark(0,1)&&mark(M,2));scales++;
 for(int i:E[Lp])assert(mark(c*u*i,1));
 if(Rp>=0)for(int i:E[Rp])assert(mark(M-c*v*i,2));
 visit();
}
void run(int left,int right){
 Lp=left;Rp=right;row=10*(left+1)+right+1;
 int d=right<0?7:18;
 vector<Eq>V;
 for(int n=0;n<=d;n++)for(int a=0;a<=n;a++){
  int b=n-a;
  for(int i=0;i<10;i++)for(int j=0;j<10;j++){
   if(n%2==1){
    if(i==j||a<b)continue;
    L p=(L(E[left][i])<<a)-(L(E[left][j])<<b),r=A(a)-A(b);
    int m=(1<<i)|(1<<j);
    if(r*E[left][9]<=p)V.push_back({p,0,r,m,n});
    if(right>=0){
     p=(L(E[right][i])<<a)-(L(E[right][j])<<b);
     if(r*E[right][9]<=p)V.push_back({0,p,r,m<<10,n});
    }
   }else if(right>=0){
    V.push_back({L(E[left][i])<<a,L(E[right][j])<<b,1+A(a)+A(b),(1<<i)|(1<<(10+j)),n});
   }
  }
 }
 scales=calls=closed=bad=0;
 if(right<0){
  set<pair<L,L>> S;
  for(auto [p,q,r,m,n]:V){L g=gcd(p,r);S.insert({r/g,p/g});}
  for(auto [u,w]:S)go(u,0,w);
 }else{
  map<array<L,3>,vector<int>> groups;
  for(auto [p,q,r,m,n]:V){L g=gcd(gcd(p,q),r);groups[{p/g,q/g,r/g}].push_back(m);}
  for(auto&it:groups)assert(!match(it.second,0,6,0));
  set<array<L,3>> S;
  for(auto e:V){
   if(e.len>2)break;
   for(auto f:V){
    if(f.len>6)break;
    if(e.mask&f.mask)continue;
    L w=e.a*f.b-e.b*f.a,u=e.c*f.b-e.b*f.c,v=e.a*f.c-e.c*f.a;
    if(w<0)w=-w,u=-u,v=-v;
    if(!w||u<=0||v<=0||u*E[left][9]>w||v*E[right][9]>w)continue;
    L g=gcd(gcd(u,v),w);
    S.insert({u/g,v/g,w/g});
   }
  }
  for(auto [u,v,w]:S)go(u,v,w);
 }
 cerr<<row<<" "<<scales<<" "<<calls<<" "<<closed<<" "<<bad<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(){run(0,-1);run(1,-1);run(0,0);run(0,1);run(1,1);}
