// A common-tree four-colour verifier for a family of preselected fifth sets.
// The input list is untrusted at the caller: the caller validates coverage.
// Only 0 with an uncapped search is a refutation. Returns 1 with a witness.
// Command: orbit4 N K cap mode [code ...], code=10*site+colour pins.
#include <algorithm>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <numeric>
#include <type_traits>
#include <random>
#include <vector>
#if !defined(PORTABLE) && defined(__AVX512VBMI2__) && defined(__AVX512VL__)
#include <immintrin.h>
#define FAST512 1
#endif
using namespace std;
using M=bitset<256>;
using L=unsigned long long;
M full,odd,special[256],req[256],omit[256],universe,masknot[256];
int n,k,m,mode,balance=2,shift=0;
L ticks,cap,elims,reviews,sp;
#ifdef FAST512
struct Align{__m256i i,j,u,v;} pos[256];
inline __m256i cvt(const M&q){__m256i v;memcpy(&v,&q,sizeof v);return v;}
inline M comb(const M&F,const M&R,int x){
  auto a=cvt(F),b=cvt(R),z=_mm256_setzero_si256();
  const auto &w=pos[x];auto o=_mm256_set1_epi64x(1);
  auto i0=_mm256_permutex2var_epi64(b,w.i,a);
  auto i1=_mm256_permutex2var_epi64(b,_mm256_add_epi64(w.i,o),a);
  auto j0=_mm256_permutex2var_epi64(a,w.j,z);
  auto j1=_mm256_permutex2var_epi64(a,_mm256_add_epi64(w.j,o),z);
  auto h=_mm256_or_si256(_mm256_shrdv_epi64(i0,i1,w.u),_mm256_shrdv_epi64(j0,j1,w.v));
  M v;static_assert(is_trivially_copyable_v<M>);memcpy(static_cast<void*>(&v),&h,sizeof v);return v;
}
#else
inline M comb(const M&F,const M&R,int x){return F<<x | F>>x | R>>(256-x);}
#endif
void init(){
 for(int x=1;x<=208;x++){
    masknot[x].set();masknot[x].reset(x);
    if(x<=n){full.set(x);if(x&1)odd.set(x);}
#ifdef FAST512
    static_assert(sizeof(M)==sizeof(__m256i));
    auto seq=_mm256_setr_epi64x(0,1,2,3);
    pos[x]={_mm256_add_epi64(seq,_mm256_set1_epi64x((256-x)/64)),
            _mm256_add_epi64(seq,_mm256_set1_epi64x(x/64)),
            _mm256_set1_epi64x((256-x)%64),_mm256_set1_epi64x(x%64)};
#endif
    for(int y=1;y<=208;y++){
        M f,r,t;f.set(y);r.set(256-y);t.set(abs(x-y));if(x+y<256)t.set(x+y);
        assert(comb(f,r,x)==t);
    }
 }
}
struct State{
 M A[4],R[4],D[4]; // processed, reversal, potential labels
 M must,done,Q,live;
 int names=0;
 inline int avail(int x)const{return D[0][x]+2*D[1][x]+4*D[2][x]+8*D[3][x];}
 inline void assign(int x,int c){
   assert(must[x]&&D[c][x]&&!done[x]);
   for(int j=0;j<4;j++)if(j!=c)D[j].reset(x);
   Q.set(x);
 }
 inline M multi()const{return (D[0]&D[1]) | (D[2]&D[3]) | ((D[0]|D[1])&(D[2]|D[3]));}
 inline bool refine(M next){
   if(next.none())return false;
   live=next;reviews++;
   // All formerly marked required sites stay required.
   M h=full;
   for(int j=live._Find_first();j<256;j=live._Find_next(j))h&=req[j];
   M add=h&~must;
   if((add&~(D[0]|D[1]|D[2]|D[3])).any())return false;
   Q|=add&~multi();must=h;
   return true;
 }
 inline bool prop(){
  while(Q.any()){
    int x=Q._Find_first();Q.reset(x);
    int c=__builtin_ctz(avail(x));
    M z=comb(A[c],R[c],x)&D[c]&masknot[x];
    if(!(x&1)&&A[c][x/2]&&(3*x/2>=256||!A[c][3*x/2]))z.reset(x/2);
    A[c].set(x);R[c].set(256-x);names|=1<<c;done.set(x);
    D[c]&=~z;
    M p=D[(c+1)&3],q=D[(c+2)&3],r=D[(c+3)&3];
    auto bad=z&~(p|q|r);
    if(bad.any()){
       if((bad&must).any())return false;
       M next=live;
       for(int w=bad._Find_first();w<=n;w=bad._Find_next(w))next&=omit[w];
       elims++;
       if(!refine(next))return false;
    }
    Q|=z&must&~((p&q)|((p|q)&r));
  }
  return true;
 }
 inline int pick()const{
    M pool=must&~done;
    int a=(done&odd).count(),b=(done&~odd).count();
    if(balance>0){
      if(balance*a+1<b&&(pool&odd).any())pool&=odd;
      if(balance*b+1<a&&(pool&~odd).any())pool&=~odd;
    }
    M p=D[0]&D[1],q=D[2]&D[3],s=D[0]|D[1],t=D[2]|D[3];
    M four=p&q,many=(p&t)|(q&s),few=pool&~many;
    M use=few;if(use.none()){use=pool&~four;if(use.none())use=pool;}
    M two=(must&~done)&~many;
    L best=0; int v=0,l=k;
    for(int x=use._Find_first();x<=n&&l>0;x=use._Find_next(x),--l){
      L sc=1;
      for(int c=0;c<4;c++)if(D[c][x]){
        M e=comb(A[c],R[c],x)&D[c]&must&masknot[x];
        sc*=8+48*(e&two).count()+3*(e&many).count()-2*(e&four).count();
      }
      if(sc>best){best=sc;v=x;}
    }
    assert(v);return v;
 }
 int finish()const{
    int v=0,t0=10000,w=live.count();
    for(int j=live._Find_first();j<256;j=live._Find_next(j))if(req[j]==done){
      int val[209]={};
      for(int x=1;x<=n;x++){
        val[x]=special[j][x]?4:__builtin_ctz(avail(x));
        assert(special[j][x]||done[x]);
      }
      for(int x=1;x<=n;x++)for(int y=x+1;x+y<=n;y++)
        assert(val[x]!=val[y]||val[y]!=val[x+y]);
      printf("WITNESS %d ",j);for(int x=1;x<=n;x++)printf("%d",val[x]);puts("");fflush(stdout);
      return 0;
    }
    for(int x=1;x<=n;x++)if(!done[x]){
        int u=(live&omit[x]).count();
        if(u&&u<w&&abs(w-2*u)<t0)t0=abs(w-2*u),v=x;
    }
    assert(v);return v;
 }
 int search(int dep=0){
   if(++ticks>cap)return -1;
   if(ticks%10000000==0){fprintf(stderr,"steps %llu cuts %llu splits %llu time %.3f\n",ticks,elims,sp,(double)clock()/CLOCKS_PER_SEC);fflush(stderr);}
   if(!prop())return 0;
   if(must==done){
      int x=finish();if(!x)return 1;sp++;
      for(int i=0;i<2;i++){State t=*this;if(t.refine(live&(i?omit[x]:~omit[x]))){int z=t.search(dep+1);if(z)return z;}}
      return 0;
   }
   int x=pick(),p=avail(x),r=p&~names;
   for(int c=(p&names)|(r&-r);c;c&=c-1){
      State t=*this;int j=__builtin_ctz(c);t.assign(x,j);int z=t.search(dep+1);
      if(dep<shift){fprintf(stderr,"node %d %d %d %d %llu\n",dep,x,j,z,ticks);fflush(stderr);}
      if(z)return z;
   }
   return 0;
 }
 double sample(mt19937_64&rng){
    double a=1,b=1;
    for(;;){
       ++ticks;
       if(!prop())return b;
       if(must==done){
         int x=finish();if(!x)return b;sp++;a*=2;b+=a;
         if(!refine(live&((rng()&1)?omit[x]:~omit[x])))return b;
         continue;
       }
       int x=pick(),p=avail(x),r=p&~names,cs=(p&names)|(r&-r),n0=__builtin_popcount(cs);
       a*=n0;b+=a;
       for(int i=rng()%n0;i>0;i--)cs&=cs-1;
       assign(x,__builtin_ctz(cs));
    }
 }
};
int main(int argc,char**argv){
 assert(argc>=5); n=atoi(argv[1]);k=atoi(argv[2]);cap=strtoull(argv[3],0,10);mode=atoi(argv[4]);
 assert(1<=n&&n<=208&&k>0);init();
 if(auto q=getenv("ORBIT_BAL"))balance=atoi(q);
 if(auto q=getenv("ORBIT_TRACE"))shift=atoi(q);
 assert(scanf("%d",&m)==1&&m>=1&&m<=256);
 for(int j=0;j<m;j++){
    int r;assert(scanf("%d",&r)==1&&0<=r&&r<=n);
    while(r--){int x;assert(scanf("%d",&x)==1&&1<=x&&x<=n&&!special[j][x]);special[j].set(x);omit[x].set(j);}
    req[j]=full&~special[j];universe|=req[j];
    for(int x=1;x<=n;x++)if(special[j][x])
       for(int y=x+1;x+y<=n;y++)assert(!special[j][y]||!special[j][x+y]);
 }
 M all;for(int j=0;j<m;j++)all.set(j);
 State s;for(auto&d:s.D)d=universe;assert(s.refine(all));
 for(int i=5;i<argc;i++){int t=atoi(argv[i]);assert(t>0&&t/10<=n&&t%10<4);s.assign(t/10,t%10);}
 if(mode>0){
   mt19937_64 rng(2391266);vector<double>a;
   for(int t=0;t<mode;t++){State p=s;a.push_back(p.sample(rng));}
   sort(a.begin(),a.end());
   printf("samples %d median %.5g p99 %.5g max %.5g mean %.5g ",mode,a[mode/2],a[99*mode/100],a.back(),accumulate(a.begin(),a.end(),0.)/mode);
 }else{
   int z=s.search();printf("n %d family %d common %zu k %d bal %d result %d ",n,m,s.must.count(),k,balance,z);
 }
 printf("ticks %llu cuts %llu reviews %llu splits %llu cpu %.4f\n",ticks,elims,reviews,sp,(double)clock()/CLOCKS_PER_SEC);
}
