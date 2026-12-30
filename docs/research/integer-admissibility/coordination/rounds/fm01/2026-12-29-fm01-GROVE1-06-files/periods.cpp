// FM01 GROVE1/06, independent enumeration of normalized orbits.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <sys/resource.h>
#include <algorithm>
using U = std::uint32_t;
using N = std::uint64_t;

long rss() {
    struct rusage r{};
    assert(!getrusage(RUSAGE_SELF, &r));
    assert(r.ru_maxrss < 1000000000);
    return r.ru_maxrss;
}

template<bool tri> void census(unsigned q) {
    U full = U((N(1) << q)-1);
    U freebits = full ^ 1u;
    for (unsigned i=1; i<q; i*=2) freebits ^= U(1) << i;
    N count=0, opt=0;
    unsigned best=q+1;
    U witness=0;
    U subset=freebits;
    for (;;) {
        const U g=subset|1;
        unsigned peak=0;
        U x=g;
        for (unsigned t=0; t<q; ++t) {
            peak=std::max(peak,unsigned(__builtin_popcount(x)));
            x=(x ^ (x<<1) ^ (tri ? x<<2 : 0u)) & full;
        }
        assert(x==g);
        if (peak<best) { best=peak; witness=g; opt=1; }
        else if (best==peak) ++opt;
        ++count;
        if (!(count & ((1<<20)-1))) rss();
        if (!subset) break;
        subset=(subset-1)&freebits;
    }
    assert(count*q==(N(1)<<(q-1)));
    std::printf("q %u f %u orbits %llu min %u optimal %llu witness %x\n",
                q,tri?7:3,count,best,opt,witness);
}

void triples(int q) {
    unsigned count=0;
    for(int i=1; i<q; ++i) for(int j=i+1; j<q; ++j) {
        for (int a : {0,i,j}) {
            unsigned w=0;
            for(int v=0; v<q; ++v) {
                bool z=false;
                for (int b : {0,i,j}) {
                    int m=(q+b-a)%q;
                    z^=(m&v)==m;
                }
                w+=z;
            }
            assert(2*w>=unsigned(q));
            ++count;
        }
    }
    std::printf("triple translates %u RSS bytes %ld\n",count,rss());
}

int main() {
    for (int q=2; q<=32; q*=2) {
        census<false>(q);
        census<true>(q);
        triples(q);
        std::fflush(stdout);
    }
}
