// Independent exact counter. Each hyperedge is checked separately for each colour.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Dom=array<unsigned,151>;
int n;
vector<array<int,3>> es;
vector<int> incident[151];
uint64_t nodes;
uint64_t visit(Dom d,vector<int> pending) {
    ++nodes;
    bool queued[5700]{};
    for(int i:pending) queued[i]=true;
    for(size_t p=0;p<pending.size();++p) {
        const int e=pending[p];
        queued[e]=false;
        const auto t=es[e];
        const auto common=d[t[0]]&d[t[1]]&d[t[2]];
        if(!common) continue;
        for(unsigned bit=1;bit<=16;bit<<=1) {
            if(!(common&bit)) continue;
            int flexible[3], f=0;
            for(int x:t) if(d[x]!=bit) flexible[f++]=x;
            if(!f)return 0;
            if(f==1) {
                const auto x=flexible[0];
                d[x]&=~bit;
                for(int j:incident[x]) if(!queued[j]){
                    pending.push_back(j);queued[j]=true;
                }
            }
        }
    }
    int freq[151]{};
    for(const auto t:es){
        if(!(d[t[0]]&d[t[1]]&d[t[2]])) continue;
        int count=0; for(int x:t) count+=(__builtin_popcount(d[x])>1);
        const int w=(count==2?8:1)*__builtin_popcount(d[t[0]]&d[t[1]]&d[t[2]]);
        for(int x:t)if(__builtin_popcount(d[x])>1)freq[x]+=w;
    }
    int pick=0;
    for(int i=1;i<=n;++i)if(freq[i]&&(!pick||freq[i]*(2*__builtin_popcount(d[pick])-3)>freq[pick]*(2*__builtin_popcount(d[i])-3)))pick=i;
    if(!pick){
        uint64_t prod=1;
        for(int i=1;i<=n;++i)prod*=__builtin_popcount(d[i]);
        return prod;
    }
    uint64_t total=0;
    const auto original=d[pick];
    for(unsigned bit=1;bit<=16;bit<<=1) if(original&bit) {
        d[pick]=bit;
        total+=visit(d,incident[pick]);
    }
    return total;
}
int main() {
    int a,b;
    while(cin>>a>>b){
        array<int,10> X;
        int largest=0;
        for(auto& x:X){cin>>x;largest=max(largest,x);}
        cin>>n;
        assert(cin && largest+b<=n && n<=150);
        Dom d{};d.fill(31);
        int S[]={0,a,b};
        for(int k=0;k<3;++k)for(int x:X){assert(d[x+S[k]]==31);d[x+S[k]]=4u<<k;}
        int least=n;
        for(int x:X)for(int y:X)if(y>x&&d[y-x]&(1u|2u)){
            d[y-x]=3;
            least=min(least,y-x);
        }
        assert(least<n);
        d[least]=1;
        es.clear();
        for(auto& v:incident)v.clear();
        vector<int> all;
        for(int i=1;i<n;++i)for(int j=i+1;j<=n-i;++j){
            int e=es.size();es.push_back({i,j,i+j});
            for(int v:es.back())incident[v].push_back(e);
            all.push_back(e);
        }
        nodes=0;
        const uint64_t count=visit(d,all);
        cout<<n<<" "<<a<<" "<<b<<" "<<count<<" "<<nodes<<endl;
    }
}
