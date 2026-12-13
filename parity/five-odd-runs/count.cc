#include <array>
#include <cassert>
#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
using Row=array<int,80>;
vector<string> seeds;
int lowword[67];
long long search(int i,Row ban){
 if(i==80)return 1;
 long long total=0;
 int ok=31^ban[i];
 for(int c=0;c<5;c++)if(ok>>c&1){
  Row next=ban;
  // All tail-tail sums exceed the available even-half-index range.
  // A low seed site plus this newly fixed site may hit a later tail.
  for(int j=i+1;j<80;j++)if(lowword[j-i]==c)next[j]|=1<<c;
  total+=search(i+1,next);
 }
 return total;
}
Row odd_mask(string odd){
 Row Odd{};
 assert(odd.size()==79);
 for(int i=1;i<=79;i++)for(int j=i+1;j<=79;j++)if(odd[i-1]==odd[j-1]){
  const int z=1<<(odd[i-1]-'0');
  Odd[j-i]|=z;
  if(i+j-1<=79)Odd[i+j-1]|=z;
 }
 return Odd;
}
long long count(Row Odd){
 for(int i=1;i<=66;i++)assert(Odd[i]&16);
 assert(!(Odd[67]&16));
 long long total=0,legal=0;
 for(const auto& w:seeds){
  bool ok=true;
  for(int i=1;i<=66;i++){lowword[i]=w[i-1]-'0';if(Odd[i]>>lowword[i]&1)ok=false;}
  if(!ok)continue;
  legal++;
  Row add=Odd;
  for(int i=1;i<=66;i++)for(int j=max(i+1,67-i);j<=min(66,79-i);j++)
      if(lowword[i]==lowword[j])add[i+j]|=1<<lowword[i];
  total+=search(67,add);
 }
 assert(legal==29931);
 return total;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 ifstream h(argv[1]);string w;while(h>>w){assert(w.size()==66);seeds.push_back(w);}
 assert(seeds.size()==29931);
 array<string,3> tail{string(9,'2'),string(24,'3'),string(9,'2')};
 long long all=0; Row common{};
 for(int j=0;j<4;j++){
  string odd(34,'4');
  for(int i=0;i<4;i++){if(i==j)odd+="111";if(i<3)odd+=tail[i];}
  Row M=odd_mask(odd);
  for(int i=1;i<=79;i++)common[i]|=M[i];
  long long k=count(M);
  cout<<j<<' '<<k<<endl;
  assert(k==3129006);all+=k;
 }
 long long common_count=count(common);
 assert(common_count==3129006);
 cout<<"SHARED_FIBRE "<<common_count<<endl;
 cout<<"ORBITS "<<all<<" LABELLED "<<120*all<<endl;
}
