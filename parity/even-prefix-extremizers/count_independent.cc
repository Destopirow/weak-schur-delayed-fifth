#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using Exact=__uint128_t;
using Key=array<U,3>;
constexpr int P=59,V=64;
int opt[P],at[191],id[P][4],pos[V],colour[V];
array<int,191> f;
bool variable[V][V]{};
int nv=0;
vector<pair<int,int>> forbid1[P];
vector<int> forbid2[P][P];
U any_edge[V]{},any_gap[V]{},bypos[P][4]{};
U const_edge[V],edges[V];
U drop0[V]{},drop1[V]{};
vector<pair<int,int>> selector;
map<Key,U> multiplicity;
U b(int i){assert(i>=0&&i<64);return U(1)<<i;}
int low(U x){assert(x);return __builtin_ctzll(x);}
void addEdge(U* F,int i,int j){F[i]|=b(j);F[j]|=b(i);}
void init(const string&loc,const string&var){
    fill(at,at+191,-1);
    for(int i=0;i<P;i++){opt[i]=i<32?2*(i+1)-1:2*(i+37);at[opt[i]]=i;}
    for(int a=1;a<=190;a++)for(int c=a+1;a+c<=190;c++){
        int rr[3]={a,c,a+c},cnt=0,ix[3]{},fx[3]{};
        for(int z:rr)if(at[z]>=0)ix[cnt++]=at[z];
        assert(cnt<3);
        if(cnt==0)continue;
        int t=0;for(int z:rr)if(at[z]<0)fx[t++]=z;
        if(cnt==1)forbid1[ix[0]].emplace_back(fx[0],fx[1]);
        if(cnt==2){int u=ix[0],v=ix[1];if(u>v)swap(u,v);forbid2[u][v].push_back(fx[0]);}
    }
    ifstream p(loc);int i,j,c,x,y;U count;
    for(int a=0;a<P;a++){
        p>>i;assert(a==i);
        for(int k=0;k<4;k++){
            p>>count;id[a][k]=-1;
            if(count){assert(nv<64);id[a][k]=nv;pos[nv]=a;colour[nv++]=k;}
        }
    }
    assert(nv==64);
    ifstream q(var);
    while(q>>i>>j>>x>>y>>c){
        assert(i!=j&&!variable[i][j]&&x==pos[i]&&y==pos[j]&&c==colour[i]&&c==colour[j]);
        variable[i][j]=variable[j][i]=true;
        int t=selector.size();
        assert(t<65);
        selector.emplace_back(i,j);
        U* d=t<64?drop0:drop1;
        d[i]|=b(t%64);d[j]|=b(t%64);
    }
    assert(selector.size()==65);
}
void build(const string&W,const string&O){
    f.fill(-1);assert(W.size()==66&&O.size()==60);
    for(int i=1;i<=66;i++)f[2*i]=W[i-1]-'0';
    for(int j=36;j<=95;j++)f[2*j-1]=O[j-36]-'0';
    f[65]=f[136]=0;
    f[67]=f[69]=f[134]=4;
    for(int i=1;i<=190;i++)assert((f[i]<0)==(at[i]>=0));
    int yes[P];U active=0;
    fill(edges,edges+64,0);
    for(int i=0;i<P;i++){
        int mask=15;
        for(const auto &[x,y]:forbid1[i])if(f[x]==f[y]&&f[x]<4){
            assert(f[x]>=0); mask&=~(1<<f[x]);if(!mask)break;
        }
        yes[i]=mask;U local=0;
        for(int c=0;c<4;c++)if(mask>>c&1){
            const int h=id[i][c];assert(h>=0);
            bypos[i][c]++;
            for(U z=local;z;z&=z-1)addEdge(edges,h,low(z));
            local|=b(h);
        }
        active|=local;
    }
    for(int i=0;i<P;i++)if(yes[i])for(int j=i+1;j<P;j++){
        int options=yes[i]&yes[j];if(!options)continue;
        for(int x:forbid2[i][j]){
            int c=f[x];assert(c>=0);
            if((options>>c)&1){addEdge(edges,id[i][c],id[j][c]);options&=~(1<<c);if(!options)break;}
        }
    }
    U x=0,y=0;
    for(int k=0;k<int(selector.size());k++){
        auto [i,j]=selector[k];
        if(edges[i]&b(j))(k<64?x:y)|=b(k%64);
    }
    for(U z=active;z;z&=z-1){
        int i=low(z);any_edge[i]|=edges[i];any_gap[i]|=active&~edges[i];
    }
    assert(__builtin_popcountll(active)<64);
    ++multiplicity[{active,x,y}];
}
void add_var(int i){
    auto [a,b]=selector[i];addEdge(edges,a,b);
}
struct Memo {U m,x,y,answer;};
constexpr unsigned width=20;
Memo table[U(1)<<width];
U mix(U x){x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;return x^(x>>31);}
void canon(U gone,U&x,U&y){for(;gone;gone&=gone-1){int i=low(gone);x&=~drop0[i];y&=~drop1[i];}}
U count(U m,U x,U y){
    if(!m)return 1;
    if(!(m&(m-1)))return 2;
    auto& item=table[mix(m+0x885fbc3df30bbb31ULL*x+0xd6d7c22366cafac3ULL*y)>>(64-width)];
    if(item.m==m&&item.x==x&&item.y==y)return item.answer;
    int pivot=-1,k=0,isolated=0;
    U live=0;
    for(U q=m;q;q&=q-1){
        int i=low(q),d=__builtin_popcountll(m&edges[i]);
        if(!d){++isolated;continue;}
        live|=b(i);
        if(d>=k){k=d;pivot=i;}
    }
    U r=0;
    if(isolated){
        U a=x,c=y;canon(m^live,a,c);
        r=count(live,a,c)<<isolated;
    } else {
        U wave=m&-m, component=wave;
        while(wave){
            int i=low(wave);wave&=wave-1;
            U add=m&edges[i]&~component;
            wave|=add;component|=add;
        }
        if(component!=m){
            U rest=m^component, a=x,c=y;
            canon(rest,a,c);r=count(component,a,c);
            a=x;c=y;canon(component,a,c);
            r*=count(rest,a,c);
        }else{
            U take=b(pivot),without=m^take,a=x,c=y;
            canon(take,a,c);r=count(without,a,c);
            U N=edges[pivot]&without;
            canon(N,a,c);r+=count(without^N,a,c);
        }
    }
    item={m,x,y,r};
    return r;
}
string dec(Exact n){
 if(n<10)return string(1,char('0'+n));
 return dec(n/10)+char('0'+n%10);
}
int main(int argc,char** argv){
    if(argc!=5&&argc!=6)return 2;
    init(argv[1],argv[2]);std::ifstream seed(argv[3]),bases(argv[4]),expected;
    if(argc==6)expected.open(argv[5]);
    std::vector<std::string> W;std::string code;while(seed>>code)W.push_back(code);
    assert(W.size()==29931);
    int i;long long n=0;
    while(bases>>i>>code){build(W.at(i),code);++n;}
    assert(n==573008&&multiplicity.size()==102524);
    std::ifstream stats(argv[1]);U z;int k;
    for(int i=0;i<P;i++){stats>>k;assert(k==i); for(int c=0;c<4;c++){stats>>z;assert(z==bypos[i][c]);}}
    for(int i=0;i<64;i++)for(int j=0;j<i;j++){
        assert(variable[i][j]==bool((any_edge[i]&any_gap[i])&b(j)));
        if(!variable[i][j]&&(any_edge[i]&b(j)))addEdge(const_edge,i,j);
    }
    std::cerr<<"Independent graph construction agrees on all 573008 bases and 102524 graph keys\n";
    Exact total=0;
    U basis=0,l=~U(0),r=0;
    for(const auto& [key,q]:multiplicity){
        auto [m,x,y]=key;
        U m0,x0,y0,q0,count0;
        if(argc==6){expected>>m0>>x0>>y0>>q0>>count0;
          assert(expected&&m0==m&&x0==x&&y0==y&&q0==q);}
        copy(const_edge,const_edge+64,edges);
        for(U a=x;a;a&=a-1)add_var(low(a));
        if(y){assert(y==1);add_var(64);}
        U w=count(m,x,y);
        if(argc==6)assert(w==count0);
        total+=Exact(q)*w;
        basis+=q;l=min(l,w);r=max(r,w);
    }
    assert(basis==573008&&total==6422865142023360ULL);
    cout<<"INDEPENDENT_BRIDGE_TOTAL "<<dec(total)<<" LABELLED "<<dec(total*120)<<" MIN "<<l<<" MAX "<<r<<"\n";
}
