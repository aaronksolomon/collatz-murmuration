/* orbit2.c -- BI01 CINDER1/02 (wave 2).  orbit.c of CINDER1/01 with the census split by orbit segment.
 *
 * A segment is a maximal stretch of one orbit whose points share the same next failure.  Its first
 * point is its head: a point with no predecessor under the map (n = 1 mod 3 for M), category 1, or the
 * image of a failing point, category 2 (n = 5 mod 6 for the word 11, n = 0 mod 6 for the word 00).
 * Every other start is category 0 and fails together with its head.  For each head the program follows
 * the segment and counts c(t) = number of its points, of bit length 12..B, alive more than t parities
 * past their own bit length; it prints S1(t) = sum of c(t) and S2(t) = sum of c(t)^2 over heads.
 * S1(t) is the pooled count over all starts, and S2(t) its variance when heads are independent.
 * Only the residue words 11 and 00 with the map M are supported here.
 *
 * The text of orbit.c follows, with these additions.
 * Complete census of starts 0 < n0 < 2^B by how long their orbit passes a test on parities.
 *   map M: n -> ceil(3n/2)      map P: n -> floor(3n/2)
 *   map X: carry-free control in F_2[x], A -> (m A + A(0))/x with m = x^2+x+1,
 *          that is A -> xA + A + floor(A/x); "parity" is the constant coefficient.
 * Test = a forbidden parity word (e.g. 11: the orbit meets 3 mod 4 under M), or
 *        Z = Mahler's exact condition for a Z-number, certified on a finite prefix:
 *            fail as soon as some suffix has (1/3) sum_j e_{i+j} (2/3)^j >= 1/2.
 * sigma(n0) = index of the parity whose reading completes the first failure.
 * The first d parities of n0 depend only on n0 mod 2^d, and changing bit d of n0 flips
 * parity d, so the starts alive after d parities form a binary tree that is searched
 * depth first; no start is skipped.  Output: number of residues alive at each depth
 * (exact baseline), and hist[beta][sigma] over every start of bit length beta with
 * sigma >= beta, with the record holder for each beta.  Exact arithmetic (384-bit).
 * Usage: orbit2 M 11 B outfile  or  orbit2 M 00 B outfile
 * Build: gcc -O3 -march=native -fopenmp -o orbit2 orbit2.c
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

#define W 6
#define SMAX 420
#define BMAX 64
typedef struct { uint64_t w[W]; } big;

static inline void big_add(big *a, const big *b) { unsigned __int128 c = 0; for (int i = 0; i < W; i++) { c += (unsigned __int128)a->w[i] + b->w[i]; a->w[i] = (uint64_t)c; c >>= 64; } }
static inline void big_xor(big *a, const big *b) { for (int i = 0; i < W; i++) a->w[i] ^= b->w[i]; }
static inline void big_shr1(big *r, const big *a) { for (int i = 0; i < W - 1; i++) r->w[i] = (a->w[i] >> 1) | (a->w[i + 1] << 63); r->w[W - 1] = a->w[W - 1] >> 1; }
static inline void big_shl1(big *r, const big *a) { for (int i = W - 1; i > 0; i--) r->w[i] = (a->w[i] << 1) | (a->w[i - 1] >> 63); r->w[0] = a->w[0] << 1; }
static inline void big_inc(big *a) { for (int i = 0; i < W; i++) if (++a->w[i]) break; }
static inline int big_bit(const big *a, int t) { return (a->w[t >> 6] >> (t & 63)) & 1; }
static inline int big_ispow2(const big *a, int t) { for (int i = 0; i < W; i++) if (a->w[i] != ((i == (t >> 6)) ? (1ull << (t & 63)) : 0)) return 0; return 1; }

static char MAP; static int ZTEST, PLEN, B; static unsigned PWORD, PMASK;
static big ADDD[BMAX + 1];           /* what flipping bit d of the start adds to the value at time d */

static inline void step(big *x) {
    big h;
    if (MAP == 'M') { int odd = x->w[0] & 1; big_shr1(&h, x); big_add(x, &h); if (odd) big_inc(x); }
    else if (MAP == 'P') { big_shr1(&h, x); big_add(x, &h); }
    else { big l; big_shr1(&h, x); big_shl1(&l, x); big_xor(x, &h); big_xor(x, &l); }
}

