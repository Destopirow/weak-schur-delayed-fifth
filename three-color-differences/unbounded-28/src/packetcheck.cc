// Direct integer check of one/two AP witnesses and clique upper bound.
// Coordinates are doubled to keep all AP midpoints integral.
#include <bits/stdc++.h>
using namespace std;
constexpr int LIM=1<<20;
static unsigned char fix[LIM],block[LIM];static int A[10],lim;
struct Witness{int z,p,q,c;};
Witness listw[135];
vector<pair<int,int>> dataP;
vector<int> dirty;
int K;
bool setup(vector<int> L,string w,vector<int> t){
 for(int d:dirty){fix[d]=0;block[d]=0;}
 dirty.clear();dataP.clear();
 int n=0;
 for(int i=0;i<(int)L.size();i++)for(int j=0;j<L[i];j++)A[n++]=t[i]*(2<<j);
 assert(n==10&&*min_element(A,A+10)>0&&10LL*(*max_element(A,A+10))<LIM);
 auto claim=[&](int d,int c){
  if(!d)return false;
  if(!fix[d]){fix[d]=c;dirty.push_back(d);dataP.emplace_back(d,c);}
  return fix[d]==c;
 };
 for(int a:A)if(!claim(a,1))return false;
 n=0;
 for(int i=0;i<10;i++)for(int j=i+1;j<10;j++){
  int x=A[i],y=A[j],c=1<<(w[n/3]-'0');
  if(!claim(abs(x-y),c))return false;
  for(int z:{(x+y)/2,2*x-y,2*y-x})listw[n++]={z,x,y,c};
 }
 for(auto [x,c]:dataP)for(auto [y,b]:dataP)if(x<y&&c==b)for(int z:{x+y,y-x}){
  if(z==x||z==y)continue;
  if(fix[z]==c)return false;
  if(!block[z])dirty.push_back(z);
  block[z]|=c;
 }
 return true;
}
struct State{unsigned char mask[24]{};};
struct CSP{
 int n=0;int distance[24];State s;
 bool add(int d,int m){
  if(!d)return false;
  if(fix[d])return (fix[d]&m)!=0;
  for(int i=0;i<n;i++)if(distance[i]==d)return (s.mask[i]&=m)!=0;
  assert(n<24);
  distance[n]=d;s.mask[n]=m&~block[d];return s.mask[n++]!=0;
 }
 bool extend(Witness a){
  if(a.z<=0||!add(a.z,6))return false;
  for(int x:A)if(!add(abs(a.z-x),x==a.p||x==a.q?a.c:7))return false;
  return true;
 }
 struct Edge{unsigned char i,j,c;};
 struct Tri{unsigned char i,j,k;};
 Edge E[300];Tri T[300];int ne=0,nt=0;
 bool solve(State d){
  int open=-1;
  bool changed=true;
  while(changed){
   changed=false;open=-1;
   for(int k=0;k<ne;k++){
    auto [i,j,c]=E[k];int b=d.mask[i]&d.mask[j]&c;
    if(!b)continue;
    if(!(d.mask[i]&(d.mask[i]-1))){if(!(d.mask[j]^=b))return false;changed=true;}
    else if(!(d.mask[j]&(d.mask[j]-1))){if(!(d.mask[i]^=b))return false;changed=true;}
    else open=i;
   }
   for(int g=0;g<nt;g++){
    auto [i,j,k]=T[g];int b=d.mask[i]&d.mask[j]&d.mask[k];if(!b)continue;
    if(b&(b-1)){open=i;continue;}
    int h=(d.mask[i]==b)+(d.mask[j]==b)+(d.mask[k]==b);
    if(h==3)return false;
    int x=d.mask[i]!=b?i:d.mask[j]!=b?j:k;
    if(h<2)open=x;
    else{d.mask[x]^=b;changed=true;}
   }
  }
  if(open<0)return true;
  assert(d.mask[open]&(d.mask[open]-1));
  for(int b=d.mask[open];b;b&=b-1){d.mask[open]=b&-b;if(solve(d))return true;}
  return false;
 }
 bool viable(int a,int b=-1){
  if(!extend(listw[a]))return false;
  if(b>=0&&(!extend(listw[b])||!add(abs(listw[a].z-listw[b].z),7)))return false;
  for(int i=0;i<n;i++)for(int j=0;j<i;j++){
   int q=s.mask[i]&s.mask[j];if(!q)continue;
   int x=distance[i],y=distance[j],z=abs(x-y);
   int m=fix[x+y];if(z!=x&&z!=y)m|=fix[z];m&=q;
   if(m)E[ne++]={(unsigned char)i,(unsigned char)j,(unsigned char)m};
   for(int k=0;k<n;k++)if(distance[k]==x+y&&(q&s.mask[k]))T[nt++]={(unsigned char)i,(unsigned char)j,(unsigned char)k};
  }
  return solve(s);
 }
};
using W=bitset<135>;
W graph[135];long long cases=0,passing=0,links=0,hits=0;
bool reaches(W set,int k){
 if(k<=0)return true;
 if((int)set.count()<k)return false;
 int colors=0;W rest=set;
 while(rest.any()&&colors<k){
  W T=rest;colors++;
  while(T.any()){
   int x=T._Find_first();rest.reset(x);T&=rest&~graph[x];
  }
 }
 if(colors<k)return false;
 while((int)set.count()>=k){
  int x=set._Find_first();set.reset(x);if(reaches(set&graph[x],k-1))return true;
 }
 return false;
}
int main(int argc,char**argv){
 assert(argc==3);K=atoi(argv[2]);
 ifstream input(argv[1]);int n;input>>n;vector<int>L(n),t(n);for(int&v:L)input>>v;string w;input>>w;
 string line;
 while(getline(cin,line)){
  istringstream f(line);for(int&x:t)f>>x;assert(f);
  cases++;if(!setup(L,w,t))continue;
  W U;int a;
  while(f>>a){
   assert(a>=0&&a<135);
   if(CSP{}.viable(a)){U.set(a);graph[a].reset();}
  }
  if((int)U.count()<K)continue;
  passing++;
  for(int i=U._Find_first();i<135;i=U._Find_next(i))
   for(int j=U._Find_next(i);j<135;j=U._Find_next(j)){
    links++;
    if(CSP{}.viable(i,j)){graph[i].set(j);graph[j].set(i);}
   }
  if(reaches(U,K)){cout<<line<<'\n';hits++;}
 }
 cerr<<cases<<" "<<passing<<" "<<links<<" "<<hits<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
