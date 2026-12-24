/* Run 5 (d): the lift of the model to (Z/4)[x], branch on A(0) mod 2.  Independent of CYGNUS1's code. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define L 72
typedef struct { uint8_t c[L]; int deg; } Q;
static void norm(Q *a) { a->deg = -1; for (int i = L - 1; i >= 0; i--) if (a->c[i] & 3) { a->deg = i; break; } }
static int step(Q *a) { /* returns 1 on overflow */
    uint8_t b[L + 2]; memset(b, 0, sizeof b);
    if (a->c[0] & 1) { /* (m*A) then drop constant, divide by x */
        for (int i = 0; i <= a->deg; i++) for (int k = 0; k < 3; k++) b[i + k] = (b[i + k] + a->c[i]) & 3;
    } else memcpy(b, a->c, L);
    if (a->deg + 2 >= L) return 1;
    memset(a->c, 0, L);
    for (int i = 1; i < L + 1; i++) a->c[i - 1] = b[i] & 3;
    norm(a); return 0;
}
static int cmpq(const Q *a, const Q *b) {
    if (a->deg != b->deg) return a->deg < b->deg ? -1 : 1;
    for (int i = a->deg; i >= 0; i--) if (a->c[i] != b->c[i]) return a->c[i] < b->c[i] ? -1 : 1;
    return 0;
}
#define HS (1 << 20)
static Q *keys; static char *used;
static uint64_t hq(const Q *a) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i <= a->deg; i++) { h ^= a->c[i]; h *= 1099511628211ULL; } return h; }
static int insert(const Q *a) { uint32_t i = hq(a) & (HS - 1); while (used[i]) { if (!cmpq(&keys[i], a)) return 0; i = (i + 1) & (HS - 1); } used[i] = 1; keys[i] = *a; return 1; }
int main(void) {
    keys = malloc(sizeof(Q) * HS); used = calloc(HS, 1);
    long esc = 0, und = 0, per = 0, ncyc = 0, bydeg[8] = {0};
    for (uint32_t v = 1; v < 65536; v++) {
        Q a; memset(&a, 0, sizeof a);
        for (int i = 0; i < 8; i++) a.c[i] = (v >> (2 * i)) & 3;
        norm(&a); int sdeg = a.deg;
        Q tort = a, x = a; long power = 1, lam = 0; int fate = 0;
        for (int t = 0; t < 4000; t++) {
            if (step(&x) || x.deg > 64) { fate = 1; break; }
            lam++;
            if (!cmpq(&x, &tort)) { fate = 2; break; }
            if (lam == power) { tort = x; power *= 2; lam = 0; }
        }
        if (fate == 1) esc++;
        else if (fate == 0) und++;
        else {
            per++;
            Q y = x, mn = x;
            for (long t = 0; t < lam; t++) { step(&y); if (cmpq(&y, &mn) < 0) mn = y; }
            if (insert(&mn)) { ncyc++; }
        }
        (void)sdeg;
        if (v == 3 || v == 15 || v == 63 || v == 255 || v == 1023 || v == 4095 || v == 16383 || v == 65535) bydeg[sdeg] = ncyc;
    }
    printf("lift of model to Z/4: escaping %ld, periodic %ld, undecided %ld, distinct cycles %ld\n", esc, per, und, ncyc);
    printf("distinct cycles reached from starts of degree <= l, l = 0..7:");
    for (int l = 0; l < 8; l++) printf(" %ld", bydeg[l]);
    printf("\n");
    return 0;
}
