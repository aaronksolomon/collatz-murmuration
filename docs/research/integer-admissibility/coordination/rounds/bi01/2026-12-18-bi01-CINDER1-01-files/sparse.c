/* sparse.c -- BI01 CINDER1/01, run R3.
 * Exact least value of s2(N)+s3(N) over [2^k, 2^(k+1)) for K0 <= k <= K1 (k <= 62),
 * without visiting every N.  If s2(N)+s3(N) <= a+b+1 then s2(N) <= a or s3(N) <= b.
 * Side A lists every N in the range with s2(N) <= a; side B every N with s3(N) <= b.
 * If the least value v found satisfies v <= a+b+1, then v is the exact minimum and the
 * count of N attaining each value <= a+b+1 is exact (side B counts only N with s2 > a).
 * Exact integer arithmetic.  Usage: sparse K0 K1 outfile
 * Build: gcc -O3 -march=native -fopenmp -o sparse sparse.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

typedef unsigned __int128 u128;
static uint8_t T10[59049];
static uint64_t pow3[41];
static double binom[70][70];

static inline int s3nz(uint64_t n) {
    int s = 0;
    while (n) { uint64_t q = n / 59049u; s += T10[n - q * 59049u]; n = q; }
    return s;
}

typedef struct { uint64_t cnt[80]; uint64_t arg[80]; } res_t;
static void res_init(res_t *r) { memset(r->cnt, 0, sizeof r->cnt); for (int i = 0; i < 80; i++) r->arg[i] = ~0ull; }
static inline void res_add(res_t *r, int v, uint64_t n) { r->cnt[v]++; if (n < r->arg[v]) r->arg[v] = n; }
static void res_merge(res_t *t, const res_t *r) { for (int i = 0; i < 80; i++) { t->cnt[i] += r->cnt[i]; if (r->arg[i] < t->arg[i]) t->arg[i] = r->arg[i]; } }

/* side A: top bit k set, exactly i further ones among the k low bits */
static void sideA(int k, int i, res_t *tot) {
    if (i == 0) { uint64_t n = 1ull << k; res_add(tot, 1 + s3nz(n), n); return; }
    #pragma omp parallel
    {
        res_t r; res_init(&r);
        #pragma omp for schedule(dynamic, 1)
        for (int p = k - 1; p >= i - 1; p--) {       /* p = highest of the i low ones */
            uint64_t base = (1ull << k) | (1ull << p);
            if (i == 1) { res_add(&r, 2 + s3nz(base), base); continue; }
            uint64_t m = (1ull << (i - 1)) - 1, lim = 1ull << p;   /* i-1 ones below p */
            while (m < lim) {
                uint64_t n = base | m;
                res_add(&r, 1 + i + s3nz(n), n);
                uint64_t c = m & -m, rr = m + c;
                m = (((rr ^ m) >> 2) / c) | rr;
            }
        }
        #pragma omp critical
        res_merge(tot, &r);
    }
}

