/* VR01 CRANE1 -- valuations of signed sums of four powers of a base b.
 * Written from GABBRO1/01 A3 and C1-C3 definitions only; the author's code was not read.
 * A normalized G4 description: N = b^h + s1 b^j + s2 b^i + s3, 0 < i < j < h <= cap,
 * s1, s2, s3 in {+1,-1}; there are 8*C(cap,3) of them.  We record v2(N).
 * Arithmetic is exact modulo 2^128; a residue 0 (v2 >= 128) aborts the run.
 *
 *   g4 brute CAP BASE        every description, output "H h v count" for every v
 *   g4 match CAP T [P]       only descriptions with v2 >= T, by matching low T bits;
 *                            output "H h v count" for v >= T, and each description
 *                            with v >= P as "W h j i s1 s2 s3 v"
 *   g4 family CAP            the ordered family F_r(3^d), r = 3^e (GABBRO1/01 C2), directly;
 *                            output "F h j i e d v formula_ok"
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

static int v2(u128 x) {
    uint64_t lo = (uint64_t)x;
    if (lo) return __builtin_ctzll(lo);
    uint64_t hi = (uint64_t)(x >> 64);
    if (hi) return 64 + __builtin_ctzll(hi);
    return 128;
}

static u128 *powers(int cap, int base) {
    u128 *p = malloc(sizeof(u128) * (cap + 1));
    p[0] = 1;
    for (int e = 1; e <= cap; e++) p[e] = p[e - 1] * (u128)base;
    return p;
}

static void die_zero(int h, int j, int i) {
    fprintf(stderr, "ZERO residue mod 2^128 at h=%d j=%d i=%d\n", h, j, i);
    exit(3);
}

static int brute(int cap, int base) {
    u128 *p = powers(cap, base);
    long long *hist = calloc((size_t)(cap + 1) * 129, sizeof(long long));
#pragma omp parallel for schedule(dynamic, 1)
    for (int h = 3; h <= cap; h++) {
        long long *row = hist + (size_t)h * 129;
        for (int j = 2; j < h; j++)
            for (int a = 0; a < 2; a++) {
                u128 x = a ? p[h] - p[j] : p[h] + p[j];
                for (int i = 1; i < j; i++) {
                    u128 y0 = x + p[i], y1 = x - p[i];
                    u128 c[4] = {y0 + 1, y0 - 1, y1 + 1, y1 - 1};
                    for (int t = 0; t < 4; t++) {
                        int v = v2(c[t]);
                        if (v == 128) die_zero(h, j, i);
                        row[v]++;
                    }
                }
            }
    }
    for (int h = 3; h <= cap; h++)
        for (int v = 0; v < 129; v++)
            if (hist[(size_t)h * 129 + v]) printf("H %d %d %lld\n", h, v, hist[(size_t)h * 129 + v]);
    return 0;
}

static int match(int cap, int T, int P) {
    u128 *p = powers(cap, 3);
    uint64_t mask = (T == 64) ? ~0ULL : ((1ULL << T) - 1);
    size_t nb = (size_t)1 << T;
    int ne = 4 * cap;
    /* entries: value s2*3^i + s3 for i = 1..cap */
    u128 *val = malloc(sizeof(u128) * ne);
    int *idx = malloc(sizeof(int) * ne);
    uint32_t *head = calloc(nb + 1, sizeof(uint32_t));
    int *ord = malloc(sizeof(int) * ne);
    for (int i = 1, n = 0; i <= cap; i++)
        for (int a = 0; a < 4; a++, n++) {
            u128 y = (a & 2) ? (u128)0 - p[i] : p[i];
            y = (a & 1) ? y - 1 : y + 1;
            val[n] = y;
            idx[n] = i;
        }
    for (int n = 0; n < ne; n++) head[((uint64_t)val[n] & mask) + 1]++;
    for (size_t b = 0; b < nb; b++) head[b + 1] += head[b];
    uint32_t *fill = malloc(sizeof(uint32_t) * nb);
    memcpy(fill, head, sizeof(uint32_t) * nb);
    for (int n = 0; n < ne; n++) ord[fill[(uint64_t)val[n] & mask]++] = n;
    free(fill);
    long long *hist = calloc((size_t)(cap + 1) * 129, sizeof(long long));
#pragma omp parallel for schedule(dynamic, 16)
    for (int h = 3; h <= cap; h++) {
        long long *row = hist + (size_t)h * 129;
        for (int j = 2; j < h; j++)
            for (int a = 0; a < 2; a++) {
                u128 x = a ? p[h] - p[j] : p[h] + p[j];
                uint64_t key = (uint64_t)((u128)0 - x) & mask;
                for (uint32_t q = head[key]; q < head[key + 1]; q++) {
                    int n = ord[q];
                    if (idx[n] >= j) continue;
                    int v = v2(x + val[n]);
                    if (v == 128) die_zero(h, j, idx[n]);
                    if (v < T) { fprintf(stderr, "matcher bug\n"); exit(4); }
                    row[v]++;
                    if (v >= P) {
                        int a2 = n & 3; /* entry n = 4*(i-1) + a2 */
#pragma omp critical
                        printf("W %d %d %d %c %c %c %d\n", h, j, idx[n], a ? '-' : '+',
                               (a2 & 2) ? '-' : '+', (a2 & 1) ? '-' : '+', v);
                    }
                }
            }
    }
    for (int h = 3; h <= cap; h++)
        for (int v = T; v < 129; v++)
            if (hist[(size_t)h * 129 + v]) printf("H %d %d %lld\n", h, v, hist[(size_t)h * 129 + v]);
    return 0;
}

static int family(int cap) {
    u128 *p = powers(cap, 3);
    long long r = 1;
    for (int e = 1;; e++) {
        r *= 3;
        if ((r - 1) / 2 + e > cap) break;
        for (long long d = 1;; d++) {
            long long h = r * d, j = (r + 1) * d / 2 + e, i = (r - 1) * d / 2 + e;
            if (h > cap) break;
            if (!(j < h)) continue; /* ordered condition */
            /* F_r(3^d) = 3^{rd} - 3^{j} + 3^{i} - 1 */
            u128 n = p[h] - p[j] + p[i] - 1;
            int v = v2(n);
            if (v == 128) die_zero((int)h, (int)j, (int)i);
            int lam = v2(p[d] - 1), ve = __builtin_ctz(e);
            int ok = (lam > ve) ? (v == 3 * lam + ve) : -1; /* -1: formula not asserted */
            printf("F %lld %lld %lld %d %lld %d %d\n", h, j, i, e, d, v, ok);
        }
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc >= 4 && !strcmp(argv[1], "brute")) return brute(atoi(argv[2]), atoi(argv[3]));
    if (argc >= 4 && !strcmp(argv[1], "match")) return match(atoi(argv[2]), atoi(argv[3]), argc >= 5 ? atoi(argv[4]) : 129);
    if (argc >= 3 && !strcmp(argv[1], "family")) return family(atoi(argv[2]));
    fprintf(stderr, "usage: g4 brute CAP BASE | match CAP T | family CAP\n");
    return 1;
}
