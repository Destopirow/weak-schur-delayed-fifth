// Independently organized perfect-matching enumeration and two-colour test.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int L=125,E=190;
using M=bitset<E>;
using U=uint64_t;
int H;
array<int,3> S;
vector<pair<int,int>> edges;
M present[L+1], invalid[L+1][L+1], good[E];
array<int,10> X;
long long records=0,total=0;
struct Two {
    int n=0, value[45], loc[L+1], score[45], order[45];
    U pairmask[45][45];
    bool solve(array<U,2> chosen,U free) {
        if(!free)return true;
        int k=0;
        while(((free>>order[k])&1)==0)++k;
        for(int col=0;col<(chosen[0]==0&&chosen[1]==0?1:2);++col){
            auto C=chosen;
            U D=free, todo[2]{};
            todo[col]=U(1)<<order[k];
            bool ok=true;
            while(ok&&(todo[0]||todo[1])){
                int b=todo[0]?0:1;
                const U p=todo[b]&-todo[b];
                todo[b]^=p;
                if(p&C[1-b]){ok=false;break;}
                if(p&C[b])continue;
                for(U r=C[b];r;r&=r-1){
                    U z=pairmask[__builtin_ctzll(p)][__builtin_ctzll(r)];
                    if(z&C[b]){ok=false;break;}
                    todo[1-b]|=z&D;
                }
                C[b]|=p;D^=p;
            }
            if(ok&&solve(C,D))return true;
        }
        return false;
    }
    bool possible(bitset<L+1> D){
        n=0;
        fill(begin(loc),end(loc),-1);
        for(size_t i=D._Find_first();i<=L;i=D._Find_next(i)){
            assert(n<45);
            value[n]=i;loc[i]=n;++n;
        }
        if(n<5)return true;
        for(int i=0;i<n;++i){
            order[i]=i;score[i]=0;
            fill(pairmask[i],pairmask[i]+n,0);
        }
        for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
            int s=value[i]+value[j];
            if(s>L)break;
            int k=loc[s];
            if(k<0)continue;
            ++score[i];++score[j];++score[k];
            for(int x:{i,j,k})for(int y:{i,j,k})if(x!=y)
                pairmask[x][y]|=U(1)<<(i+j+k-x-y);
        }
        sort(order,order+n,[&](int a,int b){return score[a]>score[b];});
        return solve({},(U(1)<<n)-1);
    }
} two;
bool legal(int n,bitset<L+1>& fresh){
    array<int,L+1> anchor{};
    for(int i=0;i<n;++i)for(int s:S){
        const int t=X[i]+s;
        if(anchor[t])return false;
        anchor[t]=X[i];
    }
    for(int i=0;i<n;++i)for(int j=0;j<i;++j){
        const int a=min(X[i],X[j]), b=max(X[i],X[j]);
        if(anchor[b-a]){
            if(anchor[b-a]!=a)return false;
        } else fresh.set(b-a);
    }
    return true;
}
void rec(M c,int k){
    for(size_t i=c._Find_first();i<edges.size();i=c._Find_next(i)){
        const auto [u,v]=edges[i];
        X[2*k]=u;X[2*k+1]=v;
        if(k==4){
            ++total;
            bitset<L+1> D;
            assert(legal(10,D));
            if(!two.possible(D))continue;
            ++records;
            cout<<S[1]<<' '<<S[2];
            for(int x:X)cout<<' '<<x;
            cout<<'\n';
        }else{
            M next=good[i]&c;
            if(next.count()<static_cast<size_t>(4-k))continue;
            for(int j=0;j<2*k;++j)next &= ~(invalid[X[j]][u]|invalid[X[j]][v]);
            if(next.count()>=static_cast<size_t>(4-k))rec(next,k+1);
        }
    }
}
void one(){
    int p=H-S[2];
    edges.clear();
    for(int x=1;2*x<=p;++x)for(int s:S)if(2*x+s<=p){
        X[0]=x;X[1]=2*x+s;
        bitset<L+1> f;
        if(legal(2,f))edges.emplace_back(X[0],X[1]);
    }
    assert(edges.size()<=E);
    for(int x=1;x<=p;++x)present[x].reset();
    for(size_t i=0;i<edges.size();++i){
        present[edges[i].first].set(i);present[edges[i].second].set(i);
    }
    for(int u=1;u<=p;++u)if(present[u].any()){
        for(int v=u+1;v<=p;++v)if(present[v].any()){
            M m;
            const auto forbid=[&](int w){if(w>=1&&w<=p&&w!=u&&w!=v)m|=present[w];};
            for(int s:S){
                // The third start may be the owner of the difference.
                forbid(v-u-s);
                // Or either chosen start owns a difference between the
                // other chosen start and a third start.
                forbid(v+u+s);
                // In each difference-as-shift case, the extra lower endpoint
                // cannot be equal to the owner unless it equals u or v and
                // would repeat a matched start, already disallowed.
                forbid(v-u-s);
                forbid(u-v-s);
            }
            invalid[u][v]=invalid[v][u]=m;
        }
    }
    M all;
    for(size_t i=0;i<edges.size();++i){
        all.set(i);good[i].reset();
        X[0]=edges[i].first;X[1]=edges[i].second;
        for(size_t j=i+1;j<edges.size();++j){
            X[2]=edges[j].first;X[3]=edges[j].second;
            bitset<L+1> f;
            if(legal(4,f))good[i].set(j);
        }
    }
    rec(all,0);
}
int main(int argc,char** argv){
    assert(argc==2);H=atoi(argv[1]);assert(H>=12&&H<=L);
    ios::sync_with_stdio(false);
    for(int b=2;b<=H-10;++b){
        for(int a=1;a<b;++a){S={0,a,b};one();}
        if(b%10==0)cerr<<b<<' '<<total<<' '<<records<<endl;
    }
    cerr<<H<<" total="<<total<<" kept="<<records<<endl;
}
