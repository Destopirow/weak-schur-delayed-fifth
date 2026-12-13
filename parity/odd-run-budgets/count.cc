#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using Row=array<int,83>;
int L;
vector<string> O;
array<array<int,5>,83> accepts;
int seed[67];
long long counts[6],union_size,common;
int all;
void visit(int j, Row B,int mask){
  if(j>L){
    ++union_size;
    common+=(mask==all);
    for(int t=0;t<int(O.size());t++)counts[t]+=((mask>>t)&1);
    return;
  }
  for(int c=0;c<5;c++){
    const int next=mask&accepts[j][c];
    if(!next || (B[j]>>c&1))continue;
    Row C=B;
    // Tail-tail sums exceed the domain; only a low seed site
    // participates in new restrictions with a newly placed tail site.
    for(int k=j+1;k<=L;k++)if(seed[k-j]==c)C[k]|=1<<c;
    visit(j+1,C,next);
  }
}
vector<string> shapes(int N){
 const string lead(34,'4'),t(9,'2'),u(24,'3'),short1(3,'1');
 if(N==134)return {lead+t+u,lead+u+t};
 if(N==152)return {lead+t+u+t};
 vector<string> R;
 array<string,3> tail{t,u,t};
 for(int a=0;a<4;a++){
   for(int b=(N==158?4:a+1);b<=(N==158?4:3);b++){
     string s=lead;
     for(int i=0;i<4;i++){if(i==a||i==b)s+=short1;if(i<3)s+=tail[i];}
     R.push_back(s);
   }
 }
 return R;
}
void count(int N,const vector<string>& seeds){
 O=shapes(N);L=N/2;assert(!O.empty()&&O.size()<=6);
 all=(1<<O.size())-1;
 fill(counts,counts+6,0);union_size=common=0;
 for(auto& r:accepts)r.fill(all);
 for(int t=0;t<int(O.size());t++){
   assert(O[t].size()==size_t(L));
   for(int i=1;i<=L;i++)for(int j=i+1;j<=L;j++)if(O[t][i-1]==O[t][j-1]){
       const int c=O[t][i-1]-'0';
       accepts[j-i][c]&=~(1<<t);
       if(i+j-1<=L)accepts[i+j-1][c]&=~(1<<t);
   }
 }
 for(int j=1;j<=66;j++)assert(accepts[j][4]==0);
 for(const auto&s:seeds){
   int M=all;
   for(int i=1;i<=66;i++){
      seed[i]=s[i-1]-'0';assert(0<=seed[i]&&seed[i]<4);
      M &= accepts[i][seed[i]];
   }
   if(!M)continue;
   Row B{};
   for(int i=1;i<=66;i++)for(int j=max(i+1,67-i);j<=min(66,L-i);j++)
      if(seed[i]==seed[j])B[i+j]|=1<<seed[i];
   visit(67,B,M);
 }
 long long sum=0;
 cout<<"N="<<N<<" fibres";
 for(int i=0;i<int(O.size());i++){sum+=counts[i];cout<<' '<<counts[i];}
 cout<<" union "<<union_size<<" intersection "<<common<<" orbits "<<sum<<" labelled "<<120*sum<<endl;
 if(N==134)assert(sum==59862&&common==29931);
 if(N==152)assert(sum==311946&&common==311946);
 if(N==158)assert(sum==12516024&&common==3129006);
 if(N==164){
   const long long expect[6]={9516598,1780644,15080234,15080234,1780644,15080234};
   assert(equal(counts,counts+6,expect));
   assert(sum==58318588&&common==1122764&&union_size==15080234);
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 ifstream f(argv[1]);string w;vector<string> S;
 while(f>>w){
   assert(w.size()==66);
   const int start[4]={1,3,9,24};
   for(int c=0;c<4;c++)assert(w.find(char('0'+c))+1==size_t(start[c]));
   S.push_back(w);
 }
 assert(S.size()==29931);
 int p[4]={1,3,9,24}, two=1;
 for(int v:p)two+=v+(v+1)/2;
 assert(two==58);
 cout<<"N=133 one-run orbits "<<S.size()<<" at-most-two-run orbits "<<S.size()*two<<endl;
 for(int n:{134,152,158,164})count(n,S);
}
