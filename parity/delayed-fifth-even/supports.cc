// Independent exhaustive catalogue of weak-Schur prefixes, including grouped masks.
// Build: c++ -O3 -std=c++17 enumerate_prefixes.cc -o enumerate_prefixes
#include <array>
#include <fstream>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
using Bits=__uint128_t;
constexpr int M=70;
Bits forbid[M+1][M+1];
int color[M+1], n, palette_size, grouping;
std::uint64_t visits=0, solutions=0;
struct Group {
    std::uint64_t size=0;
    std::array<unsigned,M+1> masks{};
    Bits paired[M+1][4][4]{}, tail[M+1][4][4]{};
};
std::map<std::string,Group> groups;
struct Domain {
    std::array<Bits,4> cannot{};
    std::array<int,4> have{};
    std::array<std::array<int,M+1>,4> elems{};
};
Bits bit(int i){return Bits{1}<<i;}
int last(Bits x){
    const auto hi=uint64_t(x>>64);
    return hi?127-__builtin_clzll(hi):63-__builtin_clzll(uint64_t(x));
}
int first(Bits x){
    const auto lo=uint64_t(x);
    return lo?__builtin_ctzll(lo):64+__builtin_ctzll(uint64_t(x>>64));
}
void record(Domain const &d){
    std::array<int,4> rename{}; rename.fill(-1);
    std::array<int,M+1> w{};
    int next=0;
    for(int i=1;i<=n;i++){
        auto &id=rename[color[i]];
        if(id<0)id=next++;
        w[i]=id;
    }
    std::string key;
    for(int i=1;i<=grouping;i++)key.push_back(char('1'+w[i]));
    auto &g=groups[key];
    g.size++;
    for(int i=1;i<=n;i++)g.masks[i]|=1U<<w[i];
    Bits present[4]{}, allowed[4]{};
    for(int c=0;c<4;c++) { if(rename[c]<0)throw std::logic_error("missing colour"); allowed[rename[c]]=~d.cannot[c]; }
    for(int i=1;i<=n;++i)present[w[i]]|=bit(i);
    for(int i=1;i<=n;++i)for(int c=0;c<4;++c){
        g.paired[i][w[i]][c] |= present[c];
        g.tail[i][w[i]][c] |= allowed[c];
    }
    ++solutions;
}
void search(Bits unassigned, Domain &s, int used, int depth){
    ++visits;
    if(!unassigned){record(s);return;}
    // Occupancy levels encode how many colors disallow a position, without
    // reference to the order of the color labels.
    Bits one=0,two=0,three=0,four=0;
    for(int k=0;k<palette_size;k++){
        four |= three & s.cannot[k];
        three |= two & s.cannot[k];
        two |= one & s.cannot[k];
        one |= s.cannot[k];
    }
    const Bits all=(palette_size==2?two:palette_size==3?three:four);
    if(unassigned&all)return;
    const Bits forced=unassigned & (palette_size==2?one:palette_size==3?two:three);
    const Bits limited=unassigned & (palette_size==2?unassigned:palette_size==3?one:two);
    const int i=forced?last(forced):limited?first(limited):first(unassigned);
    const Bits b=bit(i);
    for(int k=0;k<palette_size && k<=used;k++){
        if(s.cannot[k]&b)continue;
        const Bits saved=s.cannot[k];
        auto &count=s.have[k];
        for(int u=0;u<count;u++)s.cannot[k]|=forbid[i][s.elems[k][u]];
        color[i]=k;
        s.elems[k][count++]=i;
        search(unassigned^b,s,used+(k==used),depth+1);
        --count;
        s.cannot[k]=saved;
    }
}
int main(int argc,char **argv){
    if (argc!=5)return 2;
    n=std::atoi(argv[1]);palette_size=std::atoi(argv[2]);grouping=std::atoi(argv[3]);
    if(n<1||n>M||palette_size<2||palette_size>4||grouping<0||grouping>n)return 2;
    for(int c=3;c<=95;c++)for(int a=1;2*a<c;a++){
        int b=c-a;
        if(b>n)continue;
        forbid[a][b]|=bit(c);forbid[b][a]|=bit(c);
        if(c>n)continue;
        forbid[a][c]|=bit(b);forbid[c][a]|=bit(b);
        forbid[b][c]|=bit(a);forbid[c][b]|=bit(a);
    }
    Domain d;
    search((bit(n+1)-1)^1,d,0,0);
    int row=0;
    for(const auto &[key,g]:groups){
        std::cout << g.size << " ";
        for(int i=1;i<=n;i++)std::cout<<std::hex<<g.masks[i];
        std::cout<<std::dec<<"\n";
        std::ofstream out(std::string(argv[4])+"/"+std::to_string(row++)+".pairs");
        if(!out)throw std::logic_error("cannot write");
        for(int i=1;i<=n;++i)for(int j=i+1;j<=n;++j)for(int c=0;c<4;++c)for(int d=0;d<4;++d)
            if((g.masks[i]>>c&1)&&(g.masks[j]>>d&1)&&!(g.paired[i][c][d]&bit(j)))
                out<<5*(i-1)+c+1<<' '<<5*(j-1)+d+1<<'\n';
        for(int i=1;i<=n;++i)for(int c=0;c<4;++c)if(g.masks[i]>>c&1){
            if(i>1 && (g.masks[i]&(g.masks[i]-1))==0)continue;
            for(int d=0;d<4;++d)for(int j=n+2;j<=95;++j)
                if(!(g.tail[i][c][d]&bit(j)) && (i==1 || (g.tail[1][0][d]&bit(j))))
                    out<<5*(i-1)+c+1<<' '<<5*(j-1)+d+1<<'\n';
        }
    }
    std::cerr << "n="<<n<<" groups="<<groups.size()<<" colorings="<<solutions<<" nodes="<<visits<<"\n";
}
