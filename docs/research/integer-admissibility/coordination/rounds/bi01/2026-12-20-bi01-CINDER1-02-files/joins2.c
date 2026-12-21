/* joins2.c -- BI01 CINDER1/02, run W4.  joins.c of CINDER1/01 with a control matched on leading digits.
 *
 * Changes: (1) the control U2* = 3^v m* now takes m* pseudorandom, odd, prime to 3, within a relative
 * distance 2^-8 of m = U2 / 3^v (and with 3^v m* of the same bit length as U2), so U2* shares the
 * leading digits of U2 in both bases; (2) the digit changes are also counted with the top removed:
 * D2int leaves out the 9 pairs among the top 10 binary digits, D3int the 5 pairs among the top 6
 * ternary digits; (3) ten numbers per join enter the moments:
 * D2(U), D3(U), D2(U2), D3(U2), D2(U2*), D3(U2*), D2int(U), D3int(U), D2int(U2), D3int(U2).
 * The text of joins.c follows with these changes.
 * A join of two maximal odd runs of the Collatz shortcut map is an odd multiple of three
 *   U = 3^r a = 1 + 2^e (2^r' a' - 1),  a, a' odd, e >= 1, r' >= 1,
 * and the next join on the same trajectory is U2 = 3^r' a'.  U2 is a function of U alone:
 * U - 1 = 2^e w with w odd, w + 1 = 2^r' a'.   x(U) = D2(U) + D3(U), adjacent digit changes.
 * For every U = 3 mod 6 in [2^k, 2^(k+1)), K0 <= k <= K1, this computes x(U), x(U2) and x(U2*),
 * where U2* is a pseudorandom odd multiple of three with the same bit length and the same
 * 3-adic valuation as U2 ("a separately paired join of the same size").
 * Output per k: joint histograms of (x(U), x(U2)) and (x(U), x(U2*)); and, per stratum (e, r')
 * with e, r' capped at 4, the first and second moments of the six numbers
 * D2(U), D3(U), D2(U2), D3(U2), D2(U2*), D3(U2*).
 * Exact integer arithmetic; the control uses splitmix64 seeded by (seed, chunk), so the
 * output does not depend on thread scheduling.  Usage: joins2 K0 K1 seed outfile
 * Build: gcc -O3 -march=native -fopenmp -o joins2 joins2.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

#define XM 96
#define NV 10
typedef struct {
    uint64_t h[XM][XM], hc[XM][XM];
    uint64_t n[5][5]; double s1[5][5][NV], s2[5][5][NV][NV];
    uint64_t fallback;
} acc_t;

static inline int D2(uint64_t u) { return __builtin_popcountll(u ^ (u >> 1)) - 1; }
static inline int D3(uint64_t u) { int c = 0, p = u % 3; u /= 3; while (u) { int d = u % 3; c += (d != p); p = d; u /= 3; } return c; }
static inline int D2top(uint64_t u) { int len = 64 - __builtin_clzll(u); if (len <= 10) return D2(u); return __builtin_popcountll(((u ^ (u >> 1)) >> (len - 10)) & 0x1FF); }
static inline int D3top(uint64_t u) { int d[48], n = 0; while (u) { d[n++] = u % 3; u /= 3; } int c = 0; for (int j = (n > 6 ? n - 6 : 0); j + 1 < n; j++) c += (d[j] != d[j + 1]); return c; }
static inline uint64_t sm64(uint64_t *s) { uint64_t z = (*s += 0x9E3779B97F4A7C15ull); z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull; z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; return z ^ (z >> 31); }

int main(int argc, char **argv) {
    int K0 = atoi(argv[1]), K1 = atoi(argv[2]); uint64_t seed = strtoull(argv[3], 0, 10);
    FILE *out = fopen(argv[4], "w");
    const uint64_t CH = 1ull << 22;
    for (int k = K0; k <= K1; k++) {
        uint64_t lo = 1ull << k, hi = 1ull << (k + 1), nch = (hi - lo + CH - 1) / CH;
        acc_t *tot = calloc(1, sizeof(acc_t));
        #pragma omp parallel
        {
            acc_t *a = calloc(1, sizeof(acc_t));
            #pragma omp for schedule(dynamic, 2)
            for (uint64_t c = 0; c < nch; c++) {
                uint64_t n0 = lo + c * CH, n1 = n0 + CH; if (n1 > hi) n1 = hi;
                uint64_t rs = seed * 0x100000001B3ull + ((uint64_t)k << 40) + c;
                uint64_t u = n0 + ((3 + 6 - n0 % 6) % 6);          /* first U = 3 mod 6 */
                for (; u < n1; u += 6) {
                    int e = __builtin_ctzll(u - 1); uint64_t w = (u - 1) >> e;
                    int r = __builtin_ctzll(w + 1); uint64_t ap = (w + 1) >> r;
                    uint64_t u2 = ap; for (int i = 0; i < r; i++) u2 *= 3;
                    int k2 = 63 - __builtin_clzll(u2), v2 = 0; uint64_t m = u2, p3 = 1;
                    while (m % 3 == 0) { m /= 3; v2++; p3 *= 3; }
                    /* control: odd m* not divisible by 3 with 3^v2 m* in [2^k2, 2^(k2+1)) */
                    uint64_t mlo = ((1ull << k2) + p3 - 1) / p3, mhi = ((1ull << k2) * 2 - 1) / p3, ms = m;
                    uint64_t dl = m >> 8, wl = (m - dl > mlo) ? m - dl : mlo, wh = (m + dl < mhi) ? m + dl : mhi;
                    int got = 0;
                    if (wh >= wl + 12) {
                        for (int t = 0; t < 64; t++) { uint64_t x = wl + sm64(&rs) % (wh - wl + 1); if ((x & 1) && x % 3 && x != m) { ms = x; got = 1; break; } }
                    }
                    if (!got) a->fallback++;
                    uint64_t u2s = ms * p3;
                    int v[NV] = { D2(u), D3(u), D2(u2), D3(u2), D2(u2s), D3(u2s), 0, 0, 0, 0 };
                    v[6] = v[0] - D2top(u); v[7] = v[1] - D3top(u); v[8] = v[2] - D2top(u2); v[9] = v[3] - D3top(u2);
                    int x1 = v[0] + v[1], x2 = v[2] + v[3], x2s = v[4] + v[5];
                    a->h[x1 < XM ? x1 : XM - 1][x2 < XM ? x2 : XM - 1]++;
                    a->hc[x1 < XM ? x1 : XM - 1][x2s < XM ? x2s : XM - 1]++;
                    int ei = e < 4 ? e : 4, ri = r < 4 ? r : 4;
                    a->n[ei][ri]++;
                    for (int i = 0; i < NV; i++) { a->s1[ei][ri][i] += v[i]; for (int j = i; j < NV; j++) a->s2[ei][ri][i][j] += (double)v[i] * v[j]; }
                }
            }
            #pragma omp critical
            {
                for (int i = 0; i < XM; i++) for (int j = 0; j < XM; j++) { tot->h[i][j] += a->h[i][j]; tot->hc[i][j] += a->hc[i][j]; }
                for (int e = 0; e < 5; e++) for (int r = 0; r < 5; r++) { tot->n[e][r] += a->n[e][r];
                    for (int i = 0; i < NV; i++) { tot->s1[e][r][i] += a->s1[e][r][i]; for (int j = 0; j < NV; j++) tot->s2[e][r][i][j] += a->s2[e][r][i][j]; } }
                tot->fallback += a->fallback;
            }
            free(a);
        }
        fprintf(out, "K %d fallback %llu\n", k, (unsigned long long)tot->fallback);
        for (int i = 0; i < XM; i++) for (int j = 0; j < XM; j++) if (tot->h[i][j] || tot->hc[i][j])
            fprintf(out, "H %d %d %d %llu %llu\n", k, i, j, (unsigned long long)tot->h[i][j], (unsigned long long)tot->hc[i][j]);
        for (int e = 1; e < 5; e++) for (int r = 1; r < 5; r++) {
            fprintf(out, "M %d %d %d %llu", k, e, r, (unsigned long long)tot->n[e][r]);
            for (int i = 0; i < NV; i++) fprintf(out, " %.0f", tot->s1[e][r][i]);
            for (int i = 0; i < NV; i++) for (int j = i; j < NV; j++) fprintf(out, " %.0f", tot->s2[e][r][i][j]);
            fprintf(out, "\n");
        }
        fflush(out); free(tot);
    }
    fclose(out); return 0;
}
