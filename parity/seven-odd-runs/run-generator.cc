// Five-colour odd runs: enumerate all run skeletons and compatible even palettes.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <ctime>
#include <array>
#include <vector>
#include <string>
#include <cassert>
using namespace std;
using B=__uint128_t;using I=long long;
int N,L,M,R,C[20],a[20],b[20],p[5]={1,3,9,24,67};
I found[10],surv[10],valid[10],emitted,limit;B all;B mask[5];
B rangeof(int i,int j){if(i>j||i>L)return 0;return ((B(1)<<min(j,L))-1)^((B(1)<<(i-1))-1);}
int first(B m){return uint64_t(m)?1+__builtin_ctzll(uint64_t(m)):65+__builtin_ctzll(uint64_t(m>>64));}
struct Ban {B M[5]={};};
vector<Ban> prior;
void read(string fn){
 ifstream in(fn);assert(in.good());string word;
 while(in>>word){
  Ban T;int ix=0;
  for(auto it=word.rbegin();it!=word.rend();++it){
   int z=(*it<='9')?*it-'0':*it-'a'+10;
   for(int j=0;j<4;j++,ix++)if(z>>j&1){
    assert(ix<5*L);T.M[ix%5]|=B(1)<<(ix/5);
   }
  }
  prior.push_back(T);
 }
}
I steps,eliminated;int hot[5][5];
inline bool contains(const Ban&v){
 return ((v.M[4]&~mask[4]) | (v.M[3]&~mask[3]) | (v.M[2]&~mask[2]) | (v.M[1]&~mask[1]) | (v.M[0]&~mask[0]))==0;
}
inline bool covered(){
 int&h=hot[C[R-2]][C[R-1]];
 if(contains(prior[h]))return true;
 for(int z=0;z<(int)prior.size();z++){
  auto&v=prior[z];
  if(v.M[4]&~mask[4])continue;
  if(v.M[3]&~mask[3])continue;
  if(v.M[2]&~mask[2])continue;
  if(v.M[1]&~mask[1])continue;
  if(v.M[0]&~mask[0])continue;
  h=z;return true;
 }
 return false;
}
bool check(){
 B cover=0;
 for(int c=0;c<5;c++)cover|=all&~mask[c];
 if(cover!=all)return false;
 B prev=0;int last=0;
 for(int c=0;c<5;c++){
  B ok=all&~mask[c]&~rangeof(1,last);
  if(!ok)return false;
  last=first(ok);
  if(last>p[c])return false;
  if((prev&rangeof(1,last-1))!=rangeof(1,last-1))return false;
  prev|=all&~mask[c];
 }
 return true;
}
void go(int k,int i,int used){
 if(k==R-2&&((++steps&1048575)==0))
  cerr<<"step "<<steps<<" e="<<eliminated<<" leaves="<<emitted<<" t="<<clock()/double(CLOCKS_PER_SEC)<<endl;
 if(k==R){
  assert(i==M+1);
  int d=__builtin_popcount(used);surv[d]++;
  if(covered()){++eliminated;return;} if(emitted++<limit){
   cout<<R;
   for(int j=0;j<R;j++)cout<<' '<<C[j]<<':'<<b[j]-a[j]+1;
   cout<<' ';
   constexpr char ABC[]="0123456789abcdefghijklmnopqrstuv";
   for(int z=0;z<L;z++){
    int base=0;for(int c=0;c<5;c++)if(!(mask[c]>>z&1))base|=1<<c;
    cout<<ABC[base];
   }
   cout<<'\n';
  }
  return;
 }
 for(int c=0;c<5;c++){
  if(k&&C[k-1]==c)continue;
  C[k]=c;int rem=R-k-1;
  int lo=rem?i:M;
  int hi=min(i+p[c]-1,M-rem);
  if(k==0)hi=min(hi,34);
  if(k==R-2){hi=min(hi,82);lo=max(lo,M-(c==4?24:67));}
  if(k==R-3)hi=min(hi,79);
  if(k==R-4)hi=min(hi,76);
  if(k==R-5)hi=min(hi,67);
  if(k==R-6)hi=min(hi,67);
  if(lo>hi)continue;
  for(int j=lo;j<=hi;j++){
   a[k]=i;b[k]=j;B old=mask[c];
   B ban=rangeof(1,j-i)|rangeof(2*i,2*j-2);
   for(int g=0;g<k;g++)if(C[g]==c)ban|=rangeof(i-b[g],j-a[g])|rangeof(i+a[g]-1,j+b[g]-1);
   mask[c]|=ban;
   if(!rem)found[__builtin_popcount(used|(1<<c))]++;
   bool can=check();mask[c]=old;
   if(!can)break;
   mask[c]|=ban;go(k+1,j+1,used|(1<<c));mask[c]=old;
  }
 }
}
int main(int argc,char**argv){
 N=atoi(argv[1]);L=N/2;M=N-L;assert(67<=L&&M<120);all=rangeof(1,L);
 R=atoi(argv[2]);assert(2<=R&&R<=10);limit=atoll(argv[3]);
 assert(R==7&&N>=170&&argc>=5);for(int j=4;j<argc;j++)read(argv[j]);
 go(0,1,0);
 cerr<<"uncovered "<<emitted<<endl;
 for(int c=1;c<=5;c++)cerr<<N<<' '<<R<<' '<<c<<' '<<found[c]<<' '<<surv[c]<<endl;
}
