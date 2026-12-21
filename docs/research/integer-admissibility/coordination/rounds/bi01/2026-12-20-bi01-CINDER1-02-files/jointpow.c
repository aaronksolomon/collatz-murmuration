/* jointpow.c -- BI01 CINDER1/02, run W5.  One power read in two bases at once.
 * For a base number A prime to 6 and k = 1..KMAX, a^k is kept both as binary limbs and as a
 * ternary digit array (each multiplied by A with carries at every step; exact).  Per k it prints,
 * for the binary word with the lowest 64 and highest 64 digits removed and for the ternary word
 * with the lowest 40 and highest 40 digits removed, the number of nonzero digits in each quarter
 * of that interior (quarter 0 is the lowest).  For the dependent-pair control it also prints the
 * number of nonzero base-4 digits in the same four binary quarters.
 * Line: k  len2  b0 b1 b2 b3  q0 q1 q2 q3  len3  t0 t1 t2 t3      (b: ones; q: nonzero base-4 digits; t: nonzero trits)
 * Usage: jointpow A KMAX outfile.   Build: gcc -O3 -march=native -o jointpow jointpow.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static inline int getbit(const uint64_t *a, long i) { return (a[i >> 6] >> (i & 63)) & 1; }

int main(int argc, char **argv) {
    uint64_t A = strtoull(argv[1], 0, 10); int KMAX = atoi(argv[2]); FILE *out = fopen(argv[3], "w");
    double l2 = 0; { uint64_t t = A; while (t > 1) { l2 += 1; t >>= 1; } l2 += 1; }
    long NW = (long)(KMAX * l2 / 64) + 8, ND = (long)(KMAX * l2 * 0.631) + 16;
    uint64_t *B = calloc(NW, 8); uint8_t *T = calloc(ND, 1);
    long nb = 1, nt = 1; B[0] = 1; T[0] = 1;
    fprintf(out, "# a = %llu\n", (unsigned long long)A);
    for (int k = 1; k <= KMAX; k++) {
        unsigned __int128 c = 0;
        for (long i = 0; i < nb; i++) { c += (unsigned __int128)B[i] * A; B[i] = (uint64_t)c; c >>= 64; }
        if (c) B[nb++] = (uint64_t)c;
        uint64_t cc = 0;
        for (long i = 0; i < nt; i++) { cc += (uint64_t)T[i] * A; T[i] = cc % 3; cc /= 3; }
        while (cc) { T[nt++] = cc % 3; cc /= 3; }
        long len2 = (nb - 1) * 64 + (64 - __builtin_clzll(B[nb - 1]));
        long len3 = nt;
        if (len2 < 64 * 2 + 64 || len3 < 40 * 2 + 40) continue;
        long lo = 64, hi = len2 - 64, w = (hi - lo) / 4;
        long b[4] = {0, 0, 0, 0}, q[4] = {0, 0, 0, 0}, t[4] = {0, 0, 0, 0};
        lo += (lo & 1);                                   /* base-4 digits start at even places */
        w -= (w & 1);
        for (int j = 0; j < 4; j++)
            for (long i = lo + j * w; i < lo + (j + 1) * w; i += 2) {
                int x = getbit(B, i), y = getbit(B, i + 1);
                b[j] += x + y; q[j] += (x | y);
            }
        long lo3 = 40, w3 = (len3 - 80) / 4;
        for (int j = 0; j < 4; j++)
            for (long i = lo3 + j * w3; i < lo3 + (j + 1) * w3; i++) t[j] += (T[i] != 0);
        fprintf(out, "%d %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld %ld\n", k, len2, b[0], b[1], b[2], b[3],
                q[0], q[1], q[2], q[3], len3, t[0], t[1], t[2], t[3], w, w3);
    }
    fclose(out); return 0;
}
