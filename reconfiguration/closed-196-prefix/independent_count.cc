#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using B=__uint128_t; using U=uint64_t;
constexpr int NN=196,P=66;
int pos[P], rankof[197], fixedcolour[197], option[P], vertex[P][4];
vector<pair<int,int>> one[P];
vector<int> two[P][P];
B adj[128];
B power(int i){assert(0<=i&&i<128);return B(1)<<i;}
int first(B x){assert(x);return U(x)?__builtin_ctzll(U(x)):64+__builtin_ctzll(U(x>>64));}
int bits(B x){return __builtin_popcountll(U(x))+__builtin_popcountll(U(x>>64));}
string dec(B n){return n<10?string(1,'0'+int(n)):dec(n/10)+char('0'+int(n%10));}
struct Cache{B key,result;U gen;};
constexpr U Sz=1<<16;
Cache H[Sz]; U gen=0,visits=0;
U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
void init(){
 fill(rankof,rankof+197,-1);int q=0;
 for(int i=68;i<=134;++i)if(i!=69){rankof[i]=q;pos[q++]=i;}
 assert(q==P);
 for(int a=1;a<=NN;++a)for(int b=a+1;a+b<=NN;++b){
    int tmp[3]={a,b,a+b},k=0,f=0,opt[3],fix[3];
    for(int i:tmp)if(rankof[i]<0)fix[f++]=i;else opt[k++]=rankof[i];
    assert(k<3);if(k==1)one[opt[0]].emplace_back(fix[0],fix[1]);
    if(k==2){if(opt[0]>opt[1])swap(opt[0],opt[1]);two[opt[0]][opt[1]].push_back(fix[0]);}
 }
}
void edge(int a,int b){adj[a]|=power(b);adj[b]|=power(a);}
int graph(const string&W,const string&V){
 fill(fixedcolour,fixedcolour+197,-1);fill(adj,adj+128,0);
 for(int i=1;i<=66;++i)fixedcolour[i]=W[i-1]-'0';
 for(int i=137;i<=196;++i)fixedcolour[i]=V[i-137]-'0';
 fixedcolour[69]=fixedcolour[135]=0;fixedcolour[67]=fixedcolour[136]=4;
 int m=0;
 for(int j=0;j<P;++j){
   int o=15;
   for(auto [a,b]:one[j]){
     int c=fixedcolour[a];assert(c>=0&&fixedcolour[b]>=0);
     if(fixedcolour[b]==c&&c<4)o&=~(1<<c);
   }
   option[j]=o;B t=0;
   for(int c=0;c<4;++c)if(o>>c&1){
     assert(m<127);vertex[j][c]=m;
     for(B x=t;x;x&=x-1)edge(m,first(x));
     t|=power(m++);
   }
   for(int k=0;k<j;++k){
     int o2=option[k]&o;
     if(!o2)continue;
     for(int f:two[k][j]){
       int c=fixedcolour[f];assert(c>=0);
       if(o2>>c&1)edge(vertex[k][c],vertex[j][c]);
     }
   }
 }
 assert(m<=99);return m;
}
B count(B x){
 ++visits;
 if(!x)return 1;
 if(!(x&(x-1)))return 2;
 auto &m=H[(mix(U(x))^mix(U(x>>64)))&(Sz-1)];
 if(m.gen==gen&&m.key==x)return m.result;
 int isol=0,best=0,i=0;B live=x;
 for(B q=x;q;q&=q-1){
    int k=first(q),d=bits(adj[k]&x);
    if(!d){++isol;live^=power(k);}
    else if(d>=best){best=d;i=k;}
 }
 B value=0;
 if(isol)value=count(live)<<isol;
 else {
   B comp=power(i),q=comp;
   while(q){int k=first(q);q&=q-1;B z=x&adj[k]&~comp;q|=z;comp|=z;}
   if(comp!=x)value=count(comp)*count(x^comp);
   else {B z=x^power(i);value=count(z)+count(z&~adj[i]);}
 }
 m={x,value,gen};return value;
}
int main(int argc,char**argv){
 if(argc!=4)return 2;init();
 vector<string>A,C;string w;
 ifstream s(argv[1]),g(argv[2]),in(argv[3]);
 while(s>>w)A.push_back(w);
 while(g>>w)C.push_back(w);
 int a,b,c,d;B total=0,lo=~B(0),hi=0;
 assert(A.size()==29931&&C.size()==9084);
 while(in>>a>>b>>c>>d){
  assert(c==0&&d==0);++gen;
  const int n=graph(A.at(a),C.at(b));
  B k=count(power(n)-1);total+=k;lo=min(lo,k);hi=max(hi,k);
  if(gen%200000==0)cerr<<gen<<" "<<dec(total)<<" "<<visits<<"\n";
 }
 assert(gen==2306640);
 cout<<"INDEPENDENT_TOTAL "<<dec(total)<<" LABELLED "<<dec(total*120)<<" MIN "<<dec(lo)<<" MAX "<<dec(hi)<<"\n";
}
