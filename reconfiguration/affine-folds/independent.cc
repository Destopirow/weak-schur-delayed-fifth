// Independent exhaustive domain solver for the affine-antipodal prefix.
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

static int n;
using domains = array<uint8_t,208>;
static array<array<vector<pair<int,int>>,208>,5> incident;
static uint8_t third[208][208][2]{};
static uint64_t trees=0, steps=0;

void register_triples() {
    for(int a=1;2*a<n;++a)for(int b=a+1;a+b<=n;++b){
        const int z=a+b;
        for(auto &links:incident){
            links[a].emplace_back(b,z);
            links[b].emplace_back(a,z);
            links[z].emplace_back(a,b);
        }
        for(auto entry : {array<int,3>{a,b,z},array<int,3>{a,z,b},array<int,3>{b,z,a}}){
            auto [x,y,w]=entry;
            auto &f=third[x][y];
            auto &g=third[y][x];
            int j=f[0]!=0;
            if(f[j]||g[j])abort();
            f[j]=g[j]=w;
        }
    }
}

bool exact(domains d, vector<int> queue) {
    ++trees;
    for (size_t j=0; j<queue.size(); ++j) {
        ++steps;
        const int w=queue[j], k=__builtin_ctz(d[w]), bit=1<<k;
        for (auto [u,v]: incident[k][w]) {
            if (!(d[u]&bit) || !(d[v]&bit)) continue;
            if (d[u]==bit) swap(u,v);
            if (d[v]!=bit) continue;
            d[u] ^= bit;
            if (d[u]==0) return false;
            if ((d[u]&(d[u]-1))==0) queue.push_back(u);
        }
    }
    int q=0,score=-1;
    uint8_t bins[5][208];int sizes[5]={};
    for(int i=1;i<=n;++i)if(!(d[i]&(d[i]-1))){
        const int c=__builtin_ctz(d[i]);
        bins[c][sizes[c]++]=i;
    }
    for (int i=1;i<=n;++i) {
        const auto size=__builtin_popcount(d[i]);
        if(size<=1) continue;
        if(q && size>__builtin_popcount(d[q])) continue;
        int importance=0;
        if(size==2) {
            int product=1;
            for(int k=0;k<5;++k)if(d[i]&(1<<k)){
                int gain=8;
                const int bit=1<<k;
                for(int j=0;j<sizes[k];++j)for(int z:third[i][bins[k][j]])
                    if(z && (d[z]&bit))gain+=__builtin_popcount(d[z])==2?8:1;
                product*=gain;
            }
            importance=product;
        }
        if(!q||size<__builtin_popcount(d[q])||importance>score){
            q=i;score=importance;
        }
    }
    if(!q) return true;
    auto mask=d[q];
    while(mask) {
        const int one=mask&(-mask);
        d[q]=one;
        if(exact(d,{q}))return true;
        mask^=one;
    }
    return false;
}

int main(int argc,char **argv){
    if(argc!=3&&argc!=4) return 3;
    n=stoi(argv[1]);
    const int mode=stoi(argv[2]);
    if(n<1||n>207||mode<0||mode>3)return 3;
    array<int,416> pal{}, g{};
    for(int i=1;i<=207;i++) if(!(cin>>pal[i])||pal[i]<1||pal[i]>31)return 3;
    register_triples();
    uint64_t cases=0,sat=0;
    domains d{};
    vector<int> q;
    q.reserve(208);
    static int bin[5][208];
    for(int M=208;M<=415;++M){
        g[0]=31;
        for(int j=1;j<M;++j) g[j]=pal[j]|pal[M-j];
        for(int u=1;2*u<M;++u)if(gcd(M,u)==1){
            if((mode==2&&u==1)||(mode==3&&u!=1))continue;
            for(int v=0;v<(mode==1?1:M);++v){
                if(u==1&&v==0)continue;
                ++cases;
                q.clear();
                int sizes[5]={};
                int r=v;
                for(int i=1;i<=n;++i){
                    r+=u;
                    if(r>=M)r-=M;
                    d[i]=g[r];
                    if(!d[i])return 4;
                    if(!(d[i]&(d[i]-1))){
                        q.push_back(i);
                        const int c=__builtin_ctz(d[i]);
                        bin[c][sizes[c]++]=i;
                    }
                }
                bool conflict=false;
                for(int c=0;c<5&&!conflict;++c){
                    for(int i=0;i<sizes[c]&&!conflict;++i)
                        for(int j=i+1;j<sizes[c];++j){
                            const int sum=bin[c][i]+bin[c][j];
                            if(sum>n)break;
                            if(d[sum]==(1<<c)){conflict=true;break;}
                        }
                }
                if(conflict) continue;
                if(exact(d,q)){
                    cout<<"SAT "<<n<<" "<<mode<<" "<<M<<" "<<u<<" "<<v<<" "
                        <<cases<<" "<<trees<<" "<<steps<<"\n";
                    ++sat;
                    if(argc==3)return 0;
                }
            }
        }
        if(M<=220||M%20==0)
            cerr<<"clear through M="<<M<<" ("<<cases<<" parameter triples, "<<trees<<" nodes)\n";
    }
    if(argc==3)
        cout<<"UNSAT "<<n<<" "<<mode<<" "<<cases<<" "<<trees<<" "<<steps<<"\n";
    else
        cout<<"TOTAL "<<n<<" "<<mode<<" "<<cases<<" "<<sat<<" "<<trees<<" "<<steps<<"\n";
    return 0;
}
