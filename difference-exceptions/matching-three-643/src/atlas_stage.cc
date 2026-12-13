// Layered extension of lex-minimum independent core, with checks that
// each individual new point can separately extend the core and that
// each pair can separately do so. The compatibility checks only delete
// tuples with an impossible subset.
#include <map>
#include "atlas_work.inc"
struct Frame{Graph g;Lin l;};
struct Profile{int slot;array<int,N> e;};
map<pair<int,array<int,N>>,int> index_of;
vector<Profile> opts;
vector<Frame> starts;
vector<unsigned char> feasible;
int mode;
I paircount,lines,max_s,max_frames;
void more(const Graph&g,const Lin&l){
 int n=g.n,m=n-Q;
 int lo=opts[g.id[n-1]].slot;
 for(int id=0;id<(int)opts.size();id++){
  auto&r=opts[id];if(r.slot<lo)continue;
  hits[n+1]++;int slot=m+r.slot;
  bool ok=true;
  for(int i=0;i<r.slot;i++)if(g.deg[i][r.e[i]]==(r.e[i]==2?1:4)){ok=false;break;}
  if(!ok)continue;
  int mask[4];
  for(int i=0;i<m;i++){
   int x=i+Q;
   int t=m==1?7:feasible[g.id[x]*opts.size()+id];
   for(int c=0;c<3;c++)if(g.deg[x][c]==(c==2?1:4))t&=~(1<<c);
   if(!t){ok=false;break;}
   mask[i]=t;
  }
  if(!ok)continue;
  int R=1;for(int i=0;i<m;i++)R*=3;
  for(int b=0;b<R;b++){
   int z=b;
   bool good=true;for(int i=0;i<m;i++){if(!(mask[i]>>(z%3)&1)){good=false;break;}z/=3;}
   if(!good)continue;
   Graph h=g;h.n++;h.id[n]=id;
   z=b;
   for(int i=0;i<n;i++){
    int c;
    if(i>=Q){c=z%3;z/=3;}else c=r.e[i];
    if(i>=Q||i<r.slot)h.deg[i][c]++;else h.deg[n][c]++;
    h.e[n][i]=h.e[i][n]=c;
   }
   for(int i=n;i>slot;i--)h.order[i]=h.order[i-1];
   h.order[slot]=n;
   if(!h.matching())continue;
   stars[n+1]++;
   Lin p=l;p.fresh(n);
   if(!h.eq(p,n))continue;
   tried[n+1]++;
   solve(h,p);
  }
 }
}
void accept(const Graph&g,const Lin&l){
 int n=g.n;
 if(n==Q){
  index_of.clear();opts.clear();starts.clear();
  mode=1;singles(g,l);
  max_s=max(max_s,(I)opts.size());max_frames=max(max_frames,(I)starts.size());
  if(stop<=Q+1)return;
  feasible.assign(opts.size()*opts.size(),0);
  mode=2;for(const auto&a:starts)more(a.g,a.l);
  if(stop<=Q+2||Q>=8)return;
  mode=3;for(const auto&a:starts)more(a.g,a.l);
 }else if(n==Q+1){
  int j=0;while(g.order[j]!=Q)j++;
  array<int,N> t{};for(int i=0;i<Q;i++)t[i]=g.e[Q][i];
  auto it=index_of.emplace(make_pair(j,t),opts.size());
  if(it.second)opts.push_back(Profile{j,t});
  starts.push_back(Frame{g,l});starts.back().g.id[Q]=it.first->second;
 }else if(n==Q+2&&mode==2){
  int a=g.id[Q],b=g.id[Q+1],c=g.e[Q][Q+1];
  feasible[a*opts.size()+b]|=1<<c;paircount++;
 }else more(g,l);
}
#include "atlas_diagnostics.inc"
