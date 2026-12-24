/* CLOVER1, VR01. Direct digit census of x^n in base h over F_2.
   Written from the definition only: digits of G in base h are the remainders of
   repeated division by h. x^(n+1) = x * x^n is updated digit by digit:
   x*c_i + carry_i has degree <= D, so it equals q*h + r with q in {0,1},
   r of degree < D; r is the new digit i and q is carried into digit i+1.
   Usage: census N_EXP [hmask ...]   (no hmask: all 60 monic h, deg 2..5)
   For each h prints, for k = 0..N_EXP-1: least s_h(x^n) over [2^k,2^(k+1)),
   number of n attaining it, smallest such n, and s_h(x^(2^k)). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void run(unsigned h, int E) {
    int D = 31 - __builtin_clz(h);
    long N = 1L << E;
    size_t cap = (size_t)(N / D + 4);
    unsigned char *dig = calloc(cap, 1);
    unsigned char nd[64], nc[64];
    for (unsigned c = 0; c < (1u << D); c++)
        for (unsigned cin = 0; cin < 2; cin++) {
            unsigned t = (c << 1) | cin, q = (t >> D) & 1;
            if (q) t ^= h;
            nd[c * 2 + cin] = (unsigned char)t;
            nc[c * 2 + cin] = (unsigned char)q;
        }
    long top = 0;              /* index of highest digit in use */
    dig[0] = 1;                /* x^0 = 1 */
    long *mn = malloc(sizeof(long) * E), *cnt = malloc(sizeof(long) * E),
         *arg = malloc(sizeof(long) * E), *atp = malloc(sizeof(long) * E);
    for (int k = 0; k < E; k++) { mn[k] = 1L << 62; cnt[k] = 0; arg[k] = -1; atp[k] = -1; }
    int k = -1;
    for (long n = 1; n < N; n++) {
        unsigned carry = 0; long s = 0;
        for (long i = 0; i <= top; i++) {
            unsigned idx = dig[i] * 2u + carry;
            dig[i] = nd[idx]; carry = nc[idx]; s += (dig[i] != 0);
        }
        if (carry) { top++; dig[top] = 1; s++; }
        if ((n & (n - 1)) == 0) { k++; atp[k] = s; }
        if (s < mn[k]) { mn[k] = s; cnt[k] = 1; arg[k] = n; }
        else if (s == mn[k]) cnt[k]++;
    }
    printf("h=0x%x D=%d\n", h, D);
    for (int j = 0; j < E; j++)
        printf("  k=%d min=%ld count=%ld first=%ld at2k=%ld\n", j, mn[j], cnt[j], arg[j], atp[j]);
    fflush(stdout);
    free(dig); free(mn); free(cnt); free(arg); free(atp);
}

int main(int argc, char **argv) {
    int E = atoi(argv[1]);
    if (argc > 2) { for (int a = 2; a < argc; a++) run((unsigned)strtoul(argv[a], 0, 0), E); }
    else for (int D = 2; D <= 5; D++) for (unsigned lo = 0; lo < (1u << D); lo++) run((1u << D) | lo, E);
    return 0;
}
