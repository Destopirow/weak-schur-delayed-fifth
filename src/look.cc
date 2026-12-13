// Exact catalogue, up to colour permutation, of four-colour weak Schur
// partitions of [1,n].  Build with g++ -O3 -std=c++17.
// Usage: ./catalog n group_length [directory_for_pair_supports]
// Each row: multiplicity, then a string of n hexadecimal palette masks.
// In pair mode (n <= 64), write FORBIDDEN pairs using five-colour
// number-major variable numbering to the existing directory.
#include <cstdint>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <string>
#include <map>
#include <algorithm>
using namespace std;
using Bits=__uint128_t;
using Word=uint64_t;
constexpr int MAXN=67;
int n,group_len;
string directory;
int col[MAXN+1];
struct Prefix {
    Bits seen[4]{},reverse[4]{},ban[4]{};
};
struct Row {
    uint64_t count=0;
    unsigned pos[MAXN+1]{};
    Word pairs[MAXN+1][4][4]{};
    Bits support[MAXN+1][4][5]{};
};
map<string,Row> catalogue;
uint64_t calls=0,leaves=0;
int first(Bits);
void record(const Prefix&s){
    // At this point numbers are canonicalized in NUMERICAL order.
    int id[4]={-1,-1,-1,-1},k=0;
    string key(group_len,'0');
    for(int i=1;i<=group_len;i++){
        if(id[col[i]]==-1)id[col[i]]=k++;
        key[i-1]+=id[col[i]];
    }
    Row&r=catalogue[key];++r.count;++leaves;
    for(int i=1;i<=n;i++){
        if(id[col[i]]==-1)id[col[i]]=k++;
        r.pos[i]|=1u<<id[col[i]];
    }
    if(directory.empty())return;
    Word palette[4]{};
    for(int c=0;c<4;c++)if(id[c]>=0)palette[id[c]]=Word(s.seen[c]>>1);
    Bits ok[5]{};
    for(int c=0;c<4;c++)if(id[c]>=0)ok[id[c]]=~s.ban[c];
    // The fifth colour is stipulated at n+1, and also forced whenever
    // all four prefix colours are blocked by a distinct prefix pair.
    Bits T=(s.ban[0]&s.ban[1]&s.ban[2]&s.ban[3])>>(n+1);
    T|=1; Bits k5=0;
    // With bit 0 located at n+1, the sums start at 2n+2.
    while(T){int t=first(T);T^=Bits(1)<<t;k5|=T<<t;}
    ok[4]=~k5;
    for(int i=1;i<=n;i++)for(int d=0;d<5;d++)r.support[i][id[col[i]]][d]|=ok[d];
    for(int i=1;i<=n;i++)
        for(int d=0;d<4;d++)r.pairs[i][id[col[i]]][d]|=palette[d];
}
int first(Bits x){
    if(Word(x))return __builtin_ctzll(Word(x));
    return 64+__builtin_ctzll(Word(x>>64));
}
void visit(Prefix &s,Bits todo,int k){
    ++calls;
    if(!todo){record(s);return;}
    // Prefer the least numbered unassigned position having 1 option,
    // then 2; in all other cases take the least unassigned position.
    Bits a=s.ban[0],b=s.ban[1],c=s.ban[2],d=s.ban[3];
    if(todo&a&b&c&d)return;
    Bits single=todo&((a&b&(c|d))|(c&d&(a|b)));
    Bits few=todo&((a&b)|(c&d)|((a|b)&(c|d)));
    int x=first(single?single:few?few:todo);
    Bits m=Bits(1)<<x,t=Bits(1)<<(127-x);
    for(int j=0;j<min(4,k+1);j++){
        if(s.ban[j]&m)continue;
        col[x]=j;
        Bits old=s.ban[j];
        // New forbidden positions: x+y, y-x, and x-y where y is a
        // previously assigned member.  No x+x is inserted.
        s.ban[j]|=(s.seen[j]<<x)|(s.seen[j]>>x)|(s.reverse[j]>>(127-x));
        s.seen[j]|=m;s.reverse[j]|=t;
        visit(s,todo^m,max(k,j+1));
        s.seen[j]^=m;s.reverse[j]^=t;s.ban[j]=old;
    }
}
int main(int argc,char**argv){
    if(argc!=3&&argc!=4)return 1;
    n=stoi(argv[1]);group_len=stoi(argv[2]);
    if(n<1||n>MAXN||group_len<0||group_len>n)return 2;
    if(argc==4){if(n>64||n<56)return 3;directory=argv[3];}
    Prefix s{};visit(s,((Bits(1)<<n)-1)<<1,0);
    int row=0;
    for(const auto&[key,r]:catalogue){
        cout<<dec<<r.count<<' '<<hex;
        for(int i=1;i<=n;i++)cout<<r.pos[i];
        cout<<'\n';
        if(!directory.empty()){
            ofstream f(directory+"/"+to_string(row)+".pairs");
            if(!f)throw runtime_error("could not open pair file");
            for(int i=1;i<=n;i++)for(int j=i+1;j<=n;j++)
              for(int c=0;c<4;c++)for(int d=0;d<4;d++)
                if((r.pos[i]>>c&1)&&(r.pos[j]>>d&1)&&!(r.pairs[i][c][d]>>(j-1)&1))
                    f<<5*(i-1)+c+1<<' '<<5*(j-1)+d+1<<'\n';
            for(int i=1;i<=n;i++)for(int c=0;c<4;c++)if(r.pos[i]>>c&1){
              if(i>1 && (r.pos[i]&(r.pos[i]-1))==0)continue;
              for(int d=0;d<5;d++){
                int start=(d==4)?2*n+2:n+2, stop=(d==4)?197:min(127,2*n-1);
                for(int j=start;j<=stop;j++){
                  int offset=(d==4)?j-2*n-2:j;
                  if(!(r.support[i][c][d]>>offset&1)){
                    if(i>1 && !(r.support[1][0][d]>>offset&1))continue;
                    f<<5*(i-1)+c+1<<' '<<5*(j-1)+d+1<<'\n';
                  }
                }
              }
            }
        }
        ++row;
    }
    cerr<<"n="<<n<<" groups="<<row<<" leaves="<<leaves<<" nodes="<<calls<<'\n';
}
