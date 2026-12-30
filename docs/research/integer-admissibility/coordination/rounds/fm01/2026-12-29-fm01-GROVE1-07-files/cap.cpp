#include <cassert>
#include <algorithm>
#include <cstdint>
#include <iostream>
using I = std::int64_t;
struct Z { I a, b; };
// For n<=26 all tested coordinates are below 2^29, including one exit.
// The largest products are < 8*2^58, inside int64_t.
bool below(Z z, I X) {
    I r = X-z.a;
    return r>=0 && r*r>=2*z.b*z.b;
}
bool entry(Z z, I X) {
    // For w < -1/2 the unique predecessor is odd and below the cap.
    I t=2*z.a+1;
    if (t*t<8*z.b*z.b) return false;
    return !below({2*z.b,z.a},X);
}
Z step(Z z) {
    if(z.a%2) return {z.a+z.b,z.b+(z.a+1)/2};
    return {z.b,z.a/2};
}
void strip(int n) {
    I X=I(1)<<n;
    I all=0,in=0,covered=0,longest=0,f=0,g=0,df=0,dg=0,a0=0;
    for(I b=0;b<=X/2;++b) {
        while((a0+1)*(a0+1)<=2*b*b) ++a0;
        // a=floor(bp) or one more, upper bound w<=1/p.
        for(I a=a0;a<=a0+1;++a) {
            Z z{a,b};
            if(!(a+b)||2*a*a>(2*b+1)*(2*b+1)||!below(z,X)) continue;
            ++all;
            if(n<=15) {
                Z t=z;
                for(int j=1;j<=2*n;++j) {
                    t=step(t);
                    if(!below(t,X)) break;
                    df+=(j==n);
                    dg+=(j==2*n);
                }
            }
            if(!entry(z,X)) continue;
            ++in;
            I len=0;
            do {
                ++len;
                assert(len<=2*X);
                z=step(z);
            } while(below(z,X));
            covered+=len;
            longest=std::max(len,longest);
            f+=std::max<I>(0,len-n);
            g+=std::max<I>(0,len-2*n);
        }
    }
    assert(covered<=all);
    I cyclic=all-covered;
    f+=cyclic; g+=cyclic;
    if(n<=15) assert(f==df && g==dg);
    std::cout<<"tower "<<n<<" "<<all<<" "<<f<<" "<<g<<" "<<in<<" "<<longest<<" "<<cyclic<<std::endl;
}
template<int Q> void integer(int n) {
    I X=I(1)<<n, f=0, g=0;
    for(I x=1;x<=X;++x) {
        I y=x;
        for(int i=1;i<=2*n;++i) {
            y=(y%2)?(Q*y+1)/2:y/2;
            if(y>X) break;
            f+=(i==n);
            g+=(i==2*n);
        }
    }
    std::cout<<Q<<" "<<n<<" "<<X<<" "<<f<<" "<<g<<std::endl;
}
int main() {
    std::cout<<"map n F0 Fn F2n [entries longest_open_length cyclic_points]"<<std::endl;
    for(int n=8;n<=26;++n) {strip(n);integer<3>(n);integer<5>(n);}
}
