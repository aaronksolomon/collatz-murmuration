/* First-return map R at S0 of the six-state transducer of BAIKAL1/01 Proposition 2.
   Polynomials over F_2 are bit masks (bit i = coefficient of x^i). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t u64;
/* (state, digit) -> next state, e, B */
static const int NS[6][2] = {{0, 1}, {0, 2}, {1, 3}, {4, 0}, {3, 5}, {2, 0}};
static const int EE[6][2] = {{1, 1}, {0, 0}, {1, 1}, {0, 0}, {1, 0}, {1, 1}};
static const u64 BB[6][2] = {{0, 2}, {0, 0}, {1, 2}, {0, 0}, {0, 0}, {1, 2}};

/* first return of an odd parameter A at S0; *blocks = number of blocks */
static inline u64 R(u64 A, int *blocks) {
    int s = 0, n = 0;
    do {
        int a = (int)(A & 1);
        u64 A1 = A >> 1;
        if (EE[s][a]) A1 ^= (A1 << 1) ^ (A1 << 2);
        A = A1 ^ BB[s][a];
        s = NS[s][a];
        n++;
    } while (s != 0);
    *blocks = n;
    return A;
}

static inline int resm(u64 A) { /* A mod m as c0 + 2*c1, using x^3 = 1, x^2 = x + 1 */
    const u64 M0 = 0x9249249249249249ULL;
    int c0 = __builtin_parityll(A & M0), c1 = __builtin_parityll(A & (M0 << 1)), c2 = __builtin_parityll(A & (M0 << 2));
    return (c0 ^ c2) | ((c1 ^ c2) << 1);
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    int D = atoi(argv[2]);
    if (!strcmp(argv[1], "check")) {
        for (int d = 2; d <= D; d++)
            for (u64 A = (1ULL << d) | 1; A < (2ULL << d); A += 2) {
                int b;
                u64 r = R(A, &b);
                printf("%llu %llu %d\n", (unsigned long long)A, (unsigned long long)r, b);
            }
        return 0;
    }
    if (!strcmp(argv[1], "inj")) {
        printf("d | odd | collisions | image by A mod m: 0,1,x,x+1 | even images | class 1 of degree d\n");
        for (int d = 2; d <= D; d++) {
            u64 n = 1ULL << d, top = 1ULL << d, coll = 0, img[4] = {0, 0, 0, 0}, ev = 0;
            uint8_t *bm = calloc(n / 8 + 1, 1);
            for (u64 A = top | 1; A < 2 * top; A += 2) {
                int b; u64 X = R(A, &b);
                if ((X >> d) != 1) { printf("degree not preserved at %llu\n", (unsigned long long)A); return 4; }
                u64 k = X - top;
                if (bm[k >> 3] & (1 << (k & 7))) coll++;
                bm[k >> 3] |= (uint8_t)(1 << (k & 7));
                img[resm(X)]++; ev += !(X & 1);
            }
            printf("%d | %llu | %llu | %llu,%llu,%llu,%llu | %llu | %llu\n", d, (unsigned long long)(n / 2), (unsigned long long)coll, (unsigned long long)img[0],
                   (unsigned long long)img[1], (unsigned long long)img[2], (unsigned long long)img[3], (unsigned long long)ev, (unsigned long long)(n / 4));
            free(bm);
        }
        return 0;
    }
    printf("d | odd | trapped | cycles (period in returns x count; blocks) | trapped by A mod m: 0,1,x,x+1 | trapped with A(1)=1 | odd multiples of m | of them trapped | longest exit of a multiple (returns) | longest exit of any (returns) | longest tail\n");
    for (int d = 2; d <= D; d++) {
        u64 n = 1ULL << (d - 1), base = (1ULL << d) | 1;
        uint8_t *st = calloc(n, 1); /* 0 unknown, 1 on current path, 2 exits, 3 trapped, 4 on a cycle */
        uint16_t *ht = calloc(n, 2); /* steps to exit, or distance to cycle */
        if (!st || !ht) { printf("out of memory at d=%d\n", d); return 2; }
        u64 trapped = 0, byres[4] = {0, 0, 0, 0}, native = 0, mult = 0, multtrapped = 0, ncyc = 0;
        unsigned maxexm = 0, maxex = 0, maxtail = 0;
        int nper = 0, per[64], perb[64]; u64 perc[64];
        for (u64 i = 0; i < n; i++) {
            if (st[i]) continue;
            u64 A = base + 2 * i; int b;
            u64 j = i; int res = 0; unsigned h = 0;
            for (;;) {
                if (st[j] == 1) { /* closed on the current path: a new cycle through j */
                    u64 k = j; int len = 0, blocks = 0;
                    do { u64 X = R(base + 2 * k, &b); blocks += b; st[k] = 4; ht[k] = 0; k = (X - base) >> 1; len++; } while (k != j);
                    ncyc++;
                    int q; for (q = 0; q < nper; q++) if (per[q] == len && perb[q] == blocks) break;
                    if (q == nper && nper < 64) { per[q] = len; perb[q] = blocks; perc[q] = 0; nper++; }
                    if (q < 64) perc[q]++;
                    res = 3; h = 0; break;
                }
                if (st[j] >= 2) { res = st[j] == 2 ? 2 : 3; h = ht[j]; break; }
                st[j] = 1;
                u64 X = R(base + 2 * j, &b);
                if (!(X & 1)) { res = 2; h = 1; st[j] = 2; ht[j] = 1; break; }
                j = (X - base) >> 1;
            }
            /* second pass: count the path length to the stopping point, then assign heights */
            u64 k = i; unsigned len = 0;
            while (st[k] == 1) { u64 X = R(base + 2 * k, &b); k = (X - base) >> 1; len++; if (len > 60000) { printf("path too long\n"); return 3; } }
            k = i; unsigned c = len;
            while (st[k] == 1) { u64 X = R(base + 2 * k, &b); st[k] = (uint8_t)res; ht[k] = (uint16_t)(h + c + (res == 2 ? 0 : 0)); c--; k = (X - base) >> 1; }
            (void)A;
        }
        for (u64 i = 0; i < n; i++) {
            u64 A = base + 2 * i; int r = resm(A);
            if (r == 0) mult++;
            if (st[i] >= 3) {
                trapped++; byres[r]++; native += (u64)__builtin_parityll(A);
                if (r == 0) multtrapped++;
                if (st[i] == 3 && ht[i] > maxtail) maxtail = ht[i];
            } else {
                if (ht[i] > maxex) maxex = ht[i];
                if (r == 0 && ht[i] > maxexm) maxexm = ht[i];
            }
        }
        printf("%d | %llu | %llu | ", d, (unsigned long long)n, (unsigned long long)trapped);
        for (int q = 0; q < nper; q++) printf("%dx%llu(%d) ", per[q], (unsigned long long)perc[q], perb[q]);
        if (!nper) printf("none ");
        printf("| %llu,%llu,%llu,%llu | %llu | %llu | %llu | %u | %u | %u\n", (unsigned long long)byres[0], (unsigned long long)byres[1], (unsigned long long)byres[2],
               (unsigned long long)byres[3], (unsigned long long)native, (unsigned long long)mult, (unsigned long long)multtrapped, maxexm, maxex, maxtail);
        fflush(stdout);
        free(st); free(ht);
    }
    return 0;
}
