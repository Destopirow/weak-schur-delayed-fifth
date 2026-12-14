// Grouped exact weak four-word census / simultaneous single and pair supports.
// Disjoint Cartesian leaves are counted in bulk. GNU C++17, assertions on.
#include <cstdlib>
#include <cstdio>
#include <cstdint>
#include <ctime>
#include <map>
#include <algorithm>
#include <cassert>
#include <string>
using namespace std;
using U=unsigned long long;
using Code=uint32_t;
int n,g,threshold;
U full,head,limit,calls,words,cubes,lone;
U disallow[64][64];
inline U bit(int x){return U(1)<<x;}
inline int first(U x){assert(x);return __builtin_ctzll(x);}
inline int count(U x){return __builtin_popcountll(x);}
struct Group{
 U num=0,boxes=0,possible[4]={};
 alignas(32) U joint[4][64][4]={};
};
map<Code,Group> groups;
struct Bin { Group *row=nullptr; int idx[4]={0,1,2,3}; };
struct State{
 U A[4]={},R[4]={},D[4],free;int used=0;
 unsigned choices(int p)const{
    return ((D[0]>>p)&1)|(((D[1]>>p)&1)<<1)|(((D[2]>>p)&1)<<2)|(((D[3]>>p)&1)<<3);
 }
 bool set(int p,int c){
    U q=bit(p);assert(q&free&D[c]);
    for(int i=0;i<4;i++)if(i!=c)D[i]&=~q;
    while(q){
       int x=first(q),j=__builtin_ctz(choices(x));
       U b=bit(x);assert((free&b)&&choices(x)==(1U<<j));
       q^=b;free^=b;used|=1<<j;
       U z=0;
       for(U prev=A[j];prev;prev&=prev-1)z|=disallow[x][first(prev)];
       z&=D[j]&free;
       A[j]|=b;R[j]|=bit(63-x);
       D[j]^=z;
       U t=D[(j+1)&3],u=D[(j+2)&3],v=D[(j+3)&3];
       if(z&~(t|u|v))return false;
       q|=z&~((t&u)|((t|u)&v));
    }
    return true;
 }
 void record(Bin &bin)const{
    assert(!(free&head));
    int *idx=bin.idx;
    if(!bin.row){
    int id[4]={};
    sort(idx,idx+4,[&](int a,int b){return first((A[a]&head)|bit(63))<first((A[b]&head)|bit(63));});
    assert(A[idx[2]]&head); // WS(2)=8 and g>=9; also checked here.
    for(int i=0;i<4;i++)id[idx[i]]=i;
    Code key=0;
    for(int x=1;x<=g;x++)key=(key<<2)|id[__builtin_ctz(choices(x))];
    bin.row=&groups[key];
    }
    auto &G=*bin.row;alignas(32) U V[4];for(int i=0;i<4;i++)V[i]=D[idx[i]];
    U a=D[0],b=D[1],c=D[2],d=D[3];
    U four=free&a&b&c&d,many=free&((a&b&(c|d))|(c&d&(a|b)));
    int twos=count(free&~many)+2*count(four);
    assert(twos<64);
    U k=bit(twos);
    for(U z=many&~four;z;z&=z-1){assert(k<=~U(0)/3);k*=3;}
    assert(words<=~U(0)-k);
    words+=k;cubes++;lone+=(k==1);
    G.num+=k;G.boxes++;
    for(int i=0;i<4;i++){
      G.possible[i]|=V[i];
      for(U t=V[i];t;t&=t-1){
         auto row=G.joint[i][first(t)];
         for(int j=0;j<4;j++)row[j]|=V[j];
      }
    }
 }
 int active(U X)const{
    while(X){
       int x=first(X);
       for(int c=0;c<4;c++)if((D[c]&bit(x))&&(((D[c]^bit(x))<<x)&D[c]))return x;
       X&=X-1;
    }
    return 0;
 }
 bool run(Bin *track=nullptr)const{
   Bin tmp; if(!track&&!(free&head))track=&tmp;
   if(++calls>limit)return false;
   if(!free){record(*track);return true;}
   U a=D[0],b=D[1],c=D[2],d=D[3];
   U many=(a&b&(c|d))|(c&d&(a|b));
   U pool=free&head;int p;
   if(pool){p=first((pool&~many)?(pool&~many):pool);}
   else if(count(free)<=threshold){
      p=active(free&~many);
      if(!p)p=active(free&many);
      if(!p){record(*track);return true;}
   }else p=first((free&~many)?(free&~many):free);
   unsigned avail=choices(p),unused=avail&~unsigned(used);
   for(unsigned w=(avail&used)|(unused&-unused);w;w&=w-1){
      State t=*this;
      if(t.set(p,__builtin_ctz(w))&&!t.run(track))return false;
   }
   return true;
 }
};
int main(int argc,char**argv){
 assert(argc>=5);
 n=atoi(argv[1]);g=atoi(argv[2]);threshold=atoi(argv[3]);limit=strtoull(argv[4],0,10);
 assert(9<=g&&g<=16&&g<=n&&n<=61);
 full=bit(n+1)-2;head=bit(g+1)-2;
 for(int x=1;x<=n;x++)for(int y=x+1;x+y<=n;y++){
     const int z=x+y;
     disallow[x][y]|=bit(z);disallow[y][x]|=bit(z);
     disallow[x][z]|=bit(y);disallow[z][x]|=bit(y);
     disallow[y][z]|=bit(x);disallow[z][y]|=bit(x);
 }
 State s;for(auto&d:s.D)d=full;s.free=full;
 for(int j=5;j<argc;j++){
    int p=atoi(argv[j]);assert(p/10==j-4&&p/10<=g&&p%10>=0&&p%10<=3);
    if(s.free&bit(p/10)){assert((s.D[p%10]&bit(p/10))&&s.set(p/10,p%10));}
    else assert(s.choices(p/10)==(1U<<(p%10)));
 }
 bool ok=s.run();
 fprintf(stderr,"n %d g %d threshold %d complete %d calls %llu groups %zu words %llu cubes %llu lone %llu cpu %.4f\n",n,g,threshold,ok,calls,groups.size(),words,cubes,lone,double(clock())/CLOCKS_PER_SEC);
 if(!ok)return 2;
 for(auto &[key,F]:groups){
    printf("G %u %llu ",key,F.num);
    for(int i=1;i<=n;i++){
       int m=0;
       for(int c=0;c<4;c++)if(F.possible[c]&bit(i))m|=1<<c;
       printf("%x",m);
    }
    puts("");
    for(int i=1;i<=n;i++)for(int c=0;c<4;c++)if(F.possible[c]&bit(i)){
       for(int d=0;d<4;d++){
          U v=F.possible[d]&~F.joint[c][i][d]&~(bit(i+1)-1);
          for(;v;v&=v-1)printf("P %d %d\n",4*(i-1)+c+1,4*(first(v)-1)+d+1);
       }
    }
 }
}
