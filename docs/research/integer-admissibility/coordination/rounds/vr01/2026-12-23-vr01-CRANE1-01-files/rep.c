/* VR01 CRANE1 -- longest repeated block among the base-b words of a^1, ..., a^K.
 * Written from GALENA1/01 section 10 only; the author's code was not read.
 * Words are the ordinary base-b expansions (no padding).  An occurrence is
 * (exponent k, low position p): the block's lowest digit sits at place p of a^k,
 * place 0 being the units digit.  Two occurrences are distinct if (k,p) differ;
 * overlaps inside one word are allowed.  For each length L we stream the words
 * k = 1, 2, ... and report onset(L), the least k at which some length-L block of
 * a^1..a^k has occurred twice, with one witness pair.  Then R(K) = max{L : onset(L) <= K}.
 * Keys are the exact window values (b^L < 2^128 is required).
 *
 *   rep A B K      e.g. rep 3 2 1024, rep 2 3 1024, rep 4 2 32
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned __int128 u128;

typedef struct {
    u128 key;
    int32_t k, p; /* k == 0 marks an empty slot */
} slot;

static uint8_t *dig;  /* all words, each stored most significant digit first */
static long *start;   /* start[k] = offset of a^k, len[k] its length */
static int *len;

static void build(int a, int b, int K) {
    /* limbs in base b^m, little-endian */
    int m = (b == 2) ? 32 : 20;
    uint64_t B = 1;
    for (int t = 0; t < m; t++) B *= (uint64_t)b;
    int cap = 16;
    uint64_t *x = calloc(cap, sizeof(uint64_t));
    int n = 1;
    x[0] = 1;
    start = malloc(sizeof(long) * (K + 2));
    len = malloc(sizeof(int) * (K + 2));
    long total = 0, alloc = 1 << 20;
    dig = malloc(alloc);
    uint8_t *tmp = NULL;
    long tmpcap = 0;
    for (int k = 1; k <= K; k++) {
        uint64_t c = 0;
        for (int i = 0; i < n; i++) {
            uint64_t y = x[i] * (uint64_t)a + c;
            x[i] = y % B;
            c = y / B;
        }
        while (c) {
            if (n == cap) {
                cap *= 2;
                x = realloc(x, sizeof(uint64_t) * cap);
            }
            x[n++] = c % B;
            c /= B;
        }
        long need = (long)n * m;
        if (need > tmpcap) {
            tmpcap = 2 * need;
            tmp = realloc(tmp, tmpcap);
        }
        long q = 0; /* little-endian digits */
        for (int i = 0; i < n; i++) {
            uint64_t y = x[i];
            for (int t = 0; t < m; t++) {
                tmp[q++] = (uint8_t)(y % b);
                y /= b;
            }
        }
        while (q > 1 && tmp[q - 1] == 0) q--;
        if (total + q > alloc) {
            while (total + q > alloc) alloc *= 2;
            dig = realloc(dig, alloc);
        }
        start[k] = total;
        len[k] = (int)q;
        for (long t = 0; t < q; t++) dig[total + t] = tmp[q - 1 - t];
        total += q;
    }
    fprintf(stderr, "a=%d b=%d K=%d total digits %ld\n", a, b, K, total);
}

static uint64_t hash(u128 key) {
    uint64_t h = (uint64_t)key ^ ((uint64_t)(key >> 64) * 0x9E3779B97F4A7C15ULL);
    h ^= h >> 31;
    h *= 0xBF58476D1CE4E5B9ULL;
    h ^= h >> 29;
    return h;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: rep A B K\n");
        return 1;
    }
    int a = atoi(argv[1]), b = atoi(argv[2]), K = atoi(argv[3]);
    build(a, b, K);
    int maxL = 0;
    for (u128 v = 1; v <= (((u128)1) << 126) / b; v *= b) maxL++;
    long windows_all = 0;
    for (int k = 1; k <= K; k++) windows_all += len[k];
    size_t tsize = 1;
    while (tsize < 2 * (size_t)windows_all) tsize <<= 1;
    slot *tab = malloc(sizeof(slot) * tsize);
    printf("# a=%d b=%d K=%d\n", a, b, K);
    for (int L = 1;; L++) {
        if (L > maxL) {
            fprintf(stderr, "L=%d exceeds exact key range\n", L);
            return 2;
        }
        memset(tab, 0, sizeof(slot) * tsize);
        u128 top = 1;
        for (int t = 0; t < L; t++) top *= b;
        long windows = 0;
        int found = 0;
        for (int k = 1; k <= K && !found; k++) {
            int n = len[k];
            if (n < L) continue;
            const uint8_t *w = dig + start[k];
            u128 key = 0;
            for (int t = 0; t < L; t++) key = key * b + w[t];
            for (int s = 0;; s++) { /* window w[s .. s+L-1], low position n-L-s */
                windows++;
                uint64_t h = hash(key) & (tsize - 1);
                while (tab[h].k && tab[h].key != key) h = (h + 1) & (tsize - 1);
                if (tab[h].k) {
                    printf("L %d onset %d witness (%d,%d) (%d,%d)\n", L, k, tab[h].k, tab[h].p, k,
                           n - L - s);
                    found = 1;
                    break;
                }
                tab[h].key = key;
                tab[h].k = k;
                tab[h].p = n - L - s;
                if (s + L >= n) break;
                key = (key - (u128)w[s] * (top / b)) * b + w[s + L];
            }
        }
        if (!found) {
            printf("L %d none windows %ld\n", L, windows);
            break;
        }
    }
    return 0;
}
