/* TIBER1/01 runs 2 and 5: cycles of T_m, m = x^2+x+1 over F_2, by least element.
 *   census B CAP WALL   follow every odd f of degree <= B
 *   long   F NSTEPS WALL follow the single start F (coefficient mask)
 * Accelerated map on odd polynomials: g -> (m g + 1) / x^v, v = v_x(m g + 1). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXW (1 << 16)
#define NLAND 3

static uint64_t bufa[MAXW + 2], bufb[MAXW + 2], saved[MAXW + 2];
static const long land_deg[NLAND] = {1L << 12, 1L << 14, 1L << 15};

enum { DESCEND = 1, CYCLE = 2, PREPERIODIC = 3, CAP = 4, OVERFLOW = 5, TIMEOUT = 6 };

typedef struct {
    int outcome, maxv;
    uint64_t steps, u, n, nleast, minleast;
    long maxdeg, deg, minlate;
    uint64_t land_step[NLAND];
    uint64_t *land_state[NLAND];
    long land_len[NLAND];
} result_t;

static time_t t0;
static double wall;

static long degree(const uint64_t *g, long len) {
    return (len - 1) * 64 + 63 - __builtin_clzll(g[len - 1]);
}

static int accel(const uint64_t *g, long *len, uint64_t *out) {
    long L = *len;
    uint64_t prev = 0;
    for (long i = 0; i < L; i++) {
        uint64_t w = g[i];
        out[i] = w ^ (w << 1) ^ (prev >> 63) ^ (w << 2) ^ (prev >> 62);
        prev = w;
    }
    out[L] = (prev >> 63) ^ (prev >> 62);
    out[0] ^= 1;
    long hl = L + 1;
    while (hl > 0 && out[hl - 1] == 0) hl--;
    long zw = 0;
    while (out[zw] == 0) zw++;
    int zb = __builtin_ctzll(out[zw]);
    long nl = hl - zw;
    if (zb == 0) {
        memmove(out, out + zw, (size_t)nl * 8);
    } else {
        for (long i = 0; i < nl; i++) {
            uint64_t lo = out[zw + i] >> zb;
            uint64_t hi = (zw + i + 1 < hl) ? out[zw + i + 1] << (64 - zb) : 0;
            out[i] = lo | hi;
        }
    }
    while (nl > 0 && out[nl - 1] == 0) nl--;
    *len = nl;
    return (int)(zw * 64 + zb);
}

static result_t follow(uint64_t f, uint64_t cap, int landmarks, int verbose) {
    result_t r;
    memset(&r, 0, sizeof r);
    uint64_t *cur = bufa, *nxt = bufb;
    cur[0] = f;
    long len = 1;
    long d0 = degree(cur, len), deg = d0;
    r.maxdeg = d0;
    r.minlate = -1;
    r.nleast = 1;
    r.minleast = f;
    saved[0] = f;
    long savedlen = 1;
    uint64_t power = 1, lam = 0;
    int nextland = 0;
    while (r.steps < cap) {
        if ((r.steps & 0xffff) == 0 && difftime(time(NULL), t0) > wall) { r.outcome = TIMEOUT; r.deg = deg; return r; }
        if (len + 2 > MAXW) { r.outcome = OVERFLOW; r.deg = deg; return r; }
        int v = accel(cur, &len, nxt);
        uint64_t *tmp = cur; cur = nxt; nxt = tmp;
        r.steps++; r.u++; r.n += (uint64_t)v;
        if (v > r.maxv) r.maxv = v;
        deg += 2 - v;
        if (deg + v - 1 > r.maxdeg) r.maxdeg = deg + v - 1;
        if (r.steps > 100 && (r.minlate < 0 || deg < r.minlate)) r.minlate = deg;
        if (deg < d0) { r.outcome = DESCEND; r.deg = deg; return r; }
        if (deg == d0) {
            if (cur[0] == f) { r.outcome = CYCLE; r.deg = deg; return r; }
            r.nleast++;
            if (cur[0] < r.minleast) r.minleast = cur[0];
        }
        lam++;
        if (len == savedlen && memcmp(cur, saved, (size_t)len * 8) == 0) { r.outcome = PREPERIODIC; r.deg = deg; return r; }
        if (lam == power) {
            memcpy(saved, cur, (size_t)len * 8);
            savedlen = len;
            power <<= 1;
            lam = 0;
        }
        if (landmarks && nextland < NLAND && deg >= land_deg[nextland]) {
            r.land_step[nextland] = r.steps;
            r.land_len[nextland] = len;
            r.land_state[nextland] = malloc((size_t)len * 8);
            memcpy(r.land_state[nextland], cur, (size_t)len * 8);
            nextland++;
            if (nextland == NLAND) { r.outcome = CAP; r.deg = deg; return r; }
        }
        if (verbose && (r.steps & (r.steps - 1)) == 0) {
            printf("c=%llu n=%llu degree=%ld maxv=%d minlate=%ld\n", (unsigned long long)r.steps,
                   (unsigned long long)r.n, deg, r.maxv, r.minlate);
            fflush(stdout);
        }
    }
    r.outcome = CAP; r.deg = deg;
    return r;
}

typedef struct { uint64_t *state; long len; uint64_t first; } cls_t;
static cls_t classes[NLAND][4096];
static int nclasses[NLAND];

static int classify(int a, uint64_t *state, long len, uint64_t start) {
    for (int i = 0; i < nclasses[a]; i++)
        if (classes[a][i].len == len && memcmp(classes[a][i].state, state, (size_t)len * 8) == 0) return i;
    classes[a][nclasses[a]].state = state;
    classes[a][nclasses[a]].len = len;
    classes[a][nclasses[a]].first = start;
    return nclasses[a]++;
}

int main(int argc, char **argv) {
    t0 = time(NULL);
    if (argc == 5 && strcmp(argv[1], "long") == 0) {
        uint64_t f = strtoull(argv[2], NULL, 0);
        uint64_t nsteps = strtoull(argv[3], NULL, 0);
        wall = atof(argv[4]);
        result_t r = follow(f, nsteps, 0, 1);
        printf("END start=0x%llx outcome=%d (1 descend, 2 cycle, 3 repeat, 4 cap, 5 overflow, 6 timeout) c=%llu n=%llu degree=%ld maxdeg=%ld maxv=%d minlate=%ld elapsed=%.0fs\n",
               (unsigned long long)f, r.outcome, (unsigned long long)r.u, (unsigned long long)r.n, r.deg,
               r.maxdeg, r.maxv, r.minlate, difftime(time(NULL), t0));
        return 0;
    }
    if (argc != 5 || strcmp(argv[1], "census") != 0) return 2;
    int B = atoi(argv[2]);
    uint64_t cap = strtoull(argv[3], NULL, 0);
    wall = atof(argv[4]);
    uint64_t nstarts = 1ULL << B, counts[7] = {0}, nlong = 0;
    for (uint64_t i = 0; i < nstarts; i++) {
        uint64_t f = 2 * i + 1;
        result_t r = follow(f, cap, 1, 0);
        counts[r.outcome]++;
        if (r.outcome == CYCLE && r.minleast == f) {
            printf("CYCLE least=0x%llx d=%ld u=%llu n=%llu v2u=%d N=%llu maxdeg=%ld\n", (unsigned long long)f,
                   degree(&f, 1), (unsigned long long)r.u, (unsigned long long)r.n, __builtin_ctzll(r.u),
                   (unsigned long long)r.nleast, r.maxdeg);
        } else if (r.outcome >= CAP) {
            nlong++;
            printf("LONG start=0x%llx d=%ld outcome=%d steps=%llu degree=%ld", (unsigned long long)f,
                   degree(&f, 1), r.outcome, (unsigned long long)r.steps, r.deg);
            for (int a = 0; a < NLAND; a++) {
                if (r.land_state[a]) {
                    int c = classify(a, r.land_state[a], r.land_len[a], f);
                    printf(" L%d:class=0x%llx@c=%llu", a, (unsigned long long)classes[a][c].first,
                           (unsigned long long)r.land_step[a]);
                } else {
                    printf(" L%d:none", a);
                }
            }
            printf("\n");
        }
        if (r.outcome == TIMEOUT) break;
    }
    printf("SUMMARY B=%d starts=%llu descend=%llu cycle_starts=%llu preperiodic=%llu long=%llu (cap=%llu overflow=%llu timeout=%llu) classes_at_landmarks=%d,%d,%d elapsed=%.0fs\n",
           B, (unsigned long long)nstarts, (unsigned long long)counts[DESCEND], (unsigned long long)counts[CYCLE],
           (unsigned long long)counts[PREPERIODIC], (unsigned long long)nlong, (unsigned long long)counts[CAP],
           (unsigned long long)counts[OVERFLOW], (unsigned long long)counts[TIMEOUT], nclasses[0], nclasses[1],
           nclasses[2], difftime(time(NULL), t0));
    return 0;
}
