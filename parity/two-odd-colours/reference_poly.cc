// Count odd-label choices by an independent-set polynomial per even fibre.
#include <bits/stdc++.h>
using namespace std;
using U=unsigned __int128;const int N=67;
U G[N],binom[N+1][N+1],poly[N+1],sum[N+1];unsigned long long nodes;
string show(U x){return x?show(x/10)+char('0'+x%10):"";}
string out(U x){return x?show(x):"0";}
int ctz(U x){return (uint64_t)x?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);}
int pop(U x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
void solve(U S,int k,int free){
 ++nodes;
 int peak=0,p=-1;U skip=0;
 for(U q=S;q;q&=q-1){
  int i=ctz(q);int d=pop(S&G[i]);
  if(!d){skip|=U(1)<<i;free++;}
  else if(d>peak)peak=d,p=i;
 }
 if(p<0){for(int h=0;h<=free;h++)poly[k+h]+=binom[free][h];return;}
 S&=~(skip|(U(1)<<p));
 solve(S,k,free);solve(S&~G[p],k+1,free);
}
int main(){
 string w;map<string,int>M;int n=0;
 while(cin>>w){
  assert(w.size()==66);n++;
  for(char c='0';c<='3';c++){
   string v;for(char a:w)v+=a==c?'1':'0';M[v]++;
  }
 }
 for(int i=0;i<=N;i++){binom[i][0]=1;for(int j=1;j<=i;j++)binom[i][j]=binom[i-1][j]+binom[i-1][j-1];}
 assert(n==29931&&M.size()==3029);
 sum[0]=n;
 int count=0;
 for(auto&[v,t]:M){
  fill(begin(G),end(G),0);fill(begin(poly),end(poly),0);
  for(int i=0;i<N;i++)for(int j=0;j<i;j++)
   if(v[i-j-1]=='1'||(i+j<66&&v[i+j]=='1')){G[i]|=U(1)<<j;G[j]|=U(1)<<i;}
  solve((U(1)<<N)-1,0,0);
  assert(poly[0]==1&&poly[1]==67);
  cout<<v<<" "<<t;
  for(int h=1;h<=N;h++){sum[h]+=t*poly[h];if(poly[h])cout<<" "<<out(poly[h]);}
  cout<<"\n";
  if(++count%500==0)cerr<<count<<" "<<nodes<<" "<<clock()/double(CLOCKS_PER_SEC)<<endl;
 }
 U total=0;for(int i=0;i<=N;i++)if(sum[i]){cerr<<i<<":"<<out(sum[i])<<" ";total+=sum[i];}
 cerr<<"\ntotal "<<out(total)<<" labelled "<<out(120*total)<<" nodes "<<nodes<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
