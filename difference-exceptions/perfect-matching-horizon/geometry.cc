// Exhaustive depth-first enumeration using pair compatibility only.
// For clarity the signed triple bitset and the integrated difference colouring
// from the faster atlas generator are not used here.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
constexpr int Cap=125, M=190;
using Mask=bitset<M>;
vector<pair<int,int>> edges;
Mask available[M];
int A,B,N,S[3];
array<int,10> X;
long long leaves=0, examined[5]{};

bool legal(int n) {
    array<int,Cap+1> anch{};
    for(int i=0;i<n;++i)for(int h:S){
        const int p=X[i]+h;
        if(anch[p])return false;
        anch[p]=X[i];
    }
    for(int i=0;i<n;++i)for(int j=0;j<i;++j){
        auto [lo,hi]=minmax(X[i],X[j]);
        const int d=hi-lo;
        if(anch[d]&&anch[d]!=lo)return false;
    }
    return true;
}
void search(int taken,Mask m){
    ++examined[taken];
    for(size_t i=m._Find_first();i<edges.size();i=m._Find_next(i)){
        X[2*taken]=edges[i].first;
        X[2*taken+1]=edges[i].second;
        if(taken>=2 && !legal(2*taken+2))continue;
        if(taken==4){
            ++leaves;
            cout<<A<<' '<<B;
            for(int x:X)cout<<' '<<x;
            cout<<'\n';
        } else {
            auto next=m&available[i];
            if(next.count()>=static_cast<size_t>(4-taken))search(taken+1,next);
        }
    }
}
int main(int argc,char** argv){
    ios::sync_with_stdio(false);
    assert(argc==2);
    N=atoi(argv[1]);
    assert(12<=N&&N<=Cap);
    for(B=2;B<=N-10;++B)for(A=1;A<B;++A){
        S[0]=0;S[1]=A;S[2]=B;edges.clear();
        for(int x=1;2*x+B<=N;x++)for(int s:S)
            if(2*x+B+s<=N){
                X[0]=x;X[1]=2*x+s;
                if(legal(2))edges.emplace_back(x,2*x+s);
            }
        assert(edges.size()<=M);
        Mask all;
        for(size_t i=0;i<edges.size();++i){
            all.set(i);
            available[i].reset();
            X[0]=edges[i].first;X[1]=edges[i].second;
            for(size_t j=i+1;j<edges.size();++j){
                X[2]=edges[j].first;X[3]=edges[j].second;
                if(legal(4))available[i].set(j);
            }
        }
        search(0,all);
    }
    cerr<<"length "<<N<<" leaves "<<leaves;
    for(auto x:examined)cerr<<" "<<x;
    cerr<<endl;
}
