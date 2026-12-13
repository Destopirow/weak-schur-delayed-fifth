// Independent one-exception proof: intersect explicit initial conflicts,
// or use only a single unit-propagation contradiction as a support.
// If neither exists, relax each restricted domain directly.
#include <bitset>
#define main baseline_main
#include "independent.cc"
#undef main

using mask = bitset<208>;

mask support(domains d,vector<int> queue) {
    array<mask,208> needed;
    for(int i=1;i<=n;++i) if(d[i]!=31) needed[i].set(i);
    for(size_t j=0;j<queue.size();++j){
        int w=queue[j],k=__builtin_ctz(d[w]),bit=1<<k;
        for(auto [a,b]:incident[k][w]){
            if(!(d[a]&bit)||!(d[b]&bit))continue;
            if(d[a]==bit)swap(a,b);
            if(d[b]!=bit)continue;
            d[a]^=bit;
            needed[a]|=needed[w]|needed[b];
            if(!d[a])return needed[a];
            if(!(d[a]&(d[a]-1)))queue.push_back(a);
        }
    }
    mask all;all.set();return all;
}

int main(int argc,char **argv){
    if(argc!=2)return 3;
    n=stoi(argv[1]);
    if(n!=202&&n!=203)return 3;
    array<int,416> pal{}, g{};
    for(int i=1;i<=207;++i)if(!(cin>>pal[i])||pal[i]<1||pal[i]>31)return 3;
    register_triples();
    uint64_t cases=0,attempts=0,found=0;
    int bin[5][208];
    domains D{};
    vector<int> q;q.reserve(n);
    for(int M=208;M<=415;++M){
        g[0]=31;
        for(int j=1;j<M;++j)g[j]=pal[j]|pal[M-j];
        for(int u=1;2*u<M;++u)if(gcd(M,u)==1)for(int v=0;v<M;++v){
            if(u==1&&v==0)continue;
            ++cases;
            q.clear();
            int sizes[5]={},r=v;
            for(int i=1;i<=n;++i){
                r+=u;if(r>=M)r-=M;
                auto a=D[i]=g[r];
                if(!a)return 4;
                if(!(a&(a-1))){
                    q.push_back(i);
                    int c=__builtin_ctz(a);
                    bin[c][sizes[c]++]=i;
                }
            }
            mask candidates;candidates.set();
            for(int c=0;c<5&&candidates.any();++c){
                int bit=1<<c;
                for(int i=0;i<sizes[c]&&candidates.any();++i)
                    for(int j=i+1;j<sizes[c]&&candidates.any();++j){
                        int a=bin[c][i],b=bin[c][j],z=a+b;
                        if(z>n)break;
                        if(D[z]==bit){
                            mask need;need.set(a);need.set(b);need.set(z);
                            candidates&=need;
                        }
                    }
            }
            if(candidates.all())candidates=support(D,q);
            if(candidates.none())continue;
            for(int i=1;i<=n;++i)if(D[i]!=31&&candidates[i]){
                ++attempts;
                auto R=D;R[i]=31;
                vector<int> Q;
                Q.reserve(q.size());
                for(int j:q)if(j!=i)Q.push_back(j);
                if(exact(R,Q)){
                    ++found;
                    cout<<"FOUND "<<n<<" "<<M<<" "<<u<<" "<<v<<" "<<i<<"\n";
                }
            }
        }
        if(M<=220||M%20==0)
            cerr<<"check through M="<<M<<" ("<<cases<<" parameter triples, "<<attempts<<" relaxations)\n";
    }
    cout<<"TOTAL "<<n<<" "<<cases<<" "<<found<<" "<<attempts<<" "<<trees<<"\n";
}
