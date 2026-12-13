// RUP checker for the five-colour weak Schur formula with a mask on a prefix.
// Usage: gzip -dc proof.rup.gz | ./rup N prefix.mask
// No SAT library, hash lookup or deletion rule is needed.
#include <algorithm>
#include <vector>
#include <cassert>
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <stdexcept>
#include <ctime>
using namespace std;
struct RUP{
 int nv;
 vector<vector<int>> f,watch;
 vector<int> val,trail;
 size_t head=0;
 RUP(int n) : nv(n),watch(2*n+1),val(n+1,0){}
 int value(int l){return l>0?val[l]:-val[-l];}
 bool setlit(int l){
  if(value(l)!=0)return value(l)>0;
  val[abs(l)]=l>0?1:-1;trail.push_back(l);return true;
 }
 bool propagate(){
  while(head<trail.size()){
   int l=-trail[head++]; // just became false
   auto &w=watch[nv+l];
   for(size_t j=0;j<w.size();){
    int id=w[j];auto &c=f[id];if(c[0]==l)swap(c[0],c[1]);assert(c[1]==l);
    if(value(c[0])>0){++j;continue;}
    size_t t=2;
    while(t<c.size() && value(c[t])<0)++t;
    if(t<c.size()){
     swap(c[t],c[1]);watch[nv+c[1]].push_back(id);
     w[j]=w.back();w.pop_back();
    }else{
     if(!setlit(c[0]))return false;
     ++j;
    }
   }
  }
  return true;
 }
 // C is simplified only by assignments entailed by the permanent formula.
 // return false if a permanent contradiction has been derived
 bool put(const vector<int>&C,bool prove=false){
  vector<int> c;
  for(int l:C){
   if(!l||l>nv||l< -nv)throw runtime_error("bad literal");
   if(value(l)>0)return true;
   if(!value(l))c.push_back(l);
  }
  if(prove){
   assert(head==trail.size());
   size_t base=trail.size();
   bool ok=true;
   for(int l:c)if(!setlit(-l)){ok=false;break;}
   if(ok&&propagate())throw runtime_error("line fails RUP");
   while(trail.size()>base){val[abs(trail.back())]=0;trail.pop_back();}
   head=base;
  }
  if(c.empty())return false;
  if(c.size()==1)return setlit(c[0])&&propagate();
  int id=f.size();f.push_back(c);watch[nv+c[0]].push_back(id);watch[nv+c[1]].push_back(id);
  return true;
 }
};
int main(int argc,char**argv){
 if(argc<3||argc>5)return 2;
 int n=stoi(argv[1]); string mask;ifstream mf(argv[2]);if(!(mf>>mask)||mask.size()>size_t(n)||n<=0||n>1000)throw runtime_error("invalid instance");
 auto v=[](int i,int c){return 5*(i-1)+1+c;};
 RUP r(5*n);bool open=true;
 for(int z=1;z<=n&&open;z++){
  vector<int> cls;
  for(int c=0;c<5;c++)cls.push_back(v(z,c));
  open=r.put(cls);
  for(int c=0;c<5&&open;c++){
   for(int d=0;d<c&&open;d++)open=r.put({-v(z,c),-v(z,d)});
   for(int x=1;x<z-x&&open;x++)open=r.put({-v(z,c),-v(x,c),-v(z-x,c)});
  }
 }
 for(int i=0;i<(int)mask.size()&&open;i++){
  int m=stoi(mask.substr(i,1),nullptr,16);
  if(m<=0||m>15)throw runtime_error("bad mask");
  for(int c=0;c<5&&open;c++)if(!(m>>c&1))open=r.put({-v(i+1,c)});
 }
 if(argc>=4&&string(argv[3])!="-"){
  ifstream ip(argv[3]);if(!ip)throw runtime_error("missing supports");
  int u,w;
  while(open && (ip>>u>>w)){
   if(u<1||w<1||u>n*5||w>n*5)throw runtime_error("invalid pair");
   open=r.put({-u,-w});
  }
 }
 if(open&&argc==5&&string(argv[4])=="next")open=r.put({v(mask.size()+1,4)});
 long long lines=0;int x;vector<int> c;
 while(open&&(cin>>x)){
  if(x==0){
   ++lines;
   try{open=r.put(c,true);}catch(...){cerr<<"failed on line "<<lines<<endl;throw;}
   c.clear();
  }else c.push_back(x);
 }
 if(open){cerr<<"no contradiction\n";return 1;}
 cout<<"VERIFIED n="<<n<<" prefix="<<mask.size()<<" lines="<<lines<<" sec="<<double(clock())/CLOCKS_PER_SEC<<'\n';
}