/* side B: recursion over ternary digit positions, at most b nonzero digits */
typedef struct { uint64_t val; int pos; int used; } pre_t;
static uint64_t LO, HI; static int AA, BB;
static void recB(uint64_t val, int pos, int used, res_t *r) {
    /* val has `used` nonzero digits, all at positions >= pos; add digits below pos */
    if (val >= LO) { int s2 = __builtin_popcountll(val); if (s2 > AA) res_add(r, s2 + used, val); }
    if (used == BB) return;
    for (int p = pos - 1; p >= 0; p--) {
        if ((u128)val + (u128)pow3[p + 1] - 1 < (u128)LO) break;   /* cannot reach LO any more */
        for (int d = 1; d <= 2; d++) {
            u128 v = (u128)val + (u128)d * pow3[p];
            if (v >= (u128)HI) continue;
            recB((uint64_t)v, p, used + 1, r);
        }
    }
}
static void sideB(int k, int a, int b, res_t *tot) {
    LO = 1ull << k; HI = 1ull << (k + 1); AA = a; BB = b;
    static pre_t pre[200000]; int np = 0;
    /* prefixes with one or two digits placed */
    for (int p = 40; p >= 0; p--) for (int d = 1; d <= 2; d++) {
        u128 v = (u128)d * pow3[p];
        if (v >= (u128)HI) continue;
        if (v + (u128)pow3[p] - 1 < (u128)LO) continue;
        uint64_t v1 = (uint64_t)v;
        if (v1 >= LO) { int s2 = __builtin_popcountll(v1); if (s2 > a) res_add(tot, s2 + 1, v1); }
        if (b < 2) continue;
        for (int q = p - 1; q >= 0; q--) {
            if ((u128)v1 + (u128)pow3[q + 1] - 1 < (u128)LO) break;
            for (int e = 1; e <= 2; e++) {
                u128 w = (u128)v1 + (u128)e * pow3[q];
                if (w >= (u128)HI) continue;
                pre[np].val = (uint64_t)w; pre[np].pos = q; pre[np].used = 2; np++;
            }
        }
    }
    #pragma omp parallel
    {
        res_t r; res_init(&r);
        #pragma omp for schedule(dynamic, 1)
        for (int t = 0; t < np; t++) recB(pre[t].val, pre[t].pos, pre[t].used, &r);
        #pragma omp critical
        res_merge(tot, &r);
    }
}

static double costA(int k, int a) { double s = 0; for (int i = 0; i <= a - 1; i++) s += binom[k][i]; return s * 12e-9; }
static double costB(int l, int b) { double s = 0, p = 1; for (int j = 0; j <= b; j++) { s += binom[l][j] * p; p *= 2; } return s * 6e-9; }

int main(int argc, char **argv) {
    int K0 = atoi(argv[1]), K1 = atoi(argv[2]);
    FILE *out = fopen(argv[3], "w");
    for (int n = 0; n < 59049; n++) { int s = 0, t = n; while (t) { if (t % 3) s++; t /= 3; } T10[n] = s; }
    pow3[0] = 1; for (int i = 1; i <= 40; i++) pow3[i] = pow3[i - 1] * 3;
    for (int n = 0; n < 70; n++) { binom[n][0] = 1; for (int j = 1; j <= n; j++) binom[n][j] = binom[n - 1][j - 1] + (j <= n - 1 ? binom[n - 1][j] : 0); }
    for (int k = K0; k <= K1; k++) {
        int l = 0; while (l < 40 && pow3[l] < (1ull << (k + 1))) l++;   /* ternary digits available */
        int s = 6, a = 0, b = 0, v = 1000; res_t tot; double t0 = omp_get_wtime();
        for (;;) {
            /* best split a+b = s */
            double best = 1e300;
            for (int x = 1; x <= s - 1; x++) { double c = costA(k, x) + costB(l, s - x); if (c < best) { best = c; a = x; b = s - x; } }
            res_init(&tot);
            for (int i = 0; i <= a - 1; i++) sideA(k, i, &tot);
            sideB(k, a, b, &tot);
            v = 0; while (v < 80 && tot.cnt[v] == 0) v++;
            if (v <= s + 1) break;
            s = (v - 1 > s + 2) ? s + 2 : v - 1;       /* next budget; never more than needed */
        }
        fprintf(out, "K %d min %d count %llu argmin %llu s2 %d s3 %d a %d b %d sec %.1f",
                k, v, (unsigned long long)tot.cnt[v], (unsigned long long)tot.arg[v],
                __builtin_popcountll(tot.arg[v]), s3nz(tot.arg[v]), a, b, omp_get_wtime() - t0);
        for (int w = v + 1; w <= a + b + 1; w++) fprintf(out, " next %d count %llu", w, (unsigned long long)tot.cnt[w]);
        fprintf(out, "\n"); fflush(out);
    }
    fclose(out);
    return 0;
}
