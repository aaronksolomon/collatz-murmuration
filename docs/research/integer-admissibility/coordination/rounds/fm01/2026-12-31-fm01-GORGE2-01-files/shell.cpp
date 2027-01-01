#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using I = std::uint64_t;
using U = std::uint32_t;
const I D = 1ULL << 31;
struct Mass { U fusion, sign, exit; };
Mass mean(Mass x, Mass y) {
    return {U((I(x.fusion)+y.fusion)/2),U((I(x.sign)+y.sign)/2),U((I(x.exit)+y.exit)/2)};
}

struct Range {
    I low = D, fail = D, count = 0, skipped = 0;
    int zl = 0, zu = 0, hl = 0, hu = 0;
    void add(int h, int z, Mass w) {
        assert(I(w.fusion)+w.sign+w.exit <= D);
        if (w.exit == D) { ++skipped; return; }
        ++count;
        I a = I(w.fusion)*D/(D-w.exit), b = I(w.sign)*D/(D-w.exit);
        if (a < low) { low=a; zl=z; hl=h; }
        if (b < fail) { fail=b; zu=z; hu=h; }
    }
    void emit(int h, int k, int t) {
        std::cout << h << ',' << k << ',' << t << ',' << count << ',' << skipped << ','
                  << low << ',' << hl << ',' << zl << ',' << D-fail << ',' << hu << ',' << zu << std::endl;
    }
};

int main(int argc, char** argv) {
    assert(argc == 5);
    int H=std::atoi(argv[1]), Z=std::atoi(argv[2]), L=std::atoi(argv[3]), U0=std::atoi(argv[4]);
    assert(H>=10 && H<=17 && Z>=32768 && Z<=2097152 && L>0 && U0<=H);
    int W=2*Z+1, N=W*(H+1);
    int p[20]={1};
    for (int j=1; j<=H+1; ++j) p[j]=3*p[j-1];
    auto id=[&](int g,int z) {
        if (g<0 || (!g && z<0)) {g=-g; z=-z;}
        return g>H || std::abs(z)>Z ? N : g*W+z+Z;
    };
    std::vector<Mass> a(N+1), b(N+1);
    std::vector<std::array<int,2>> edges(N);
    for (int g=0; g<=H; ++g) for (int z=(g ? -Z : 0); z<=Z; ++z) {
        for (int e=0; e<2; ++e) {
            int f=(z+e+2*Z)&1, h=g+f-e, c=e+std::max(h,0)-g;
            int y=p[c]*z+p[std::max(-h,0)]*f-p[std::max(h,0)]*e;
            assert(y%2==0);
            edges[id(g,z)][e]=id(h,y/2);
        }
    }
    auto fix=[&](std::vector<Mass>& x) {
        x[N]={0,0,D};
        x[id(0,0)]={D,0,0};
        x[id(0,1)]={0,D,0};
    };
    fix(a);
    Mass first{};
    std::cout << "step,n,fusion,sign,exit" << std::endl;
    for (int n=1; n<=L; ++n) {
        for (int i=Z; i<N; ++i) b[i]=mean(a[edges[i][0]],a[edges[i][1]]);
        first=b[id(0,1)];
        fix(b);
        a.swap(b);
        if (n%32==0 || n==L)
            std::cout << "step," << n << ',' << first.fusion << ',' << first.sign << ',' << first.exit << std::endl;
    }
    assert(I(first.fusion)+first.sign+first.exit<=D);
    std::cout << "height,radius,gap,count,skip,low,g_min,z_min,high,g_max,z_max" << std::endl;
    for (int h=U0; h<=H; ++h) for (int radius=Z/4; radius<=Z; radius*=2) {
        Range total;
        for (int g=0; g<=h; ++g) {
            Range part;
            for (int z=(g ? -radius : 0); z<=radius; ++z) {
                if (g && z%3==0) continue;
                if (g<h && 2*std::abs(z)+p[g]<=radius) continue;
                part.add(g,z,a[id(g,z)]);
                total.add(g,z,a[id(g,z)]);
            }
            if (h==U0 || h==H) part.emit(h,radius,g);
        }
        total.emit(h,radius,-1);
        std::cout << "q," << h << ',' << radius << ','
                  << first.fusion+total.low*first.exit/D << ','
                  << D-first.sign-total.fail*first.exit/D << std::endl;
    }
}
