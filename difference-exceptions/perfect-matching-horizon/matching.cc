// Enumerate integral perfect matchings with signed triple filtering.
// Full geometry checked at representable leaves. Fixed N <=208.
#include <bits/stdc++.h>
using namespace std;
constexpr int Z=209;
using U=uint64_t;
using Bits=bitset<Z>;
using Clique=bitset<320>;
struct Edge {int x,y;};
int N,a,b; Edge e[320];int M;
Clique K[320],T[320][320],who[Z];
int idx[5],starts[10];
long long calls[6],accepted[6],cases,ext;
struct Fresh {
 int D[46],n=0,index[Z];
 uint64_t mat[46][46];int order[46],cnt[46],nn;
 using U=uint64_t;
 bool search(U A,U B,U rest){
  if(!rest)return true;
  int i=0;while(!(rest>>order[i]&1))i++;
  U x=U(1)<<order[i];
  for(int r=0;r<2;r++,swap(A,B)){
   if(r&&A==0&&B==0) break;
   U X=A,Y=B,R=rest,t=x,u=0;
   while(t||u){
    if(!t){swap(X,Y);swap(t,u);}
    int z=__builtin_ctzll(t);U p=U(1)<<z;t-=p;
    if(!(p&R)){if(p&Y)goto bad;continue;}
    X|=p;R-=p;
    for(U l=X-p;l;l&=l-1){
     U m=mat[z][__builtin_ctzll(l)];
     if(m&X)goto bad;
     u|=m&R;
    }
   }
   if(search(X,Y,R))return true;
   bad:;
  }
  return false;
 }
 bool possible(Bits F){
  n=0;memset(index,-1,sizeof(index));
  for(int i=F._Find_first();i<Z;i=F._Find_next(i)){index[i]=n;D[n++]=i;}
  if(n<=4)return true;
  for(int i=0;i<n;i++){memset(mat[i],0,n*sizeof(uint64_t));order[i]=i;cnt[i]=0;}
  for(int j=1;j<n;j++)for(int i=0;i<j&&D[i]+D[j]<=D[n-1];i++){
   int k=index[D[i]+D[j]];if(k<0)continue;
   cnt[i]++;cnt[j]++;cnt[k]++;
   mat[i][j]|=U(1)<<k;mat[j][i]|=U(1)<<k;
   mat[i][k]|=U(1)<<j;mat[k][i]|=U(1)<<j;
   mat[k][j]|=U(1)<<i;mat[j][k]|=U(1)<<i;
  }
  sort(order,order+n,[&](int i,int j){return cnt[i]>cnt[j];});
  return search(0,0,(U(1)<<n)-1);
 }
} fresh;
bool geometry(int n,Bits& F){
 Bits old;
 for(int i=0;i<n;i++){
  int x=starts[i];
  if(old[x]||old[x+a]||old[x+b])return false;
  old.set(x);old.set(x+a);old.set(x+b);
 }
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){
  int x=starts[i],y=starts[j];if(x>y)swap(x,y);
  int d=y-x;
  if(old[d]){if(x!=d&&x+a!=d&&x+b!=d)return false;}
  else F.set(d);
 }
 return true;
}
void finish(){
 Bits D;assert(geometry(10,D));
 if(!fresh.possible(D))return;
 accepted[5]++;
 cout<<a<<" "<<b;
 for(int x:starts)cout<<" "<<x;
 cout<<"\n";
}
void dfs(Clique C,int k){
 calls[k]++;
 for(int i=C._Find_first();i<320;i=C._Find_next(i)){
  idx[k]=i;starts[2*k]=e[i].x;starts[2*k+1]=e[i].y;
  if(k==4){calls[5]++;finish();continue;}
  Clique U=C&K[i];
  for(int h=0;h<k;h++)U&=T[idx[h]][i];
  if(k<3&&U.count()<4u-k)continue;
  if(U.any())dfs(U,k+1);
 }
}
void run(){
 M=0;
 for(int z:{0,a,b})for(int i=1;2*i+z+b<=N;i++){
  starts[0]=i;starts[1]=2*i+z;Bits F;
  if(geometry(2,F))e[M++]={starts[0],starts[1]};
 }
 for(int x=1;x<=N-b;x++)who[x].reset();
 for(int i=0;i<M;i++){who[e[i].x].set(i);who[e[i].y].set(i);}
 for(int i=0;i<M;i++){
  K[i].reset();starts[0]=e[i].x;starts[1]=e[i].y;
  for(int j=i+1;j<M;j++){
   starts[2]=e[j].x;starts[3]=e[j].y;Bits F;
   if(!geometry(4,F))continue;
   K[i].set(j);Clique B;
   for(int x:{e[i].x,e[i].y})for(int y:{e[j].x,e[j].y})for(int s:{0,a,b}){
    int z=x+y+s;if(z<=N-b)B|=who[z];
    int t=abs(x-y)-s;if(t>=1)B|=who[t];
   }
   T[i][j]=~B;
  }
 }
 Clique C;for(int i=0;i<M;i++)C.set(i);
 dfs(C,0);cases++;
}
void show(){
 cerr<<N<<" "<<cases;
 for(int i=1;i<=5;i++)cerr<<" "<<calls[i];
 cerr<<" ok="<<accepted[5]<<" b="<<b<<" t="<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
int main(int argc,char**argv){
 N=atoi(argv[1]);assert(N>=12&&N<Z);
 int index=argc>2?atoi(argv[2]):0, mod=argc>3?atoi(argv[3]):1, p=0;
 for(b=2;b<=N-10;b++){
  for(a=1;a<b;a++)if(p++%mod==index)run();
  if(b%5==0)show();
 }
 show();
}
