/* erdos.c -- BI01 CINDER1/01, run R5.
 * f(k) = position of the lowest digit 2 in the ternary expansion of 2^k (digit 0 is the units digit).
 * 2^k mod 3^j depends only on k mod 2*3^(j-1), and the three lifts k, k+P, k+2P (P = 2*3^(j-1))
 * give the three values of digit j.  So the k whose lowest j digits avoid 2 form a tree with
 * exactly 2^(j-1) residues at level j; it is searched depth first and no k is skipped.
 * Output: residues alive at each level (exact baseline), and for every k < 2*3^(DMAX-1) with
 * f(k) >= c(k), the histogram hist[c][f], where c(k) is the size class: 2*3^(c-2) <= k < 2*3^(c-1).
 * Arithmetic modulo 3^120 in three limbs of base 3^40; exact.
 * Usage: erdos DMAX outfile.   Build: gcc -O3 -march=native -fopenmp -o erdos erdos.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

typedef unsigned __int128 u128;
#define NL 3
#define CAP 120
#define CMAX 40
static uint64_t T;                 /* 3^40 */
static uint64_t pow3[41];
typedef struct { uint64_t l[NL]; } num;
static num G[CMAX + 2];            /* G[j] = 2^(2*3^(j-1)) mod 3^120 */
static int DMAX;

static inline num mulmod(const num *x, const num *y) {
    num r; u128 acc = 0, carry = 0;
    for (int i = 0; i < NL; i++) {
        acc = carry; carry = 0;
        for (int a = 0; a <= i; a++) {
            u128 p = (u128)x->l[a] * y->l[i - a];
            carry += (uint64_t)(p / T); acc += (uint64_t)(p % T);
        }
        carry += (uint64_t)(acc / T); r.l[i] = (uint64_t)(acc % T);
    }
    return r;
}
static inline int digit(const num *x, int j) { return (int)((x->l[j / 40] / pow3[j % 40]) % 3); }
static inline int first2(const num *x, int from) {
    for (int j = from; j < CAP; j++) if (digit(x, j) == 2) return j;
    return CAP;
}

typedef struct { uint64_t alive[CMAX + 2]; uint64_t hist[CMAX + 2][CAP + 2]; int rec[CMAX + 2]; uint64_t recarg[CMAX + 2]; } acc_t;
static void record(acc_t *a, int c, int f, uint64_t k) {
    a->hist[c][f]++;
    if (f > a->rec[c] || (f == a->rec[c] && k < a->recarg[c])) { a->rec[c] = f; a->recarg[c] = k; }
}
/* node at level j: k < P_j represents its class; digits 0..j-1 of 2^k avoid 2; c = size class of k */
static void dfs(int j, uint64_t k, num x, int c, acc_t *a) {
    a->alive[j]++;
    if (j == DMAX) { record(a, c, first2(&x, j), k); return; }
    uint64_t P = 2 * pow3[j - 1];
    num y = x;
    for (int i = 0; i < 3; i++) {
        if (i) y = mulmod(&y, &G[j]);
        uint64_t k2 = k + i * P; int c2 = i ? j + 1 : c;
        if (digit(&y, j) == 2) { if (c2 <= j) record(a, c2, j, k2); continue; }
        dfs(j + 1, k2, y, c2, a);
    }
}
typedef struct { int j; uint64_t k; num x; int c; } node;
static node Q[1 << 16]; static int NQ;
static void collect(int j, int J0, uint64_t k, num x, int c, acc_t *a) {
    if (j == J0) { Q[NQ].j = j; Q[NQ].k = k; Q[NQ].x = x; Q[NQ].c = c; NQ++; return; }
    a->alive[j]++;
    uint64_t P = 2 * pow3[j - 1];
    num y = x;
    for (int i = 0; i < 3; i++) {
        if (i) y = mulmod(&y, &G[j]);
        uint64_t k2 = k + i * P; int c2 = i ? j + 1 : c;
        if (digit(&y, j) == 2) { if (c2 <= j) record(a, c2, j, k2); continue; }
        collect(j + 1, J0, k2, y, c2, a);
    }
}
int main(int argc, char **argv) {
    DMAX = atoi(argv[1]); FILE *out = fopen(argv[2], "w");
    pow3[0] = 1; for (int i = 1; i <= 40; i++) pow3[i] = pow3[i - 1] * 3; T = pow3[40];
    memset(&G[1], 0, sizeof(num)); G[1].l[0] = 4;
    for (int j = 1; j <= CMAX; j++) { num s = mulmod(&G[j], &G[j]); G[j + 1] = mulmod(&s, &G[j]); }
    static acc_t tot; memset(&tot, 0, sizeof tot);
    num one; memset(&one, 0, sizeof one); one.l[0] = 1;
    int J0 = DMAX < 13 ? DMAX : 13;
    collect(1, J0, 0, one, 1, &tot);        /* level 1: k = 0 mod 2, digit 0 of 2^k is 1 */
    #pragma omp parallel
    {
        acc_t *a = calloc(1, sizeof(acc_t));
        #pragma omp for schedule(dynamic, 4)
        for (int i = 0; i < NQ; i++) dfs(Q[i].j, Q[i].k, Q[i].x, Q[i].c, a);
        #pragma omp critical
        {
            for (int j = 0; j <= CMAX + 1; j++) tot.alive[j] += a->alive[j];
            for (int c = 0; c <= CMAX + 1; c++) {
                for (int f = 0; f <= CAP + 1; f++) tot.hist[c][f] += a->hist[c][f];
                if (a->hist[c][a->rec[c]] && (a->rec[c] > tot.rec[c] || (a->rec[c] == tot.rec[c] && (!tot.hist[c][tot.rec[c]] || a->recarg[c] < tot.recarg[c])))) { tot.rec[c] = a->rec[c]; tot.recarg[c] = a->recarg[c]; }
            }
        }
        free(a);
    }
    fprintf(out, "# erdos DMAX %d CAP %d\n", DMAX, CAP);
    for (int j = 1; j <= DMAX; j++) fprintf(out, "ALIVE %d %llu\n", j, (unsigned long long)tot.alive[j]);
    for (int c = 1; c <= DMAX; c++) {
        fprintf(out, "REC %d %d %llu\n", c, tot.rec[c], (unsigned long long)tot.recarg[c]);
        for (int f = 0; f <= CAP + 1; f++) if (tot.hist[c][f]) fprintf(out, "H %d %d %llu\n", c, f, (unsigned long long)tot.hist[c][f]);
    }
    fclose(out); return 0;
}
