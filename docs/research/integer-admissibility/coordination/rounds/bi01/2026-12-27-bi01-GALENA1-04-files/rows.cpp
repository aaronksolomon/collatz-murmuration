// GALENA1/04. Each power row is followed, where applicable, by two family records.
#include <gmp.h>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <random>
using U = uint64_t;
std::mt19937_64 gen(2026122704ULL);
U words[3000];
uint16_t half[12000];
uint32_t spread[65536], twice[12000];
mpz_t x, r, y, z, e;
int L(mpz_srcptr a) { return (int)mpz_sizeinbase(a,2); }
int S(mpz_srcptr a) { return (int)mpz_popcount(a); }
void family(mpz_srcptr a) {
    size_t n;
    mpz_export(half,&n,-1,2,0,0,a);
    assert(n<=12000);
    for(size_t i=0;i<n;++i) twice[i]=spread[half[i]];
    mpz_import(e,n,-1,4,0,0,twice);
    int s=S(a);
    assert(S(e)==s);
    mpz_mul(y,a,a);
    mpz_sub(e,y,e);
    assert(mpz_sgn(e)>=0 && mpz_even_p(e));
    mpz_fdiv_q_2exp(e,e,1);
    mpz_mul_ui(z,y,3);
    int u=S(y), v=S(z), t=S(e);
    assert(s+t>=u && 2*u>=v);
    printf(" %d %d %d %d %d %d %d %d %d %d %d", L(a),s,L(y),u,L(z),v,
           2*u-3*s,2*v-3*s,t,s+t-u,2*u-v);
}
int main() {
    for(unsigned i=0;i<65536;i++)
        for(unsigned j=0;j<16;j++) spread[i]|=((i>>j)&1u)<<(2*j);
    mpz_inits(x,r,y,z,e,NULL);
    mpz_set_ui(x,1);
    for(int k=1;k<=200001;k++) {
        mpz_mul_ui(x,x,3);
        printf("%d %d %d",k,L(x),S(x));
        if(k>=64 && k<=100000) {
            family(x);
            int m=L(x)-2,n=(m+63)/64;
            assert(n<=3000);
            for(int j=0;j<n;j++) words[j]=gen();
            mpz_import(r,n,-1,8,0,0,words);
            mpz_fdiv_r_2exp(r,r,m);
            mpz_mul_2exp(r,r,1);
            mpz_setbit(r,0);
            mpz_setbit(r,m+1);
            assert(L(r)==L(x) && mpz_odd_p(r));
            family(r);
            if(k==64 || k==78 || k==10000 || k==10001 || k==50000 || k==100000)
                fprintf(stderr,"parent %d checked\n",k);
        }
        putchar('\n');
    }
    mpz_clears(x,r,y,z,e,NULL);
}