typedef struct { unsigned hist; big R; int t; } tst;   /* pattern window, or Z budget R/2^t */
static inline void tst_init(tst *s) { s->hist = 0; memset(&s->R, 0, sizeof(big)); s->R.w[0] = 3; s->t = 1; }
/* read parity number np (0-based); return 1 if this completes a failure */
static inline int tst_read(tst *s, int e, int np) {
    if (!ZTEST) {
        s->hist = ((s->hist << 1) | (unsigned)e) & PMASK;
        return (np + 1 >= PLEN && s->hist == PWORD);
    }
    int t = s->t;
    if (e) {
        if (!big_bit(&s->R, t) || big_ispow2(&s->R, t)) return 1;      /* budget r <= 1 */
        s->R.w[t >> 6] &= ~(1ull << (t & 63));                         /* r - 1 */
    }
    big d; big_shl1(&d, &s->R); big_add(&s->R, &d);                    /* times 3, denominator 2^(t+1) */
    int top = big_bit(&s->R, t) + 2 * big_bit(&s->R, t + 1) + 4 * big_bit(&s->R, t + 2);
    if (top >= 3) { memset(&s->R, 0, sizeof(big)); s->R.w[0] = 3; s->t = 1; }   /* r >= 3/2: fresh suffix governs */
    else s->t = t + 1;
    return 0;
}

#define TMAX 120
typedef struct {
    uint64_t alive[BMAX + 2];
    uint64_t hist[3][BMAX + 1][SMAX + 2];   /* [category][bit length][sigma] */
    double S1[TMAX + 1], S2[TMAX + 1];      /* [bit length][sigma]; sigma = SMAX+1 means not failed by SMAX */
    int rec[BMAX + 1]; uint64_t recarg[BMAX + 1];
} acc_t;

static int HEADRES;
static void record(acc_t *a, int beta, int sigma, uint64_t n0) {
    int cat = (n0 % 3 == 1) ? 1 : ((int)(n0 % 6) == HEADRES ? 2 : 0);
    a->hist[cat][beta][sigma]++;
    if (cat && sigma <= SMAX) {
        unsigned __int128 n = n0; int c[TMAX + 1], emax = 0, s = sigma;
        for (;;) {
            int b = 128 - __builtin_clzll((uint64_t)(n >> 64) ? (uint64_t)(n >> 64) : 1) ;
            if (!(uint64_t)(n >> 64)) b = 64 - __builtin_clzll((uint64_t)n);
            int e = s - b;                       /* parities survived past own bit length */
            if (e <= 0 || b > B) break;
            if (b >= 12) {
                if (e > TMAX + 1) e = TMAX + 1;
                for (int t = emax; t < e; t++) c[t] = 0;
                if (e > emax) emax = e;
                for (int t = 0; t < e; t++) c[t]++;
            }
            n = n + (n >> 1) + (n & 1); s--;
        }
        for (int t = 0; t < emax; t++) { a->S1[t] += c[t]; a->S2[t] += (double)c[t] * c[t]; }
    }
    if (sigma > a->rec[beta] || (sigma == a->rec[beta] && n0 < a->recarg[beta])) { a->rec[beta] = sigma; a->recarg[beta] = n0; }
}

static void dfs(int d, big x, tst s, uint64_t n0, int beta, acc_t *a) {
    /* x = value at time d for the start n0 < 2^d, whose first d parities passed */
    a->alive[d]++;
    if (d == B) {
        if (n0 == 0) return;
        for (int np = d; np <= SMAX; np++) {
            int e = x.w[0] & 1;
            if (tst_read(&s, e, np)) { record(a, beta, np, n0); return; }
            step(&x);
        }
        record(a, beta, SMAX + 1, n0);
        return;
    }
    for (int b = 0; b <= 1; b++) {
        big y = x; tst s2 = s; uint64_t m0 = n0; int be = beta;
        if (b) { if (MAP == 'X') big_xor(&y, &ADDD[d]); else big_add(&y, &ADDD[d]); m0 |= 1ull << d; be = d + 1; }
        int e = y.w[0] & 1;
        if (tst_read(&s2, e, d)) { if (m0 && be <= d) record(a, be, d, m0); continue; }
        step(&y);
        dfs(d + 1, y, s2, m0, be, a);
    }
}

