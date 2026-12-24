/* VR01 CRANE1 -- least s_h(x^n) over [2^k, 2^(k+1)) over F_2 (peer rerun of CLOVER1).
 * Written from the definition in the VR01 prior map only (digits in base h are the
 * remainders of repeated division by h); CLOVER1's and COPPER1's code were not read.
 * Instead of dividing, the base-h digits of x^(n+1) are obtained from those of x^n by
 * multiplying each digit by x: x*d_i + c_(i-1) = c_i*h + r_i with c_i the top bit of d_i
 * (deg h = D), so r_i = (d_i << 1) ^ c_(i-1) ^ (c_i ? h : 0).  This is exact, digit by digit.
 *   shdigits H KMAX   (H as an integer bit mask, low bit = constant term)
 * Output per k: "k min count first" for 2^k <= n < 2^(k+1).
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    unsigned h = (unsigned)strtoul(argv[1], NULL, 0);
    int K = atoi(argv[2]);
    int D = 31 - __builtin_clz(h);
    long cap = (1L << (K + 1)) / D + 16;
    uint8_t *d = calloc(cap, 1);
    long len = 1;
    d[0] = 1; /* x^0 = 1 */
    long nz = 1;
    long mn = -1, cnt = 0, first = 0;
    int k = -1;
    for (long n = 0; n < (1L << (K + 1)); n++) {
        if (n >= 1) {
            int kn = 63 - __builtin_clzl((unsigned long)n);
            if (kn != k) {
                if (k >= 0) printf("k=%d min=%ld count=%ld first=%ld\n", k, mn, cnt, first);
                k = kn;
                mn = -1;
            }
            if (mn < 0 || nz < mn) { mn = nz; cnt = 0; first = n; }
            if (nz == mn) cnt++;
        }
        /* x^n -> x^(n+1) */
        unsigned c = 0;
        nz = 0;
        for (long i = 0; i < len; i++) {
            unsigned di = d[i];
            unsigned ci = (di >> (D - 1)) & 1;
            unsigned r = ((di << 1) ^ c ^ (ci ? h : 0)) & ((1u << D) - 1);
            d[i] = (uint8_t)r;
            nz += r != 0;
            c = ci;
        }
        if (c) { d[len++] = 1; nz++; }
    }
    printf("k=%d min=%ld count=%ld first=%ld\n", k, mn, cnt, first);
    return 0;
}
