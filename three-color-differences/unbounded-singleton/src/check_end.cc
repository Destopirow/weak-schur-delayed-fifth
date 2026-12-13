// Direct weak-sum hypergraph constraint checker for the translated packet cases.
// Input records are (template, numerator_u, numerator_v, 30 exact positions).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Wide=__int128;
Wide number(const string& s){
    Wide x=0;
    for(char c:s){assert(c>='0'&&c<='9');x=10*x+c-'0';}
    return x;
}
struct CSP{
    vector<vector<array<int,2>>> nei;
    uint64_t nodes=0;
    explicit CSP(const vector<Wide>& point):nei(point.size()){
        for(size_t i=0;i<point.size();++i)for(size_t j=i+1;j<point.size();++j){
            Wide z=point[i]+point[j];
            if(z>point.back())break;
            auto found=lower_bound(point.begin()+j+1,point.end(),z);
            if(found==point.end()||*found!=z)continue;
            int x=i,y=j,k=found-point.begin();
            nei[x].push_back({y,k});nei[y].push_back({x,k});nei[k].push_back({x,y});
        }
    }
    static bool single(int d){return d&&!(d&(d-1));}
    bool possible(vector<int> d,vector<int> queue){
        ++nodes;
        for(size_t t=0;t<queue.size();++t){
            const int i=queue[t], col=d[i];
            assert(single(col));
            for(const auto& a:nei[i]){
                const int x=a[0],y=a[1];
                if(d[x]==col&&(d[y]&col)){
                    d[y]&=~col;
                    if(!d[y])return false;
                    if(single(d[y]))queue.push_back(y);
                }else if(d[y]==col&&(d[x]&col)){
                    d[x]&=~col;
                    if(!d[x])return false;
                    if(single(d[x]))queue.push_back(x);
                }
            }
        }
        int pick=-1;
        for(size_t i=0;i<d.size();++i)if(!single(d[i])){
            if(pick==-1 || __builtin_popcount(d[i])<__builtin_popcount(d[pick]))pick=i;
        }
        if(pick==-1)return true;
        const int dom=d[pick];
        for(int c=1;c<=4;c<<=1)if(dom&c){
            d[pick]=c;
            if(possible(d,{pick}))return true;
        }
        return false;
    }
};
int main(){
    ios::sync_with_stdio(false);
    const vector<array<int,9>> T{{0,1,2,3,4,5,6,7,8},{0,6,8,10,11,12,14,16,22}};
    const vector<vector<int>> P{{1,2,4,8},{1,2,4,8,11,16,22}},
                              Q{{3,5,6,7},{3,5,6,10,12,14}};
    Wide c=Wide(3)<<30;
    int type,rows=0;uint64_t tot=0,peak=0;
    string U,V,S;
    while(cin>>type>>U>>V){
        assert(type==0||type==1);
        Wide u=number(U),v=number(V);
        assert(u>0&&v>0);
        vector<Wide> X(30);
        for(auto& x:X){cin>>S;assert(cin);x=number(S);}
        sort(X.begin(),X.end());assert(X.front()==0&&adjacent_find(X.begin(),X.end())==X.end());
        Wide M=X.back(), step=v*c;
        vector<Wide> dists;
        for(int i=0;i<30;++i)for(int j=i+1;j<30;++j)dists.push_back(X[j]-X[i]);
        sort(dists.begin(),dists.end());
        dists.erase(unique(dists.begin(),dists.end()),dists.end());
        auto index=[&](Wide d){
            int i=lower_bound(dists.begin(),dists.end(),d)-dists.begin();
            assert(i<(int)dists.size()&&dists[i]==d);
            return i;
        };
        vector<int> seed(dists.size(),7);
        set<Wide> other;
        for(int i=0;i<29;++i)other.insert(M-X[i]);
        for(int t:T[type]){
            Wide d=u*c+t*step;
            assert(other.erase(d)==1);
            seed[index(d)]&=1;
        }
        for(int t:P[type])seed[index(t*step)]&=2;
        for(int t:Q[type])seed[index(t*step)]&=4;
        assert(other.size()==20);
        array<array<int,2>,10> pairs;
        bool pairable=true;
        for(auto& pair:pairs){
            Wide x=*other.begin();other.erase(other.begin());
            if(other.erase(2*x)!=1){pairable=false;break;}
            pair={index(x),index(2*x)};
        }
        ++rows;
        if(!pairable||find(seed.begin(),seed.end(),0)!=seed.end())continue;
        CSP csp(dists);
        for(int choose=0;choose<1024;++choose)if(__builtin_popcount(choose)==5){
            auto d=seed;
            for(int i=0;i<10;++i)for(int x:pairs[i])d[x]&=(choose>>i&1)?2:4;
            if(find(d.begin(),d.end(),0)!=d.end())continue;
            vector<int> todo;
            for(size_t i=0;i<d.size();++i)if(CSP::single(d[i]))todo.push_back(i);
            assert(!csp.possible(d,todo));
        }
        tot+=csp.nodes;peak=max(peak,csp.nodes);
        if(rows%100==0)cerr<<rows<<" "<<tot<<" "<<peak<<endl;
    }
    assert(rows==1037);
    cout<<rows<<" "<<tot<<" "<<peak<<endl;
}
