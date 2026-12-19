/* joint.c -- BI01 CINDER1/01, run R1.
 * Exhaustive over every N in [2^k, 2^(k+1)), k = 4..KMAX:
 *   joint histogram of (s2(N), s3(N))            s_b = number of nonzero digits in base b
 *   least s2+s3, how many N attain it, the smallest such N
 *   the same least value for the dependent pair (2,4) and the independent pair (2,5)
 *   least D2+D3 (adjacent digit changes) over all N and over odd multiples of 3
 * Exact integer arithmetic only.  Usage: joint KMAX outfile
 * Build: gcc -O3 -march=native -fopenmp -o joint joint.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

#define S2MAX 44
#define S3MAX 30
#define ND 48

typedef struct {
    uint64_t h[S2MAX][S3MAX];
    int min23, min24, min25, minD, minDU;
    uint64_t c23, c24, c25, cD, cDU, a23, a24, a25, aD, aDU; /* counts and smallest argmin */
} acc_t;

static void upd(int v, uint64_t n, int *mn, uint64_t *cnt, uint64_t *arg) {
    if (v < *mn) { *mn = v; *cnt = 1; *arg = n; }
    else if (v == *mn) { (*cnt)++; if (n < *arg) *arg = n; }
}

int main(int argc, char **argv) {
    int KMAX = atoi(argv[1]);
    FILE *out = fopen(argv[2], "w");
    const uint64_t CH = 1ull << 22;
    for (int k = 4; k <= KMAX; k++) {
        uint64_t lo = 1ull << k, hi = 1ull << (k + 1);
        uint64_t nch = (hi - lo + CH - 1) / CH;
        acc_t tot; memset(&tot, 0, sizeof tot);
        tot.min23 = tot.min24 = tot.min25 = tot.minD = tot.minDU = 1000;
        #pragma omp parallel
        {
            acc_t a; memset(&a, 0, sizeof a);
            a.min23 = a.min24 = a.min25 = a.minD = a.minDU = 1000;
            #pragma omp for schedule(dynamic, 4)
            for (uint64_t c = 0; c < nch; c++) {
                uint64_t n0 = lo + c * CH, n1 = n0 + CH; if (n1 > hi) n1 = hi;
                int d3[ND], d5[ND]; memset(d3, 0, sizeof d3); memset(d5, 0, sizeof d5);
                int s3 = 0, s5 = 0, len3 = 0, D3 = 0;
                { uint64_t t = n0; int i = 0; while (t) { d3[i] = t % 3; if (d3[i]) s3++; t /= 3; i++; } len3 = i;
                  for (int j = 0; j + 1 < len3; j++) D3 += (d3[j] != d3[j + 1]);
                  t = n0; i = 0; while (t) { d5[i] = t % 5; if (d5[i]) s5++; t /= 5; i++; } }
                for (uint64_t n = n0; n < n1; n++) {
                    int s2 = __builtin_popcountll(n);
                    a.h[s2][s3]++;
                    upd(s2 + s3, n, &a.min23, &a.c23, &a.a23);
                    int s4 = __builtin_popcountll((n | (n >> 1)) & 0x5555555555555555ull);
                    upd(s2 + s4, n, &a.min24, &a.c24, &a.a24);
                    upd(s2 + s5, n, &a.min25, &a.c25, &a.a25);
                    int D2 = __builtin_popcountll(n ^ (n >> 1)) - 1;
                    upd(D2 + D3, n, &a.minD, &a.cD, &a.aD);
                    if ((n & 1) && d3[0] == 0) upd(D2 + D3, n, &a.minDU, &a.cDU, &a.aDU);
                    /* increment base 3, keeping s3, len3, D3 */
                    int i = 0; while (d3[i] == 2) i++;
                    int top = (i < len3 - 1) ? i : len3 - 2;
                    for (int j = 0; j <= top; j++) D3 -= (d3[j] != d3[j + 1]);
                    for (int j = 0; j < i; j++) d3[j] = 0;
                    s3 -= i; if (d3[i] == 0) s3++; d3[i]++;
                    if (i >= len3) len3 = i + 1;
                    top = (i < len3 - 1) ? i : len3 - 2;
                    for (int j = 0; j <= top; j++) D3 += (d3[j] != d3[j + 1]);
                    /* increment base 5 */
                    i = 0; while (d5[i] == 4) { d5[i] = 0; s5--; i++; }
                    if (d5[i] == 0) s5++; d5[i]++;
                }
            }
            #pragma omp critical
            {
                for (int i = 0; i < S2MAX; i++) for (int j = 0; j < S3MAX; j++) tot.h[i][j] += a.h[i][j];
                #define MERGE(mn, cn, ar) if (a.mn < tot.mn) { tot.mn = a.mn; tot.cn = a.cn; tot.ar = a.ar; } \
                    else if (a.mn == tot.mn) { tot.cn += a.cn; if (a.ar < tot.ar) tot.ar = a.ar; }
                MERGE(min23, c23, a23) MERGE(min24, c24, a24) MERGE(min25, c25, a25) MERGE(minD, cD, aD) MERGE(minDU, cDU, aDU)
            }
        }
        fprintf(out, "K %d min23 %d count %llu argmin %llu min24 %d argmin %llu min25 %d count %llu argmin %llu minD %d count %llu argmin %llu minDU %d count %llu argmin %llu\n",
                k, tot.min23, (unsigned long long)tot.c23, (unsigned long long)tot.a23, tot.min24, (unsigned long long)tot.a24,
                tot.min25, (unsigned long long)tot.c25, (unsigned long long)tot.a25, tot.minD, (unsigned long long)tot.cD,
                (unsigned long long)tot.aD, tot.minDU, (unsigned long long)tot.cDU, (unsigned long long)tot.aDU);
        for (int i = 0; i < S2MAX; i++) for (int j = 0; j < S3MAX; j++)
            if (tot.h[i][j]) fprintf(out, "H %d %d %d %llu\n", k, i, j, (unsigned long long)tot.h[i][j]);
        fflush(out);
    }
    fclose(out);
    return 0;
}
