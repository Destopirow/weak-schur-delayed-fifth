// Worker for a contiguous part of an LRAT stream. Not a proof checker.
// Arguments: file.cnf, count to omit, batch size, age in additions.
// All workers' stdout MUST be concatenated in order and fed to the
// official LRAT checker over file.cnf. Never accept a fragment alone.
// Untrusted streaming RUP-to-LRAT hint generator. The output is accepted
// only after a separate replay by the pinned official lrat-check.
// stdin: text RUP/DRAT with deletions; stdout: ASCII LRAT; stderr: stats.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cassert>
#include <ctime>
#include <algorithm>
#include <vector>
#include <unordered_map>
#include <chrono>
#include <sys/resource.h>
using namespace std;
using u64=uint64_t;
static int tok(FILE*f){
 int c;
 while((c=getc_unlocked(f))<=32)if(c==EOF)return INT32_MIN;
 if(c=='d')return INT32_MAX;
 if(c=='c'){while((c=getc_unlocked(f))!='\n'&&c!=EOF){}return tok(f);}
 bool neg=(c=='-');if(neg)c=getc_unlocked(f);
 if(c<'0'||c>'9'){fprintf(stderr,"bad input char %d\n",c);abort();}
 int x=0;while(c>='0'&&c<='9'){x=x*10+c-'0';c=getc_unlocked(f);}
 return neg?-x:x;
}
static void number(int n){
 if(n<0){putchar_unlocked('-');n=-n;}
 char b[16];int p=0;
 do{b[p++]='0'+n%10;n/=10;}while(n);
 while(p)putchar_unlocked(b[--p]);putchar_unlocked(' ');
}
static inline int enc(int x){return (abs(x)<<1)+(x<0);}
static inline int dec(int x){return (x&1)?-(x>>1):x>>1;}
static u64 hashkey(const vector<int>&v){
 u64 h=0;for(u64 a:v){
  a+=0x9e3779b97f4a7c15ULL;a=(a^(a>>30))*0xbf58476d1ce4e5b9ULL;
  a=(a^(a>>27))*0x94d049bb133111ebULL;h+=a^(a>>31);
 }return h;
}
struct Watch{int id,b;};
struct Machine{
 int n,m,lim=0,gen=0;
 int gap=0,period=0,stop=0;
 vector<int> date{0};vector<int> order;
 void reorganize(int age){
  for(auto&v:sig)v.clear();
  for(auto&L:lists)for(auto&v:L)v.clear();
  fill(live.begin(),live.end(),0);
  for(int id=1;id<(int)cls.size();id++){
   int*l=cls[id];if(!l||!l[0]||!l[1])continue;
   if(val[l[0]]>0||val[l[1]]>0)continue;
   if(val[l[0]]<0||val[l[1]]<0)continue;
   bool inactive=id>20000&&(date[id]==0||date[id]+age<(int)inputs);
   cold[id]=inactive;auto&ws=lists[inactive];
   int a=l[0],b=l[1];if(!(a&1))swap(a,b);
   if(inactive&&id<=m&&!l[2]&&(a&1)&&latent(a^1)&&!(b&1)&&b/2<=MAXQ){
    ws[a].push_back({id,b});continue;
   }
   ws[l[0]].push_back({id,l[1]});ws[l[1]].push_back({id,l[0]});
   addwatch(l[0]);addwatch(l[1]);
  }
 }
 vector<int*> cls{nullptr};
 vector<char> keep{1};
 vector<vector<Watch>> lists[2]; vector<char> cold{1};
 static constexpr int MAXQ=615;
 vector<vector<Watch>> sig;
 vector<vector<int>> defs;
 vector<int>back,live;
 bool latent(int z){return (z&1)==0&&z/2>MAXQ;}
 void subscribe(int z,int id){int q=cls[id][0]^cls[id][1]^(z^1);back[id]=sig[q].size();sig[q].push_back({id,z});}
 void addwatch(int z){
  if(!latent(z)||live[z/2]++)return;
  for(int id:defs[z/2])subscribe(z,id);
 }
 void delwatch(int z){
  if(!latent(z)||--live[z/2])return;
  for(int id:defs[z/2]){
   int q=cls[id][0]^cls[id][1]^(z^1);auto&s=sig[q];
   auto w=s.back();int k=back[id];s[k]=w;back[w.id]=k;s.pop_back();
  }
 }
 bool isfalse(int z){
  if(!val[z]&&latent(z)&&!live[z/2]){
   for(int id:defs[z/2])if(val[cls[id][0]^cls[id][1]^(z^1)]<0){
    set(z^1,id);props++;break;
   }
  }
  return val[z]<0;
 }
 vector<int> trail,why,seen,dels,hints,todo;
 vector<signed char> val;
 unordered_map<u64,int> lookup;
 u64 inputs=0,added=0,deleted=0,skipped=0,units=0,totalHints=0,props=0;
 chrono::steady_clock::time_point start=chrono::steady_clock::now();
 void stats(bool done=false){
  rusage ru;getrusage(RUSAGE_SELF,&ru);
  fprintf(stderr,"%s input %llu added %llu deleted %llu skipped %llu units %llu hints %llu prop %llu rss %ld KB sec %.2f\n",done?"LRAT_WRITTEN_NOT_CHECKED":"at",(long long)inputs,(long long)added,(long long)deleted,(long long)skipped,(long long)units,(long long)totalHints,(long long)props,ru.ru_maxrss,chrono::duration<double>(chrono::steady_clock::now()-start).count());fprintf(stderr,"cpu %.2f\n",double(clock())/CLOCKS_PER_SEC);fflush(stderr);
 }
 void set(int x,int r){assert(!val[x]);val[x]=1;val[x^1]=-1;why[x>>1]=r;order[x>>1]=trail.size();trail.push_back(x);}
 void undo(){
  while((int)trail.size()>lim){int x=trail.back();trail.pop_back();val[x]=val[x^1]=0;}
 }
 void commit(){for(int i=lim;i<(int)trail.size();i++)keep[why[trail[i]>>1]]=1;lim=trail.size();}
 int bcp(){
  int head[2]={lim,lim};
  while(head[1]<(int)trail.size()||head[0]<(int)trail.size()){
   int q=head[0]<(int)trail.size()?0:1;auto&ws=lists[q];int p=head[q]++;
   int a=trail[p]^1;
   if(q&&a/2<=MAXQ)for(auto x:sig[a]){
    if(val[x.b]<0)continue;
    if(val[x.b]>0)return x.id;
    set(x.b^1,x.id);props++;
   }
   auto&w=ws[a];int k=0,conflict=0;
   for(int i=0;i<(int)w.size();i++){
    Watch x=w[i];int id=x.id;if(cold[id]!=q)continue;
    if(val[x.b]>0){w[k++]=x;continue;}
    int*l=cls[id];if(!l){delwatch(a);continue;}
    int b=l[0]^l[1]^a;
    if(val[b]>0){w[k++]={id,b};continue;}
    int j=2;while(l[j]&&isfalse(l[j]))++j;
    if(l[j]){
     int z=l[j];delwatch(a);addwatch(z);l[j]=a;l[0]=b;l[1]=z;ws[z].push_back({id,b});continue;
    }
    w[k++]={id,b};
    if(val[b]<0){
     conflict=id;
     for(++i;i<(int)w.size();i++)w[k++]=w[i];break;
    }
    props++;set(b,id);
   }
   w.resize(k);if(conflict)return conflict;
  }
  return 0;
 }
 void flushdel(){
  if(dels.empty())return;
  number((int)cls.size()-1);fputs("d ",stdout);
  int k=0;for(int x:dels){if(k==8192){puts("0");number((int)cls.size()-1);fputs("d ",stdout);k=0;}number(x);k++;}
  puts("0");dels.clear();
 }
 // Keep every initial clause. Deleting selected learned clauses is only
 // a memory optimization. Even a hash collision can at worst drop an
 // unnecessary clause too soon, not authorize an invalid LRAT inference.
 void drop(const vector<int>&c){
  auto it=lookup.find(hashkey(c));if(it==lookup.end())return;
  int id=it->second;lookup.erase(it);if(keep[id])return;
  delete[]cls[id];cls[id]=nullptr;dels.push_back(id);++deleted;
 }
 int insert(vector<int>&c,bool learned){
  int id=cls.size();keep.push_back(!learned);date.push_back(inputs);
  bool chill=!learned&&id>20000; cold.push_back(chill);auto&ws=lists[chill];
  int j=0;
  for(int i=0;i<(int)c.size();i++){
   int x=c[i];if(learned)isfalse(x);if(val[x]>0){cls.push_back(nullptr);return 0;}
   if(!val[x]&&j<2){swap(c[j++],c[i]);}
  }
  int*l=new int[c.size()+1];copy(c.begin(),c.end(),l);l[c.size()]=0;cls.push_back(l);
  if(!j)return id;
  if(j==1){keep[id]=1;set(l[0],id);units++;}
  else{
   if(!learned&&c.size()==2){
    int a=l[0],b=l[1];if((a&1)==0)swap(a,b);
    if((a&1)&&latent(a^1)&&!(b&1)&&b/2<=MAXQ){
     defs[a/2].push_back(id);ws[a].push_back({id,b});
     if(live[a/2])subscribe(a^1,id);
     return 0;
    }
   }
   ws[l[0]].push_back({id,l[1]});ws[l[1]].push_back({id,l[0]});addwatch(l[0]);addwatch(l[1]);
   if(learned)lookup[hashkey(c)]=id;
  }
  return 0;
 }
 void write(const vector<int>&c,int conflict){
  ++gen;hints.clear();todo.clear();
  for(int x:c)seen[x>>1]=gen;
  // Postorder over assigned variables and closing markers.
  todo.push_back(-conflict);
  for(int*l=cls[conflict];*l;l++)if(val[*l]<0)todo.push_back(*l>>1);
  while(!todo.empty()){
   int a=todo.back();todo.pop_back();
   if(a<0){hints.push_back(-a);continue;}
   if(seen[a]==gen)continue;seen[a]=gen;
   int id=why[a];assert(id&&cls[id]);
   todo.push_back(-id);
   for(int*l=cls[id];*l;l++)if(val[*l]<0&&seen[*l>>1]!=gen)todo.push_back(*l>>1);
  }
  for(int id:hints)date[id]=inputs;
  for(int id:hints)if(cold[id]){
   int*l=cls[id];if(!l[0]||!l[1])continue;
   int a=l[0],b=l[1];if((a&1)==0)swap(a,b);
   // Recover the original binary if its one-way event constraint
   // contributed to a proof. The lazy subscriber may keep redundant
   // notifications; the LRAT checker is the only trusted verifier.
   cold[id]=0;
   lists[0][l[0]].push_back({id,l[1]});lists[0][l[1]].push_back({id,l[0]});
  }
  number(cls.size());for(int x:c)number(dec(x));number(0);
  for(int i:hints)number(i);puts("0");added++;totalHints+=hints.size();
 }
 void finish(int id){
  write({},id);stats(true);fflush(stdout);
  while(getchar_unlocked()!=EOF){}exit(0);
 }
 void learn(vector<int>&c){
  // IDs are global: one addition per source record. A root-satisfied
  // clause follows from the earliest satisfying root assignment.
  int first=0;for(int x:c)if(val[x]>0&&(!first||order[x>>1]<order[first>>1]))first=x;
  if(first){
   int id=why[first>>1];if(!id)abort();
   write(c,id);cls.push_back(nullptr);cold.push_back(1);keep.push_back(1);
   date.push_back(inputs);++skipped;return;
  }
  for(int x:c){
   if(val[x]>0){fprintf(stderr,"tautological proof clause, unsupported\n");abort();}
   if(!val[x])set(x^1,0);
  }
  int id=bcp();
  if(!id){fprintf(stderr,"NO RUP at input %llu\n",(long long)inputs);stats();exit(2);}
  write(c,id);undo();
  id=insert(c,true);if(!id)id=bcp();if(id)finish(id);
  commit();
 }
 void run(const char*name){
  FILE*f=fopen(name,"r");if(!f)abort();
  char head[4096];do{if(!fgets(head,sizeof head,f))abort();}while(head[0]=='c'||head[0]=='\n');
  if(sscanf(head,"p cnf %d %d",&n,&m)!=2)abort();
  sig.resize(MAXQ*2+2);defs.resize(n+1);back.resize(m+1);live.resize(n+1);for(auto&ws:lists)ws.resize(2*n+2);val.resize(2*n+2);why.resize(n+1);order.resize(n+1);seen.resize(n+1);
  cls.reserve(m+1000000);keep.reserve(m+1000000);
  vector<int>c;
  int bad=0;
  for(int i=0;i<m;i++){
   c.clear();int x;
   while((x=tok(f))){assert(-n<=x&&x<=n);c.push_back(enc(x));}
   if(!bad)bad=insert(c,false);else{cls.push_back(nullptr);keep.push_back(1);}
  }
  fclose(f);if(!bad)bad=bcp();if(bad)finish(bad);commit();stats();
  for(;;){
   c.clear();int x=tok(stdin);if(x==INT32_MIN)break;
   bool del=x==INT32_MAX;if(del)x=tok(stdin);
   while(x){assert(-n<=x&&x<=n);c.push_back(enc(x));x=tok(stdin);}
   if(del)drop(c);
   else{
   ++inputs;
   if((int)cls.size()!=m+(int)inputs)abort();
   if((int)inputs<=gap){
    // Deterministic prefix simulation; no claims from that prefix are
    // certified here. Its entire proof is emitted by preceding workers.
    int r=insert(c,true);if(!r)r=bcp();if(r){fprintf(stderr,"prefix already ends, no more batches\n");exit(5);}commit();
    if((int)inputs<=gap-stop)dels.clear();
    // Emit deletions consumed by the previous batch only now. This
    // prefix simulation is independent of temporary RUP propagation.
    if((int)inputs==gap){stats();flushdel();}
    continue;
   }
   if(period&&((inputs-gap-1)%period)==0)reorganize(period);
   learn(c);if(!((inputs-gap)%20000))stats();
   if(stop&&(int)inputs>=gap+stop){stats();fprintf(stderr,"BATCH_END_NOT_CHECKED\n");exit(4);}
  }
  }
  fprintf(stderr,"no terminal conflict\n");exit(3);
 }
};
int main(int argc,char**argv){
 if(argc!=5)return 1;
 setvbuf(stdin,nullptr,_IOFBF,1<<20);setvbuf(stdout,nullptr,_IOFBF,1<<20);
 Machine a;a.gap=atoi(argv[2]);a.stop=atoi(argv[3]);a.period=atoi(argv[4]);
 if(a.gap<0||a.stop<=0||a.gap%a.stop||a.period<0)return 1;
 a.run(argv[1]);
}
