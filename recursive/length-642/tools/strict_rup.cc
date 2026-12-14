// A strict checker for the RUP-only, no-extension fragment of ASCII LRAT.
// One clause on each canonical DIMACS line. All IDs contiguous. No RAT.
// Every hint is either a genuinely unit clause, or the final conflict.
// The empty addition is checked by the same rule as all other additions.
#include <charconv>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <vector>
#include <memory>
#include <string>
#include <stdexcept>
using namespace std;
long long line_no;
void need(bool x,const char* msg){if(!x)throw runtime_error(msg);}
struct Row{
 const char *p,*end;
 explicit Row(const string&s):p(s.data()),end(p+s.size()){}
 void spaces(){while(p<end&&(*p==' '||*p=='\t'||*p=='\r'))p++;}
 bool word(const char*w){
  spaces();auto q=p;
  while(*w){if(q==end||*q!=*w)return false;q++;w++;}
  if(q!=end&&*q!=' '&&*q!='\t'&&*q!='\r')return false;
  p=q;return true;
 }
 int num(){
  spaces();int x=0;auto r=from_chars(p,end,x);
  need(r.ec==errc()&&r.ptr>p,"bad number");
  p=r.ptr;need(p==end||*p==' '||*p=='\t'||*p=='\r',"bad separator");
  return x;
 }
 void done(){spaces();need(p==end,"trailing fields");}
};
struct Verifier{
 int n=0,m=0;
 vector<unique_ptr<int[]>> clauses;
 vector<signed char> val;
 vector<int> touched,row;
 long long hints=0,adds=0,dels=0;
 int var(int x){need(x>=-n&&x<=n&&x,"literal out of range");return x<0?-x:x;}
 void put(int x){
  int i=var(x);need(!val[i],"assigned twice");
  val[i]=x>0?1:-1;touched.push_back(i);
 }
 void read(Row&r){
  row.clear();
  for(int a=r.num();a;a=r.num()){var(a);row.push_back(a);}
 }
 void store(){
  auto c=make_unique<int[]>(row.size()+1);
  for(size_t i=0;i<row.size();i++)c[i]=row[i];
  c[row.size()]=0;clauses.push_back(move(c));
 }
 const int* active(int id){
  need(id>0&&size_t(id)<clauses.size()&&clauses[id],"invalid, deleted or nonpositive hint ID");
  return clauses[id].get();
 }
 void load(const char*path){
  ifstream f(path);string line;line_no=1;
  need(bool(getline(f,line)),"absent CNF header");
  Row h(line);need(h.word("p")&&h.word("cnf"),"expected p cnf");
  n=h.num();m=h.num();h.done();need(n>0&&m>0,"bad dimensions");
  val.assign(size_t(n)+1,0);clauses.emplace_back(nullptr);
  for(int i=0;i<m;i++){
   line_no++;need(bool(getline(f,line)),"CNF truncated");
   Row q(line);read(q);q.done();store();
  }
  need(!getline(f,line)&&f.eof(),"CNF trailing data or I/O error");
 }
 void check(Row&r){
  // Falsify all literals of the proposed addition. With an empty
  // target, make NO initial assumptions; the chain must still conflict.
  for(int x:row)put(-x);
  bool conflict=false;
  for(int id=r.num();id;id=r.num()){
   need(!conflict,"hints beyond conflict");
   const int*l=active(id);int unit=0;hints++;
   for(;*l;l++){
    int x=*l;int a=val[x>0?x:-x];
    if(a==0){need(!unit||unit==x,"hint not unit");unit=x;}
    else need((a>0)!=(x>0),"hint already satisfied");
   }
   if(!unit)conflict=true;else put(unit);
  }
  r.done();need(conflict,"no final conflict");
  for(int i:touched)val[i]=0;touched.clear();
 }
 void run(bool pass){
  string line;line_no=0;bool closed=false;
  while(getline(cin,line)){
   ++line_no;need(!closed,"data after empty clause");
   Row r(line);int id=r.num();
   if(r.word("d")){
    need(id>0&&size_t(id)==clauses.size()-1,"deletion epoch");
    for(int d=r.num();d;d=r.num()){active(d);clauses[d].reset();dels++;}
    r.done();
   }else{
    need(id>0&&size_t(id)==clauses.size(),"nonconsecutive addition ID");
    read(r);check(r);closed=row.empty();store();adds++;
   }
   if(pass){cout<<line<<'\n';need(bool(cout),"output error");}
  }
  need(cin.eof()&&closed,"no terminal empty clause or input error");
  if(pass){cout.flush();need(bool(cout),"output error");}
  cerr<<"STRICT_RUP_VERIFIED input="<<m<<" additions="<<adds<<" deletions="<<dels
      <<" hints="<<hints<<" terminal="<<clauses.size()-1<<"\n";
 }
};
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 if(argc!=2&&(argc!=3||string(argv[2])!="--pass"))return 2;
 try{Verifier v;v.load(argv[1]);v.run(argc==3);return 0;}
 catch(const exception&e){cerr<<"STRICT_RUP_REJECTED line="<<line_no<<": "<<e.what()<<"\n";return 1;}
}