typedef struct { int d; big x; tst s; uint64_t n0; int beta; } node;
static node *Q; static long NQ;
static void collect(int d, int D0, big x, tst s, uint64_t n0, int beta, acc_t *a) {
    if (d == D0) { Q[NQ].d = d; Q[NQ].x = x; Q[NQ].s = s; Q[NQ].n0 = n0; Q[NQ].beta = beta; NQ++; return; }
    a->alive[d]++;
    for (int b = 0; b <= 1; b++) {
        big y = x; tst s2 = s; uint64_t m0 = n0; int be = beta;
        if (b) { if (MAP == 'X') big_xor(&y, &ADDD[d]); else big_add(&y, &ADDD[d]); m0 |= 1ull << d; be = d + 1; }
        int e = y.w[0] & 1;
        if (tst_read(&s2, e, d)) { if (m0 && be <= d) record(a, be, d, m0); continue; }
        step(&y);
        collect(d + 1, D0, y, s2, m0, be, a);
    }
}

int main(int argc, char **argv) {
    MAP = argv[1][0]; ZTEST = (argv[2][0] == 'Z'); B = atoi(argv[3]);
    if (!ZTEST) { PLEN = strlen(argv[2]); PWORD = strtoul(argv[2], 0, 2); PMASK = (1u << PLEN) - 1; }
    if (MAP != 'M' || ZTEST || PLEN != 2 || (PWORD != 3 && PWORD != 0)) { fprintf(stderr, "orbit2: only M with 11 or 00\n"); return 1; }
    HEADRES = (PWORD == 3) ? 5 : 0;
    FILE *out = fopen(argv[4], "w");
    for (int d = 0; d <= BMAX; d++) {       /* ADDD[d]: 3^d for the integer maps; L^d(x^d) for the control */
        memset(&ADDD[d], 0, sizeof(big));
        if (MAP == 'X') { ADDD[d].w[d >> 6] = 1ull << (d & 63); for (int i = 0; i < d; i++) step(&ADDD[d]); }
        else { ADDD[d].w[0] = 1; for (int i = 0; i < d; i++) { big t; big_shl1(&t, &ADDD[d]); big_add(&ADDD[d], &t); } }
    }
    static acc_t tot; memset(&tot, 0, sizeof tot);
    int D0 = B < 16 ? B : 16;
    Q = malloc(sizeof(node) * (1l << 17)); NQ = 0;
    big x0; memset(&x0, 0, sizeof x0); tst s0; tst_init(&s0);
    collect(0, D0, x0, s0, 0, 0, &tot);
    #pragma omp parallel
    {
        acc_t *a = calloc(1, sizeof(acc_t));
        #pragma omp for schedule(dynamic, 8)
        for (long i = 0; i < NQ; i++) dfs(Q[i].d, Q[i].x, Q[i].s, Q[i].n0, Q[i].beta, a);
        #pragma omp critical
        {
            for (int d = 0; d <= BMAX + 1; d++) tot.alive[d] += a->alive[d];
            for (int t = 0; t <= TMAX; t++) { tot.S1[t] += a->S1[t]; tot.S2[t] += a->S2[t]; }
            for (int b = 0; b <= BMAX; b++) {
                for (int c = 0; c < 3; c++) for (int s = 0; s <= SMAX + 1; s++) tot.hist[c][b][s] += a->hist[c][b][s];
                if ((a->hist[0][b][a->rec[b]] + a->hist[1][b][a->rec[b]] + a->hist[2][b][a->rec[b]]) && (a->rec[b] > tot.rec[b] || (a->rec[b] == tot.rec[b] && (tot.recarg[b] == 0 || a->recarg[b] < tot.recarg[b])))) { tot.rec[b] = a->rec[b]; tot.recarg[b] = a->recarg[b]; }
            }
        }
        free(a);
    }
    fprintf(out, "# map %c test %s B %d SMAX %d\n", MAP, argv[2], B, SMAX);
    for (int d = 0; d <= B; d++) fprintf(out, "ALIVE %d %llu\n", d, (unsigned long long)tot.alive[d]);
    for (int b = 1; b <= B; b++) {
        fprintf(out, "REC %d %d %llu\n", b, tot.rec[b], (unsigned long long)tot.recarg[b]);
        for (int s = 0; s <= SMAX + 1; s++) if (tot.hist[0][b][s] + tot.hist[1][b][s] + tot.hist[2][b][s])
            fprintf(out, "H %d %d %llu %llu %llu\n", b, s, (unsigned long long)tot.hist[0][b][s], (unsigned long long)tot.hist[1][b][s], (unsigned long long)tot.hist[2][b][s]);
    }
    for (int t = 0; t <= TMAX; t++) if (tot.S1[t] > 0) fprintf(out, "S %d %.0f %.0f\n", t, tot.S1[t], tot.S2[t]);
    fclose(out);
    return 0;
}
