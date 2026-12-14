#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
constexpr int Max=5*21+3;
using Mask=bitset<Max+1>;
int N,t,m;
vector<int> z;
long long witnesses,allz;
bool find_witness(const Mask& D,array<int,6>& a,int n){
    if(n==6)return true;
    for(int x=a[n-1]+1;x<=N-(5-n);x++){
        bool allowed=true;
        for(int i=0;i<n&&allowed;i++){
            if(D[x-a[i]])allowed=false;
            for(int j=i+1;j<n;j++)if(a[i]+x==2*a[j])allowed=false;
        }
        if(allowed){a[n]=x;if(find_witness(D,a,n+1))return true;}
    }
    return false;
}
void certify(Mask D,int rem){
    array<int,6>a{};
    bool ok=find_witness(D,a,1);
    assert(ok);
    witnesses++;
    Mask must;
    for(int i=0;i<6;i++){
        assert(0<=a[i]&&a[i]<=N);
        for(int j=i+1;j<6;j++){
            assert(a[j]>a[i]&&!D[a[j]-a[i]]);
            must[a[j]-a[i]]=true;
            for(int k=j+1;k<6;k++)assert(a[k]-a[j]!=a[j]-a[i]);
        }
    }
    if(rem)for(int i=1;i<=N;i++)if(must[i]){
        D[i]=true;certify(D,rem-1);D[i]=false;
    }
}
void dfs(Mask D){
    int r=t-z.size(),free=m-1-D.count();
    assert(free>=r);
    if(!r){allz++;certify(D,free);return;}
    for(int x=z.back()+1;x<=N-4-(r-1);x++){
        Mask E=D;
        for(auto y:z)E[x-y]=true;
        if(E.count()+(r-1)>size_t(m-1))continue;
        z.push_back(x);dfs(E);z.pop_back();
    }
}
int main(){
    for(int n:{8,9}){
        int count=0;
        for(int c=0;c<(1<<n);c++){
            bool ok=true;
            for(int x=1;2*x<n;x++)for(int y=x+1;x+y<=n;y++)
                if((c>>(x-1)&1)==(c>>(y-1)&1)&&(c>>(x-1)&1)==(c>>(x+y-1)&1))ok=false;
            count+=ok;
        }
        assert(count==(n==8?2:0));
    }
    for(m=2;m<=21;m++){
        N=5*m+3;t=max(1,m-2);witnesses=allz=0;z={0};
        dfs({});
        cout<<m<<' '<<allz<<' '<<witnesses<<'\n';
    }
}
