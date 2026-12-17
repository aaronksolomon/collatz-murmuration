/* ONEGA1/03 runs C and D: fate of entries (0, mC) at the base x^3+x+1, by the reduced model
 * of run A (flag in {0,2,5,2*}, parameter moved by F = 1 + sigma + sigma^2, one drop rule),
 * which run A checks against the transducer for every parameter.
 *
 * mode 1: capture before the next root loop, every entry of degree dmin..dmax.
 *   usage: capture 1 dmin dmax
 * mode 2: follow each entry through further root loops, up to LOOPS loops or level 60.
 *   usage: capture 2 dmin dmax LOOPS
 *
 * A pair is captured when it has made more than 4*q + 4 paired steps at one level without
 * loop or drop, q the least power of two above the level: the pairs (flag, parameter) at one
 * level number at most 4q, so one has repeated.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t u64;
static inline int deg(u64 a) { return 63 - __builtin_clzll(a); }
static inline u64 mulm(u64 a) { return a ^ (a << 1) ^ (a << 2); }
static inline u64 F(u64 a) { return a ^ (a >> 1) ^ (a >> 2); }
static inline int qof(int d) { int q = 1; while (q <= d) q <<= 1; return q; }

enum { RELEASED = 0, CAPTURED = 1 };

/* Runs from (flag 0, A) until the root loop is due (returns RELEASED, *A is the even root
 * parameter) or capture. Counts drops; *steps accumulates paired steps. */
static int run(u64 *Ap, int *drops, long *steps, int *hitroot) {
    u64 A = *Ap;
    int z = 0, s = 0, lim = 4 * qof(deg(A)) + 4;
    for (;;) {
        int a0 = A & 1, a1 = (A >> 1) & 1, a2 = (A >> 2) & 1;
        if (z == 0) {
            if (!a0) { *Ap = A; return RELEASED; }
            z = a1 ? 2 : 0;
        } else if (z == 5) {
            z = a0 ? (a1 ? 2 : 0) : (a1 ? 2 : 5);
        } else if (z == 2) {
            if (!a0) z = a1 ? 5 : 2;
            else if (!a1) z = 2;
            else if (!a2) {                 /* drop */
                A = mulm(A >> 3) ^ 1;
                z = 0; (*drops)++; (*steps)++;
                s = 0; lim = 4 * qof(deg(A)) + 4;
                continue;
            } else z = 9;
        } else {                            /* 2*: the parameter is odd here */
            z = a1 ? 2 : 0;
        }
        A = F(A);
        (*steps)++;
        if (z == 0) *hitroot = 1;
        if (++s > lim) { *Ap = A; return CAPTURED; }
    }
}

int main(int argc, char **argv) {
    int mode = atoi(argv[1]), dmin = atoi(argv[2]), dmax = atoi(argv[3]);
    if (mode == 1) {
        printf("# d entries captured native_captured  by_drops[0..7+]  by_capture_level_gap[0..7+] "
               " released_after_drop  max_drops  paired_steps\n");
        for (int d = dmin; d <= dmax; d++) {
            u64 lo = 1ULL << (d - 2), cap = 0, nat = 0, bydrop[8] = {0}, bygap[8] = {0}, reldrop = 0;
            long steps = 0; int maxdrops = 0;
            for (u64 C = lo; C < 2 * lo; C++) {
                u64 A = mulm(C), A0 = A;
                int drops = 0, hr = 0;
                int r = run(&A, &drops, &steps, &hr);
                if (drops > maxdrops) maxdrops = drops;
                if (r == CAPTURED) {
                    cap++;
                    nat += __builtin_popcountll(A0) & 1;
                    bydrop[drops > 7 ? 7 : drops]++;
                    int gap = d - deg(A);
                    bygap[gap > 7 ? 7 : gap]++;
                } else if (drops) reldrop++;
            }
            printf("%d %llu %llu %llu  ", d, (unsigned long long)lo, (unsigned long long)cap, (unsigned long long)nat);
            for (int i = 0; i < 8; i++) printf("%llu ", (unsigned long long)bydrop[i]);
            printf(" ");
            for (int i = 0; i < 8; i++) printf("%llu ", (unsigned long long)bygap[i]);
            printf(" %llu %d %ld\n", (unsigned long long)reldrop, maxdrops, steps);
            fflush(stdout);
        }
    } else {
        int LOOPS = atoi(argv[4]);
        printf("# d entries | captured after exactly j further loops, j = 0..%d | still running after %d loops or at level 60 |"
               " total loops, total drops | captured by level of capture 0..60\n", LOOPS, LOOPS);
        for (int d = dmin; d <= dmax; d++) {
            u64 lo = 1ULL << (d - 2);
            u64 *byloop = calloc(LOOPS + 1, sizeof(u64)), bylevel[64] = {0}, open = 0, tl = 0, td = 0;
            long steps = 0;
            for (u64 C = lo | 1; C < 2 * lo; C += 2) {      /* odd C only: an even C is the loop image of a shorter entry */
                u64 A = mulm(C);
                int loops = 0;
                for (;;) {
                    int drops = 0, hr = 0;
                    int r = run(&A, &drops, &steps, &hr);
                    td += drops;
                    if (r == CAPTURED) { byloop[loops]++; bylevel[deg(A)]++; break; }
                    if (loops == LOOPS || deg(A) >= 60) { open++; break; }
                    A = mulm(A >> 1);                        /* the root loop */
                    loops++; tl++;
                }
            }
            printf("%d %llu |", d, (unsigned long long)(lo / 2 ? lo / 2 : 1));
            for (int j = 0; j <= LOOPS; j++) printf(" %llu", (unsigned long long)byloop[j]);
            printf(" | %llu | %llu %llu |", (unsigned long long)open, (unsigned long long)tl, (unsigned long long)td);
            for (int l = 0; l <= 60; l++) printf(" %llu", (unsigned long long)bylevel[l]);
            printf("\n");
            fflush(stdout);
            free(byloop);
        }
    }
    return 0;
}
