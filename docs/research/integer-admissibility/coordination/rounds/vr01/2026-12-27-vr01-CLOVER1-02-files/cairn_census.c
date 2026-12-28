/* CLOVER1, VR01 wave 2, item 12. Census of cycles by least degree for the carry-free maps of
   CAIRN1/01 sections 1 and 3, written from their definition only:
     T(A) = quot(g_r A, h), r = A mod h, g_0 = 1, over F_2[x].
   Every nonzero start A of degree <= NMAX is followed until it drops below A (numeric order of
   the bit pattern, which refines degree), returns to A (then A is the least element of a cycle:
   counted at deg A), Brent's test finds a cycle not through A, or the orbit passes degree 240 or
   10^6 steps (unresolved). Polynomials up to degree 255 in four 64-bit words.
   Usage: cairn_census NMAX h g_1 g_2 ... g_(2^d - 1)   (all as integers, bit i = coeff of x^i) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct { uint64_t w[4]; } P;
static int deg(const P *a) { for (int i = 3; i >= 0; i--) if (a->w[i]) return 64 * i + 63 - __builtin_clzll(a->w[i]); return -1; }
static int cmp(const P *a, const P *b) { for (int i = 3; i >= 0; i--) if (a->w[i] != b->w[i]) return a->w[i] < b->w[i] ? -1 : 1; return 0; }
static int bit(const P *a, int i) { return (a->w[i >> 6] >> (i & 63)) & 1; }
static void flip(P *a, int i) { a->w[i >> 6] ^= 1ULL << (i & 63); }
static unsigned H, D, G[256];

/* returns 0 if result would exceed degree 255 */
static int step(P *a) {
    /* r = a mod h: low D bits after reduction; compute by long division of a copy */
    int da = deg(a);
    if (da < 0) return 1;
    /* product g*a */
    P r = *a;
    for (int i = da; i >= (int)D; i--) if (bit(&r, i)) for (int j = 0; j <= (int)D; j++) if ((H >> j) & 1) flip(&r, i - (int)D + j);
    unsigned res = (unsigned)(r.w[0] & ((1u << D) - 1));
    unsigned g = G[res];
    int dg = 31 - __builtin_clz(g);
    if (da + dg > 255) return 0;
    P prod = {{0, 0, 0, 0}};
    for (int j = 0; j <= dg; j++) if ((g >> j) & 1) {
        /* prod ^= a << j */
        uint64_t c = 0;
        for (int k = 0; k < 4; k++) {
            uint64_t v = j ? (a->w[k] << j) | c : a->w[k];
            c = j ? a->w[k] >> (64 - j) : 0;
            prod.w[k] ^= v;
        }
    }
    /* quotient of prod by h */
    int dp = deg(&prod);
    P q = {{0, 0, 0, 0}};
    for (int i = dp; i >= (int)D; i--) if (bit(&prod, i)) {
        flip(&q, i - (int)D);
        for (int j = 0; j <= (int)D; j++) if ((H >> j) & 1) flip(&prod, i - (int)D + j);
    }
    *a = q;
    return 1;
}

int main(int argc, char **argv) {
    int NMAX = atoi(argv[1]);
    H = (unsigned)strtoul(argv[2], 0, 0); D = 31 - __builtin_clz(H);
    G[0] = 1;
    for (unsigned r = 1; r < (1u << D); r++) G[r] = (unsigned)strtoul(argv[2 + r], 0, 0);
    long cyc[64] = {0}, unres[64] = {0};
    long lenhist[64][8]; memset(lenhist, 0, sizeof lenhist);
    for (int n = 0; n <= NMAX; n++) {
        for (uint64_t low = 0; low < (1ULL << n); low++) {
            P A = {{0, 0, 0, 0}}; A.w[0] = (1ULL << n) | low;
            P x = A, tort = A; long power = 1, lam = 0, steps = 0; int status = 0; /* 1 least, 2 not, 3 unresolved */
            while (1) {
                if (!step(&x) || deg(&x) > 240 || steps > 1000000) { status = 3; break; }
                steps++; lam++;
                int c = cmp(&x, &A);
                if (c < 0) { status = 2; break; }
                if (c == 0) { status = 1; break; }
                if (cmp(&x, &tort) == 0) { status = 2; break; } /* cycle not through A */
                if (lam == power) { tort = x; power *= 2; lam = 0; }
            }
            if (status == 1) { cyc[n]++; int v = __builtin_ctzll((uint64_t)steps); if (v > 7) v = 7; lenhist[n][v]++; }
            else if (status == 3) unres[n]++;
        }
        printf("n=%d cycles=%ld unresolved=%ld v2len:", n, cyc[n], unres[n]);
        for (int v = 0; v < 8; v++) printf(" %ld", lenhist[n][v]);
        printf("\n"); fflush(stdout);
    }
    long tot = 0; for (int n = 0; n <= NMAX; n++) tot += cyc[n];
    printf("total=%ld\n", tot);
    return 0;
}
