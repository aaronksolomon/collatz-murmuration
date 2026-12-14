/* TIBER1/01 run 2: census of cycles of T_m, m = x^2+x+1 over F_2, by least element.
 * Usage: ./least B WALL_SECONDS
 * Follows every odd polynomial f of degree <= B until it descends below its own degree,
 * returns to itself, is shown preperiodic (Brent), or hits the step cap of the pass. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXW (1 << 16)

static uint64_t bufa[MAXW + 2], bufb[MAXW + 2], saved[MAXW + 2];

enum { DESCEND = 1, CYCLE = 2, PREPERIODIC = 3, CAP = 4, OVERFLOW = 5 };

typedef struct {
    int outcome;
    uint64_t steps, u, n, nleast, minleast;
    long maxdeg, deg;
} result_t;

static long degree(const uint64_t *g, long len) {
    return (len - 1) * 64 + 63 - __builtin_clzll(g[len - 1]);
}

/* g odd, length *len words; writes (m g + 1) / x^v into out, returns v. */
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

static result_t follow(uint64_t f, uint64_t cap) {
    result_t r;
    memset(&r, 0, sizeof r);
    uint64_t *cur = bufa, *nxt = bufb;
    cur[0] = f;
    long len = 1;
    long d0 = degree(cur, len), deg = d0;
    r.maxdeg = d0;
    r.nleast = 1;
    r.minleast = f;
    saved[0] = f;
    long savedlen = 1;
    uint64_t power = 1, lam = 0;
    while (r.steps < cap) {
        if (len + 2 > MAXW) { r.outcome = OVERFLOW; r.deg = deg; return r; }
        int v = accel(cur, &len, nxt);
        uint64_t *tmp = cur; cur = nxt; nxt = tmp;
        r.steps++; r.u++; r.n += (uint64_t)v;
        deg += 2 - v;
        if (deg + v - 1 > r.maxdeg) r.maxdeg = deg + v - 1; /* degree right after the odd step */
        if (deg < d0) { r.outcome = DESCEND; r.deg = deg; return r; }
        if (deg == d0) {
            if (cur[0] == f) { r.outcome = CYCLE; r.deg = deg; return r; }
            r.nleast++;
            if (cur[0] < r.minleast) r.minleast = cur[0];
        }
        lam++;
        if (len == savedlen && memcmp(cur, saved, (size_t)len * 8) == 0) {
            r.outcome = PREPERIODIC; r.deg = deg; return r;
        }
        if (lam == power) {
            memcpy(saved, cur, (size_t)len * 8);
            savedlen = len;
            power <<= 1;
            lam = 0;
        }
    }
    r.outcome = CAP; r.deg = deg;
    return r;
}

int main(int argc, char **argv) {
    int B = atoi(argv[1]);
    double wall = atof(argv[2]);
    time_t t0 = time(NULL);
    uint64_t nstarts = 1ULL << B;
    unsigned char *state = calloc(nstarts, 1); /* 0 = unresolved */
    uint64_t counts[6] = {0};
    uint64_t caps[] = {1000000ULL, 10000000ULL, 100000000ULL, 1000000000ULL, 10000000000ULL};
    int timeout = 0;
    for (int pass = 0; pass < 5 && !timeout; pass++) {
        uint64_t pending = 0;
        for (uint64_t i = 0; i < nstarts; i++) {
            if (state[i]) continue;
            if (difftime(time(NULL), t0) > wall) { timeout = 1; break; }
            uint64_t f = 2 * i + 1;
            result_t r = follow(f, caps[pass]);
            if (r.outcome == CAP || r.outcome == OVERFLOW) { pending++; continue; }
            state[i] = (unsigned char)r.outcome;
            counts[r.outcome]++;
            if (r.outcome == CYCLE && r.minleast == f) {
                int k = __builtin_ctzll(r.u);
                printf("CYCLE least=0x%llx d=%ld u=%llu n=%llu v2u=%d N=%llu maxdeg=%ld\n",
                       (unsigned long long)f, degree(&f, 1), (unsigned long long)r.u,
                       (unsigned long long)r.n, k, (unsigned long long)r.nleast, r.maxdeg);
            }
        }
        printf("PASS cap=%llu pending=%llu elapsed=%.0fs\n", (unsigned long long)caps[pass],
               (unsigned long long)pending, difftime(time(NULL), t0));
        fflush(stdout);
        if (pending == 0) break;
    }
    for (uint64_t i = 0; i < nstarts; i++) {
        if (state[i]) continue;
        uint64_t f = 2 * i + 1;
        result_t r = follow(f, 1000000ULL);
        printf("UNRESOLVED start=0x%llx d=%ld deg_after_1e6=%ld maxdeg_1e6=%ld\n",
               (unsigned long long)f, degree(&f, 1), r.deg, r.maxdeg);
    }
    printf("SUMMARY B=%d starts=%llu descend=%llu cycle_starts=%llu preperiodic=%llu timeout=%d elapsed=%.0fs\n",
           B, (unsigned long long)nstarts, (unsigned long long)counts[DESCEND],
           (unsigned long long)counts[CYCLE], (unsigned long long)counts[PREPERIODIC], timeout,
           difftime(time(NULL), t0));
    return 0;
}
