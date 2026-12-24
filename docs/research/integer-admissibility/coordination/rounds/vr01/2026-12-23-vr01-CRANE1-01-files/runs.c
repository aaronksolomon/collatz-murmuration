/* VR01 CRANE1 -- longest runs of equal binary digits of 3^k, and the Lemma C census.
 * Written from COPPER1/01 sections 4.3 and 7 only; the author's code was not read.
 *
 *   runs longest KMAX           per k: "R k zero_run one_run" for 1 <= k <= KMAX
 *                               (maximal runs over the whole word, top bit to bit 0)
 *   runs random KMAX SEED       control: a pseudorandom odd integer with the bit length
 *                               of 3^k, top bit 1, per k (splitmix64 stream); same output
 *   runs lemmac KMAX MINLEN     every maximal run [a,b) of zeros or ones of 3^k,
 *                               2 <= k <= KMAX, with a >= 3 and b - a >= MINLEN; output
 *                               "C k digit a b top cls ok": top = 1 if b is the bit length,
 *                               cls = I (3 | r) or B, ok = Lemma C conclusion holds for 3^(k-1)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint32_t *x;
static int n, cap;

static void times3(void) {
    uint64_t c = 0;
    for (int i = 0; i < n; i++) {
        uint64_t y = (uint64_t)x[i] * 3 + c;
        x[i] = (uint32_t)y;
        c = y >> 32;
    }
    if (c) {
        if (n == cap) {
            cap *= 2;
            x = realloc(x, sizeof(uint32_t) * cap);
        }
        x[n++] = (uint32_t)c;
    }
}

static int bit(const uint32_t *w, long i) { return (w[i >> 5] >> (i & 31)) & 1; }

static long bitlen(const uint32_t *w, int nl) {
    return 32L * (nl - 1) + (32 - __builtin_clz(w[nl - 1]));
}

static void longest(const uint32_t *w, int nl, int *z, int *o) {
    long L = bitlen(w, nl);
    int bz = 0, bo = 0, cur = 0, prev = -1;
    for (long i = 0; i < L; i++) {
        int d = bit(w, i);
        cur = (d == prev) ? cur + 1 : 1;
        prev = d;
        if (d) {
            if (cur > bo) bo = cur;
        } else if (cur > bz)
            bz = cur;
    }
    *z = bz;
    *o = bo;
}

static uint64_t sm(uint64_t *s) {
    uint64_t z = (*s += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}

/* r = y mod 2^b for the low b bits of w, as a multiple-limb value; test 3 | r */
static int mod3_low(const uint32_t *w, long b) {
    /* 2^32 = 1 mod 3, so sum of limbs mod 3 */
    uint64_t s = 0;
    long full = b >> 5;
    for (long i = 0; i < full; i++) s += w[i] % 3;
    if (b & 31) s += (w[full] & ((1u << (b & 31)) - 1)) % 3;
    return (int)(s % 3);
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    int K = atoi(argv[2]);
    cap = 1024;
    x = calloc(cap, sizeof(uint32_t));
    n = 1;
    x[0] = 1;
    if (!strcmp(argv[1], "longest")) {
        for (int k = 1; k <= K; k++) {
            times3();
            int z, o;
            longest(x, n, &z, &o);
            printf("R %d %d %d\n", k, z, o);
        }
        return 0;
    }
    if (!strcmp(argv[1], "random")) {
        uint64_t s = strtoull(argv[3], NULL, 10);
        uint32_t *r = malloc(sizeof(uint32_t) * 8192);
        for (int k = 1; k <= K; k++) {
            times3();
            long L = bitlen(x, n);
            int nl = (int)((L + 31) / 32);
            for (int i = 0; i < nl; i++) r[i] = (uint32_t)sm(&s);
            int tb = (int)((L - 1) & 31);
            r[nl - 1] &= (tb == 31) ? 0xFFFFFFFFu : ((1u << (tb + 1)) - 1);
            r[nl - 1] |= 1u << tb;
            r[0] |= 1;
            int z, o;
            longest(r, nl, &z, &o);
            printf("R %d %d %d\n", k, z, o);
        }
        return 0;
    }
    if (!strcmp(argv[1], "lemmac")) {
        int minlen = atoi(argv[3]);
        uint32_t *prev = malloc(sizeof(uint32_t) * 8192);
        int pn = 0;
        for (int k = 1; k <= K; k++) {
            memcpy(prev, x, sizeof(uint32_t) * n);
            pn = n;
            times3();
            if (k < 2) continue;
            long L = bitlen(x, n), PL = bitlen(prev, pn);
            long i = 0;
            while (i < L) {
                int d = bit(x, i);
                long j = i;
                while (j < L && bit(x, j) == d) j++;
                long a = i, b = j;
                if (a >= 3 && b - a >= minlen) {
                    /* r = y mod 2^b (zeros) or 2^b - (y mod 2^b) (ones); 2^b = 2^(b mod 2) mod 3 */
                    int m = mod3_low(x, b);
                    int r3 = d ? (int)(((b & 1) ? 2 : 1) + 3 - m) % 3 : m;
                    int cls = (r3 == 0) ? 'I' : 'B';
                    int ok = 1;
                    if (cls == 'I') { /* x = 3^(k-1) has digit d on [a-1, b) */
                        for (long t = a - 1; t < b; t++)
                            if ((t < PL ? bit(prev, t) : 0) != d) ok = 0;
                    } else { /* alternates on [a+1, b) */
                        for (long t = a + 2; t < b; t++)
                            if ((t < PL ? bit(prev, t) : 0) == (t - 1 < PL ? bit(prev, t - 1) : 0)) ok = 0;
                    }
                    printf("C %d %d %ld %ld %d %c %d\n", k, d, a, b, b == L, cls, ok);
                }
                i = j;
            }
        }
        return 0;
    }
    return 1;
}
