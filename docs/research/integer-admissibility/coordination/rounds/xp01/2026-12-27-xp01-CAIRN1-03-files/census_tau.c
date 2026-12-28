/* CAIRN1 XP01 wave 2, run W1: census of T_+ and T_- on Z[tau], tau^2 = tau - 2.
   z = a + b tau; tau | z iff a even; z/tau = (a/2 + b) - (a/2) tau; mu = -1 - tau;
   mu z = (-a + 2b) - (a + 2b) tau; T_s(z) = z/tau (a even), (s mu z + 1)/tau (a odd).
   usage: census_tau SIGN(+1|-1) RMAX SECONDS                                          */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef __int128 i128;
#define AM 4400
#define BM 2400
#define SMAX 10000000LL
#define UNRES 2000000000
#define LIM ((i128)1 << 118)
static int32_t *lab;
static int S;

static long long nrm_small(long long a, long long b) { return a * a + a * b + 2 * b * b; }
static long double nrm_ld(i128 a, i128 b) {
    long double x = (long double)a, y = (long double)b;
    return x * x + x * y + 2 * y * y;
}
static long idx_of(i128 a, i128 b) { /* -1 if not stored */
    if (a > AM || a < -AM || b > BM || b < -BM) return -1;
    long long aa = (long long)a, bb = (long long)b;
    if (nrm_small(aa, bb) > SMAX) return -1;
    return (aa + AM) * (2L * BM + 1) + (bb + BM);
}
static int step(i128 *a, i128 *b, int *odd) {
    i128 x = *a, y = *b;
    if (x % 2 != 0) {
        i128 na = S * (-x + 2 * y) + 1, nb = -S * (x + 2 * y);
        x = na; y = nb; *odd = 1;
    } else *odd = 0;
    i128 h = x / 2;
    *a = h + y; *b = -h;
    return (*a > LIM || *a < -LIM || *b > LIM || *b < -LIM);
}
typedef struct { long long a, b, n; } St;
static int cmpst(const void *p, const void *q) {
    const St *u = p, *v = q;
    if (u->n != v->n) return u->n < v->n ? -1 : 1;
    if (u->a != v->a) return u->a < v->a ? -1 : 1;
    return u->b < v->b ? -1 : (u->b > v->b);
}
int main(int argc, char **argv) {
    S = atoi(argv[1]); long long R = atoll(argv[2]); double tmax = atof(argv[3]);
    size_t tot = (size_t)(2 * AM + 1) * (2 * BM + 1);
    lab = calloc(tot, sizeof(int32_t));
    /* starts */
    size_t ns = 0, cap = 4000000; St *st = malloc(sizeof(St) * cap);
    for (long long b = -BM; b <= BM; b++)
        for (long long a = -AM; a <= AM; a++) {
            long long n = nrm_small(a, b);
            if (n >= 1 && n <= R) { st[ns].a = a; st[ns].b = b; st[ns].n = n; ns++; }
        }
    qsort(st, ns, sizeof(St), cmpst);
    long *path = malloc(sizeof(long) * 1100000);
    int ncyc = 0; long unres = 0, reached_norm = 0; long *cyc_starts = calloc(100000, sizeof(long));
    clock_t t0 = clock();
    for (size_t s = 0; s < ns; s++) {
        if ((s & 1023) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC > tmax) {
            printf("TIME LIMIT: starts processed %zu of %zu, complete through norm %lld\n", s, ns, st[s].n - 1);
            break;
        }
        reached_norm = st[s].n;
        long i0 = idx_of(st[s].a, st[s].b);
        if (lab[i0] > 0) { if (lab[i0] != UNRES) cyc_starts[lab[i0]]++; continue; }
        int32_t wid = -(int32_t)(s + 1);
        i128 a = st[s].a, b = st[s].b; long np = 0; int fate = 0, odd;
        lab[i0] = wid; path[np++] = i0;
        for (long t = 0; t < 1000000; t++) {
            if (step(&a, &b, &odd)) { fate = UNRES; break; }
            long ix = idx_of(a, b);
            if (ix < 0) continue;
            if (lab[ix] == wid) {
                /* new cycle through (a,b) */
                i128 ca = a, cb = b, ma = a, mb = b; long double mn = nrm_ld(a, b), mx = mn;
                long len = 0, u = 0;
                do {
                    step(&ca, &cb, &odd); len++; u += odd;
                    long double nn = nrm_ld(ca, cb);
                    if (nn < mn) { mn = nn; ma = ca; mb = cb; }
                    if (nn > mx) mx = nn;
                } while (ca != a || cb != b);
                fate = ++ncyc;
                printf("cycle %d sign %+d length %ld odd %ld balanced %d least %lld%+lldtau norm %lld maxnorm_bits %.1f first_start %lld%+lldtau\n",
                       fate, S, len, u, len == 2 * u, (long long)ma, (long long)mb, nrm_small((long long)ma, (long long)mb),
                       (double)log2l(mx), st[s].a, st[s].b);
                break;
            }
            if (lab[ix] > 0) { fate = lab[ix]; break; }
            if (lab[ix] < 0) { fate = UNRES; break; } /* cannot happen: other walks are finished */
            lab[ix] = wid; path[np++] = ix;
            if (np >= 1100000) { fate = UNRES; break; }
        }
        if (fate == 0) fate = UNRES;
        if (fate == UNRES) unres++; else cyc_starts[fate]++;
        for (long k = 0; k < np; k++) lab[path[k]] = fate;
    }
    printf("sign %+d: starts %zu, cycles %d, unresolved walks %ld, last start norm %ld, cpu %.1f s\n", S, ns, ncyc, unres,
           reached_norm, (double)(clock() - t0) / CLOCKS_PER_SEC);
    for (int c = 1; c <= ncyc; c++) printf("starts_reaching cycle %d: %ld\n", c, cyc_starts[c]);
    return 0;
}
