/* VR01 CRANE1 -- positive cycles of the shortcut maps of qx + r, r = +1 or -1, by rows.
 * Written from the steward's open-ideas entry of 2026-12-18 section 1 and ledger C5 only.
 * T(x) = x/2 for even x, (qx + r)/2 for odd x.  A parity word W of length n with u odd
 * steps gives T^n(x) = (q^u x + rho_W)/2^n, with rho built step by step:
 * odd step i (0-based): rho <- q*rho + r*2^i.  A cycle with word W is x = rho_W / D,
 * D = 2^n - q^u, which must be a positive integer.  Every word of every length 1..NMAX
 * is enumerated; for each integer solution x > 0 the orbit is simulated to confirm the
 * parity word and that n is its least period, and the cycle is reported once, by its
 * least element, as "Y q r n u D xmin" (one line per primitive necklace).
 *
 *   cyc Q R NMAX
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef __int128 i128;

static int Q, Rr, N;
static i128 pw2[130], pwq[130];

static void report(int n, int u, i128 D, i128 x, uint64_t word) {
    /* simulate, check parity word and least period, find least element; report only
       if this word starts at the least element (one report per necklace) */
    i128 y = x, mn = x;
    for (int i = 0; i < n; i++) {
        int odd = (int)(y & 1);
        if (odd != (int)((word >> i) & 1)) {
            fprintf(stderr, "parity mismatch q=%d r=%d n=%d\n", Q, Rr, n);
            exit(5);
        }
        y = odd ? (Q * y + Rr) / 2 : y / 2;
        if (y < mn) mn = y;
        if (i < n - 1 && y == x) return; /* not primitive: counted on a shorter row */
    }
    if (y != x) {
        fprintf(stderr, "not a cycle q=%d r=%d n=%d\n", Q, Rr, n);
        exit(6);
    }
    if (mn != x) return;
    if (x > (i128)INT64_MAX) {
        fprintf(stderr, "x out of print range\n");
        exit(7);
    }
    printf("Y %d %d %d %d %lld %lld\n", Q, Rr, n, u, (long long)D, (long long)x);
}

static void dfs(int n, int i, int u, i128 rho, uint64_t word) {
    if (i == n) {
        i128 D = pw2[n] - pwq[u];
        if (D == 0) return;
        if ((D > 0) != (rho > 0)) return;
        if (rho % D) return;
        report(n, u, D, rho / D, word);
        return;
    }
    dfs(n, i + 1, u, rho, word);                                         /* even step */
    dfs(n, i + 1, u + 1, rho * Q + Rr * pw2[i], word | (1ULL << i));     /* odd step */
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    Q = atoi(argv[1]);
    Rr = atoi(argv[2]);
    N = atoi(argv[3]);
    pw2[0] = pwq[0] = 1;
    if (N > 60) return 2;
    for (int i = 1; i <= N + 1; i++) {
        pw2[i] = pw2[i - 1] * 2;
        pwq[i] = pwq[i - 1] * Q;
        if (pwq[i] * pw2[N] > ((i128)1 << 120) || pwq[i] < 0) {
            fprintf(stderr, "range\n");
            return 2;
        }
    }
    for (int n = 1; n <= N; n++) dfs(n, 0, 0, 0, 0);
    return 0;
}
