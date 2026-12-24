/* CLOVER1, VR01, run 7. Peer check of CRANE1 (local rule 1): the largest 2-adic valuation of
   3^a +- 3^b +- 3^c +- 1, a > b > c >= 1, a <= CAP (8 C(CAP,3) tests; GABBRO1/01 A3, CRANE1/01 item 7).
   Written from GABBRO1/01 A3's statement only. Arithmetic modulo 2^64 (valuations below 64 are exact;
   a residue 0 is flagged). Usage: peer_crane CAP  -> prints, for each checkpoint cap in
   {20,30,40,60,...,CAP}: max v2, number of tests attaining it, and the first witness. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

int main(int argc, char **argv) {
    int CAP = atoi(argv[1]);
    uint64_t *P = malloc(sizeof(uint64_t) * (CAP + 1));
    P[0] = 1; for (int e = 1; e <= CAP; e++) P[e] = P[e - 1] * 3u;
    int best = -1; long ties = 0, zeros = 0; int wa = 0, wb = 0, wc = 0, ws = 0;
    int checkpoints[] = {20, 30, 40, 60, 128, 256, 512, 1024, 2048, 4096, 1 << 30};
    int ci = 0;
    for (int a = 3; a <= CAP; a++) {
        for (int b = 2; b < a; b++) {
            for (int sb = 0; sb < 2; sb++) {
                uint64_t X = sb ? P[a] - P[b] : P[a] + P[b];
                for (int c = 1; c < b; c++) {
                    uint64_t Zs[4] = {X + P[c] + 1, X + P[c] - 1, X - P[c] + 1, X - P[c] - 1};
                    for (int q = 0; q < 4; q++) {
                        uint64_t Z = Zs[q];
                        if (!Z) { zeros++; continue; }
                        int v = __builtin_ctzll(Z);
                        if (v > best) { best = v; ties = 1; wa = a; wb = b; wc = c; ws = sb * 4 + q; }
                        else if (v == best) ties++;
                    }
                }
            }
        }
        while (checkpoints[ci] <= CAP && a == checkpoints[ci]) {
            const char *s1 = (ws >> 2) ? "-" : "+", *s2 = ((ws & 3) >> 1) ? "-" : "+", *s3 = (ws & 1) ? "-" : "+";
            printf("cap=%d tests=%ld max_v2=%d ties=%ld first=3^%d %s 3^%d %s 3^%d %s 1 zero_residues=%ld\n",
                   a, 8L * a * (a - 1) * (a - 2) / 6, best, ties, wa, s1, wb, s2, wc, s3, zeros);
            fflush(stdout); ci++;
        }
    }
    return 0;
}
