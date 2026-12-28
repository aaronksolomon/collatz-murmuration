/* CLOVER1, VR01 wave 2: subst.c of wave 1 with arrays enlarged to degree 12.
   CLOVER1, VR01. Digit counts of x^n in base h over F_2 by the Frobenius substitution,
   derived here from the definition: if x^p = sum_i c_i h^i then
   x^(2p+b) = sum_i (x^b c_i^2) h^(2i), and x^b c_i^2 = q*h + r with deg q, deg r < D,
   so letter c_i becomes the two letters (r, q) at places 2i, 2i+1 (blocks disjoint).
   Hence the count vector satisfies v_(2p+b)[d] = sum_c v_p[c] * #{d in (r,q) of c,b}.
   Depth-first over the binary digits of n from the top, n in [2^k, 2^(k+1)) at depth k.
   Usage: subst K hmask [w1 .. w_(2^D-1)]  -- optional real weights per digit 1..2^D-1;
   then it also reports, per level, min of (w.v_n)/lambda^(k-2) with lambda read from env LAM. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static unsigned H; static int D, K, ND, useW;
static int L0[2][4096], L1[2][4096];          /* letters (r,q) of sigma_b(c) */
static double W[4096], LAM;
static long mn[64], cnt[64], arg[64], arg2[64], at2k[64];
static double fmn[64]; static long fcnt[64], farg[64];

static unsigned pmul(unsigned a, unsigned b) { unsigned r = 0; while (b) { if (b & 1) r ^= a; a <<= 1; b >>= 1; } return r; }
static void pdivmod(unsigned a, unsigned h, unsigned *q, unsigned *r) {
    int dh = 31 - __builtin_clz(h); unsigned qq = 0;
    while (a && (31 - __builtin_clz(a)) >= dh) { int s = (31 - __builtin_clz(a)) - dh; qq |= 1u << s; a ^= h << s; }
    *q = qq; *r = a;
}
static void dfs(long n, int k, const long *v) {
    long s = 0; for (int c = 1; c < ND; c++) s += v[c];
    if ((n & (n - 1)) == 0) at2k[k] = s;
    if (s < mn[k]) { mn[k] = s; cnt[k] = 1; arg[k] = n; arg2[k] = -1; } else if (s == mn[k]) { if (cnt[k] == 1 || n < arg2[k]) { if (n < arg[k]) { arg2[k] = arg[k]; arg[k] = n; } else if (arg2[k] < 0 || n < arg2[k]) arg2[k] = n; } cnt[k]++; }
    if (useW) {
        double f = 0; for (int c = 1; c < ND; c++) f += W[c] * v[c];
        f /= pow(LAM, k - 2);
        if (f < fmn[k] - 1e-12) { fmn[k] = f; fcnt[k] = 1; farg[k] = n; }
        else if (fabs(f - fmn[k]) <= 1e-12) fcnt[k]++;
    }
    if (k + 1 >= K) return;
    long w[4096];
    for (int b = 0; b < 2; b++) {
        for (int c = 0; c < ND; c++) w[c] = 0;
        for (int c = 1; c < ND; c++) if (v[c]) { w[L0[b][c]] += v[c]; w[L1[b][c]] += v[c]; }
        w[0] = 0;
        dfs(2 * n + b, k + 1, w);
    }
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); H = (unsigned)strtoul(argv[2], 0, 0); D = 31 - __builtin_clz(H); ND = 1 << D;
    useW = argc > 3; if (useW) { LAM = atof(getenv("LAM")); for (int c = 1; c < ND; c++) W[c] = atof(argv[2 + c]); }
    for (int b = 0; b < 2; b++) for (unsigned c = 1; c < (unsigned)ND; c++) {
        unsigned t = pmul(pmul(c, c), b ? 2u : 1u), q, r; pdivmod(t, H, &q, &r);
        L0[b][c] = (int)r; L1[b][c] = (int)q;
    }
    for (int k = 0; k < K; k++) { mn[k] = 1L << 62; fmn[k] = 1e300; }
    static long v[4096]; v[2] = 1;            /* x^1: the single digit x */
    dfs(1, 0, v);
    printf("h=0x%x D=%d\n", H, D);
    for (int k = 0; k < K; k++) {
        printf("  k=%d min=%ld count=%ld first=%ld second=%ld at2k=%ld", k, mn[k], cnt[k], arg[k], arg2[k], at2k[k]);
        if (useW) printf(" phimin_ratio=%.15f phicount=%ld phifirst=%ld", fmn[k], fcnt[k], farg[k]);
        printf("\n");
    }
    return 0;
}
