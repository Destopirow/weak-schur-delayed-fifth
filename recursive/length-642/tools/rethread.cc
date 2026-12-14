// Untrusted postprocessor for Wave output. Not a proof checker.
// pack: ASCII LRAT on stdin -> compressed seekable CEL1 on stdout.
// trim: CEL1 file -> dense, backward-trimmed ASCII LRAT on stdout.
// Require the independent strict + Cake recheck on the unpacked proof.
// g++ -std=c++17 -O3 src/rethread.cc -lzstd -o out/rethread
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <charconv>
#include <vector>
#include <memory>
#include <string>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <limits>
#include <stdexcept>
#include <zstd.h>
using namespace std;
using U=uint32_t; using L=uint64_t;using B=unsigned char;
void need(bool v,const char*m="bad data"){if(!v)throw runtime_error(m);}
U low(size_t v){need(v<=0xffffff);return U(v);}
void w32(U u){for(int i=0;i<4;i++){putchar_unlocked(u&255);u>>=8;}}
U r32(FILE*f){U u=0;for(int i=0;i<4;i++){int c=getc_unlocked(f);need(c>=0,"truncated archive");u|=U(c)<<(i*8);}return u;}
struct Vec:vector<B>{
 void add(U x){need(x<=0xffffff);push_back(x);push_back(x>>8);push_back(x>>16);}
 U get(size_t i)const{need(i+3<=size());return U((*this)[i])+(U((*this)[i+1])<<8)+(U((*this)[i+2])<<16);}
};
struct Line{
 const char*p,*end;
 Line(const string&s):p(s.data()),end(p+s.size()){}
 void sep(){while(p<end&&(*p==' '||*p=='\t'||*p=='\r'))p++;}
 int number(){
  sep();int x=0;auto z=from_chars(p,end,x);need(z.ec==errc()&&z.ptr>p,"bad number");
  p=z.ptr;need(p==end||*p==' '||*p=='\t'||*p=='\r');return x;
 }
};
U dim(const char*name){
 ifstream f(name);string p,cnf;U n,m;need(bool(f>>p>>cnf>>n>>m)&&p=="p"&&cnf=="cnf"&&n&&m);
 return low(m);
}
void output(U n,bool minus=false){
 if(minus)putchar_unlocked('-');
 char b[24];int j=0;do{b[j++]=char('0'+n%10);n/=10;}while(n);
 while(j){putchar_unlocked(b[--j]);} putchar_unlocked(' ');
}
constexpr U MAGIC=0x314c4543; // CEL1
void pack(U m,U batch,int level,U limit=0){
 need(batch&&batch<=100000);
 w32(MAGIC);w32(m);Vec data;vector<B> buf;
 U count=0,id=m;L hints=0,packed=8;bool closed=false;
 auto flush=[&](){
  if(!count)return;
  need(data.size()<0x10000000);
  buf.resize(ZSTD_compressBound(data.size()));
  size_t len=ZSTD_compress(buf.data(),buf.size(),data.data(),data.size(),level);
  need(!ZSTD_isError(len));
  w32(count);w32(data.size());w32(len);
  need(fwrite(buf.data(),1,len,stdout)==len);
  packed+=12+len;count=0;data.clear();
 };
 // A consecutive-id LRAT sublanguage only. The original deletions are
 // irrelevant for pure RUP derivability; trim schedules its own.
 string line;
 while(getline(cin,line)){
  need(!closed,"after empty");Line q(line);int z=q.number();q.sep();
  if(q.p<q.end&&*q.p=='d')continue;
  need(z>0&&U(z)==++id&&id<=0xffffff,"non-dense ID");
  bool empty=true;
  for(int x;(x=q.number());){
   need(x>=-0x7fffff&&x<=0x7fffff);
   data.add(2*U(abs(x))+(x<0));empty=false;
  }
  data.add(0);U h=0;
  for(int x;(x=q.number());){need(x>0&&U(x)<id);data.add(U(x));h++;}
  need(h>0,"missing conflict");hints+=h;data.add(0);
  q.sep();need(q.p==q.end);
  closed=empty;if(++count>=batch||data.size()>=50000000)flush();
 }
 need(cin.eof()&& (closed|| (limit && id-m==limit)),"truncated input");
 need(!limit||id-m<=limit+int(closed),"oversized part");
 flush();w32(0);w32(id|(closed?0:0x80000000u));
 fprintf(stderr,"closed=%d ",int(closed));
 fprintf(stderr,"CEL1_PACKED_NOT_CHECKED additions=%u hints=%lu bytes=%lu\n",id-m,hints,packed+8);
}
struct Block{
 off_t offset;U start,count,raw,len;
};
struct Slice{size_t lo,sep,hi;};
struct Reader{
 FILE*file;vector<Block>blocks;Vec data;vector<B>buf;vector<Slice>rows;
 U n=0; bool closed=false;
 Reader(const char*name,U m){
  file=fopen(name,"rb");need(file,"open");need(r32(file)==MAGIC&&r32(file)==m);
  n=m;
  for(;;){
   U count=r32(file);if(!count)break;
   U raw=r32(file),len=r32(file);
   need(count<=100000&&n+count<=0xffffff&&raw&&len&&raw<0x10000000&&len<0x20000000);
   blocks.push_back({ftello(file),n+1,count,raw,len});
   need(fseeko(file,len,SEEK_CUR)==0);n+=count;
  }
  U flag=r32(file);closed=!(flag>>31);
  need(n>m&&(flag&0x7fffffffu)==n&&fgetc(file)==EOF&&feof(file),"CEL1 end");
 }
 ~Reader(){fclose(file);}
 void open(const Block&b){
  need(fseeko(file,b.offset,SEEK_SET)==0);buf.resize(b.len);data.resize(b.raw);
  need(fread(buf.data(),1,b.len,file)==b.len);
  auto z=ZSTD_decompress(data.data(),data.size(),buf.data(),buf.size());
  need(!ZSTD_isError(z)&&z==b.raw,"bad Zstd frame");
  rows.clear();size_t i=0;
  for(U j=0;j<b.count;j++){
   size_t lo=i;while(data.get(i))i+=3;size_t sep=i;i+=3;
   while(data.get(i)){i+=3;} need(i>sep+3);rows.push_back({lo,sep,i});i+=3;
  }
  need(i==data.size());
 }
};
void trim(U m,int nf,char** names){
 vector<unique_ptr<Reader>> files;U n=m;L hcount=0;
 for(int j=0;j<nf;j++){
  files.emplace_back(new Reader(names[j],n));n=files.back()->n;
  need(files.back()->closed==(j+1==nf),"missing or premature terminal shard");
 }
 vector<U>last(n+1),index(n+1);last[n]=n;
 for(int f=nf-1;f>=0;f--){ Reader& r=*files[f];
 for(auto q=r.blocks.rbegin();q!=r.blocks.rend();++q){
  auto&b=*q;r.open(b);
  for(U j=b.count;j;){
   --j;U id=b.start+j;if(!last[id])continue;
   auto a=r.rows[j];
   for(size_t k=a.sep+3;k<a.hi;k+=3){
    U u=r.data.get(k);need(u&&u<id,"invalid hint");
    if(!last[u])last[u]=id;
    hcount++;
   }
  }
 }
 Vec().swap(r.data);vector<B>().swap(r.buf);vector<Slice>().swap(r.rows);
 }
 vector<U>head(n+1);U ctr=m,used=0,deletes=0;
 // Last use becomes a linked list of clauses to be retired at each ID.
 for(U i=1;i<n;i++)if(last[i]){
  if(i<=m)used++;
  U z=last[i];last[i]=head[z];head[z]=i;
  index[i]=(i<=m?i:++ctr);
 }else if(i<=m){last[i]=head[m];head[m]=i;index[i]=i;}
 index[n]=++ctr;
 auto del=[&](U id){
  U x=head[id];while(x){
   output(index[id]);fputs("d ",stdout);
   for(U k=0;k<8192&&x;k++){output(index[x]);deletes++;x=last[x];}
   puts("0");
  }
 };
 del(m);
 for(auto&file:files){ Reader&r=*file;
 for(auto&b:r.blocks){
  r.open(b);
  for(U j=0;j<b.count;j++){
   U id=b.start+j;if(!index[id])continue;
   auto a=r.rows[j];need((a.lo==a.sep)==(id==n),"empty at wrong ID");
   output(index[id]);
   for(size_t k=a.lo;k<a.sep;k+=3){U x=r.data.get(k);need(x>=2);output(x>>1,x&1);}
   output(0);
   for(size_t k=a.sep+3;k<a.hi;k+=3){
    U x=r.data.get(k);need(x&&x<id&&index[x]);output(index[x]);
   }
   puts("0");if(id!=n)del(id);
  }
 }
 file.reset();
 }
 fprintf(stderr,"CEL1_TRIMMED_NOT_CHECKED input=%u used=%u additions=%u/%u hints=%lu deletes=%u\n",
  m,used,ctr-m,n-m,hcount,deletes);
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 setvbuf(stdout,nullptr,_IOFBF,1<<20);
 try{
  need(argc>=4,"pack <cnf> <batch> [level] or trim <cnf> <archive>");
  U m=dim(argv[2]);
  if(string(argv[1])=="pack")pack(m,stoul(argv[3]),argc>4?stoi(argv[4]):5);
  else if(string(argv[1])=="part"){
   need(argc>=5);U k=low(stoul(argv[4]));need(k);
   pack(low(m+low(stoul(argv[3]))),min(32768u,k),argc>5?stoi(argv[5]):5,k);
  }else if(string(argv[1])=="trim")trim(m,argc-3,argv+3);else need(false);
  need(fflush(stdout)==0&&!ferror(stdout));return 0;
 }catch(exception&e){fprintf(stderr,"CEL1 rejected: %s\n",e.what());return 1;}
}
