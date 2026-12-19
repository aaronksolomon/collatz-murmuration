/* powers.c -- BI01 CINDER1/01, run R2.
 * One line per k = 1..KMAX with digit statistics of
 *   A  3^k in base 2          B  2^k in base 3
 *   C  5^k in base 2          (another independent pair)
 *   R  N0 * 3^k in base 2     (same multiplication, pseudorandom odd 64-bit start N0)
 *   X  m^k in base x over F_2, m = x^2+x+1   (the carry-free control, which has the clock)
 * Binary columns: length, ones, adjacent changes, longest run of ones, longest run of zeros.
 * Ternary columns: length, #1, #2, adjacent changes, longest run of 0, of 1, of 2, lowest position of a 2 (-1 if none).
 * Exact arithmetic.  Usage: powers KMAX outfile.  Build: gcc -O3 -march=native -o powers powers.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static int nw_of(const uint64_t *a, int n) { while (n > 1 && a[n - 1] == 0) n--; return n; }
static void mul_small(uint64_t *a, int *n, uint64_t c) {
    unsigned __int128 carry = 0;
    for (int i = 0; i < *n; i++) { carry += (unsigned __int128)a[i] * c; a[i] = (uint64_t)carry; carry >>= 64; }
    if (carry) a[(*n)++] = (uint64_t)carry;
}
static int longest_run_ones(const uint64_t *a, int n, uint64_t *tmp) {
    memcpy(tmp, a, n * sizeof(uint64_t)); int cnt = 0;
    for (;;) {
        int any = 0; for (int i = 0; i < n; i++) if (tmp[i]) { any = 1; break; }
        if (!any) return cnt;
        cnt++;
        for (int i = n - 1; i >= 0; i--) tmp[i] &= (tmp[i] << 1) | (i ? tmp[i - 1] >> 63 : 0);
    }
}
static void bin_stats(const uint64_t *a, int n, uint64_t *t1, uint64_t *t2, FILE *out) {
    n = nw_of(a, n);
    int topbits = 64 - __builtin_clzll(a[n - 1]);
    long len = (long)(n - 1) * 64 + topbits, ones = 0, ch = 0;
    for (int i = 0; i < n; i++) {
        ones += __builtin_popcountll(a[i]);
        uint64_t sh = (a[i] >> 1) | (i + 1 < n ? a[i + 1] << 63 : 0);
        ch += __builtin_popcountll(a[i] ^ sh);
    }
    ch -= 1;                                           /* the pair (top bit, 0 above it) */
    for (int i = 0; i < n; i++) t2[i] = ~a[i];
    if (topbits < 64) t2[n - 1] &= (1ull << topbits) - 1;
    fprintf(out, " %ld %ld %ld %d %d", len, ones, ch, longest_run_ones(a, n, t1), longest_run_ones(t2, n, t1));
}
int main(int argc, char **argv) {
    int KMAX = atoi(argv[1]); FILE *out = fopen(argv[2], "w");
    int NW = (int)(KMAX * 2.33 / 64) + 8, ND = (int)(KMAX * 0.631) + 8;
    uint64_t *A = calloc(NW, 8), *C = calloc(NW, 8), *R = calloc(NW, 8), *X = calloc(NW, 8), *t1 = calloc(NW, 8), *t2 = calloc(NW, 8);
    uint8_t *T = calloc(ND, 1);
    int na = 1, nc = 1, nr = 1, nx = 1, nt = 1;
    A[0] = 1; C[0] = 1; R[0] = 0x9E3779B97F4A7C15ull | 1; X[0] = 1; T[0] = 1;
    fprintf(out, "# N0 = %llu\n# k | A: len ones changes run1 run0 | C | R | X | B: len n1 n2 changes run0 run1 run2 low2\n", (unsigned long long)R[0]);
    for (int k = 1; k <= KMAX; k++) {
        mul_small(A, &na, 3); mul_small(C, &nc, 5); mul_small(R, &nr, 3);
        { /* X *= (1 + x + x^2) over F_2 */
            int n = nx + 1; uint64_t p1 = 0, p2 = 0;
            for (int i = 0; i < n; i++) { uint64_t v = X[i]; X[i] = v ^ (v << 1) ^ (v << 2) ^ p1 ^ p2; p1 = v >> 63; p2 = v >> 62; }
            nx = nw_of(X, n);
        }
        { int carry = 0; for (int i = 0; i < nt; i++) { int v = 2 * T[i] + carry; carry = v >= 3; T[i] = v - 3 * carry; } if (carry) T[nt++] = 1; }
        fprintf(out, "%d", k);
        bin_stats(A, na, t1, t2, out); bin_stats(C, nc, t1, t2, out); bin_stats(R, nr, t1, t2, out); bin_stats(X, nx, t1, t2, out);
        long n1 = 0, n2 = 0, ch = 0; int run[3] = {0, 0, 0}, cur = 0, low2 = -1;
        for (int i = 0; i < nt; i++) {
            int d = T[i]; if (d == 1) n1++; else if (d == 2) { n2++; if (low2 < 0) low2 = i; }
            if (i && T[i - 1] != d) { ch++; cur = 1; } else cur++;
            if (cur > run[d]) run[d] = cur;
        }
        fprintf(out, " %d %ld %ld %ld %d %d %d %d\n", nt, n1, n2, ch, run[0], run[1], run[2], low2);
    }
    fclose(out); return 0;
}
