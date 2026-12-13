// Independent exhaustive catalogue of weak-Schur prefixes, including grouped masks.
// Build: c++ -O3 -std=c++17 enumerate_prefixes.cc -o enumerate_prefixes
#include <array>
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
std::string filter;
std::array<std::array<std::array<Bits,4>,4>,M+1> compatible{};
std::array<unsigned,M+1> single{};
std::array<std::array<std::array<Bits,5>,4>,M+1> later_ok{};
std::uint64_t visits=0, solutions=0;
struct Group {
    std::uint64_t size=0;
    std::array<unsigned,M+1> masks{};
};
std::map<std::string,Group> groups;
struct Domain {
    std::array<Bits,4> cannot{}, used_bits{}, pair_sum{};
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
void record(const Domain &s){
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
    if(key!=filter)return;
    auto &g=groups[key];
    std::array<Bits,4> word{};
    for(int i=1;i<=n;i++)word[w[i]]|=bit(i);
    std::array<Bits,5> possible{};
    for(int k=0;k<4;k++)possible[rename[k]]=~s.pair_sum[k];
    // Bits indexed from the first possible occurrence, position n+1.
    Bits forced=((s.pair_sum[0]&s.pair_sum[1]&s.pair_sum[2]&s.pair_sum[3])>>(n+1))|1;
    Bits forbidden5=0;
    while(forced) {
        int a=first(forced);
        forced ^= bit(a);
        forbidden5 |= forced<<a;
    }
    possible[4]=~forbidden5;
    for(int i=1;i<=n;i++){
        single[i]|=1U<<w[i];
        auto &a=compatible[i][w[i]];
        for(int k=0;k<4;k++)a[k]|=word[k];
        auto &b=later_ok[i][w[i]];
        for(int k=0;k<5;k++)b[k]|=possible[k];
    }
    g.size++;
    for(int i=1;i<=n;i++)g.masks[i]|=1U<<w[i];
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
        const Bits saved=s.cannot[k], saved_sums=s.pair_sum[k];
        s.pair_sum[k]|=s.used_bits[k]<<i;
        s.used_bits[k]|=b;
        auto &count=s.have[k];
        for(int u=0;u<count;u++)s.cannot[k]|=forbid[i][s.elems[k][u]];
        color[i]=k;
        s.elems[k][count++]=i;
        search(unassigned^b,s,used+(k==used),depth+1);
        --count;
        s.cannot[k]=saved;
        s.pair_sum[k]=saved_sums;
        s.used_bits[k]^=b;
    }
}
int main(int argc,char **argv){
    if (argc!=5)return 2;
    n=std::atoi(argv[1]);palette_size=std::atoi(argv[2]);grouping=std::atoi(argv[3]);filter=argv[4];
    if(n<1||n>M||palette_size<2||palette_size>4||grouping<0||grouping>n)return 2;
    for(int c=3;c<=n;c++)for(int a=1;2*a<c;a++){
        int b=c-a;
        forbid[a][b]|=bit(c);forbid[b][a]|=bit(c);
        forbid[a][c]|=bit(b);forbid[c][a]|=bit(b);
        forbid[b][c]|=bit(a);forbid[c][b]|=bit(a);
    }
    Domain d;
    int used=0;
    Bits remain=(bit(n+1)-1)^1;
    if(static_cast<int>(filter.size())!=grouping)return 2;
    for(int i=1;i<=grouping;i++){
        const unsigned k=filter[i-1]-'1';
        if(k>=static_cast<unsigned>(palette_size) || k>static_cast<unsigned>(used) || (d.cannot[k]&bit(i)))return 3;
        if(k==static_cast<unsigned>(used))++used;
        color[i]=k;
        for(int z=0;z<d.have[k];z++)d.cannot[k]|=forbid[i][d.elems[k][z]];
        d.elems[k][d.have[k]++]=i;
        d.pair_sum[k]|=d.used_bits[k]<<i;
        d.used_bits[k]|=bit(i);
        remain^=bit(i);
    }
    search(remain,d,used,grouping);
    for(const auto &[key,g]:groups){
        std::cerr << g.size << " ";
        for(int i=1;i<=n;i++)std::cerr<<std::hex<<g.masks[i];
        std::cerr<<std::dec<<"\n";
    }
    for(int i=1;i<=n;i++)for(int c=0;c<4;c++){
        if(!(single[i]&(1U<<c)))continue;
        for(int j=i+1;j<=n;j++)for(int d=0;d<4;d++)
            if((single[j]&(1U<<d)) && !(compatible[i][c][d]&bit(j)))
                std::cout<<i<<" "<<c+1<<" "<<j<<" "<<d+1<<"\n";
    }
    for(int i=1;i<=n;i++)for(int c=0;c<4;c++)if(single[i]&(1U<<c)){
        if(i>1 && (single[i]&(single[i]-1))==0)continue;
        for(int d=0;d<5;d++){
            const int start=(d==4)?2*n+2:n+2, stop=(d==4)?197:2*n-1;
            for(int j=start;j<=stop;j++){
                int off=(d==4)?j-2*n-2:j;
                if(!(later_ok[i][c][d]&bit(off)) && !(i>1 && !(later_ok[1][0][d]&bit(off))))
                    std::cout<<i<<" "<<c+1<<" "<<j<<" "<<d+1<<"\n";
            }
        }
    }
    std::cerr << "n="<<n<<" groups="<<groups.size()<<" colorings="<<solutions<<" nodes="<<visits<<"\n";
}
