/* BI01 COPPER1/09 run 4: least K with a seed G = sum_{i<K} x^i W_i(x^K), W_i = g + X^16 R_i,
   whose maximum over all 32K rows is below 16K (control, y = 1+x).
   Part 1: K=2, all unordered pairs of lifts (no symmetry assumed), exhaustive, 7 low seeds.
   Part 2: K=4, two symmetric pairs (R,R^g), exhaustive, 7 low seeds; full check, all 24 orders.
   Part 3: K=8,16,32, symmetric pairs, annealing on the critical sums; full check, 200 orders. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define N 65536
static const uint32_t reps[7] = {0x235, 0x435, 0x465, 0x735, 0x135f, 0x193f, 0x1abb};
static uint8_t w[32][N], A[16][N];
static uint64_t rs;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void table(uint32_t g){
  for (uint32_t R = 0; R < N; R++){ uint32_t x = g | (R << 16);
    for (int t = 0; t < 32; t++){ w[t][R] = __builtin_popcount(x); x ^= x << 1; }
    for (int t = 0; t < 16; t++) A[t][R] = w[t][R] + w[t + 16][R]; }
}
/* exact maximum over all 32K rows for the words lift[0..K-1] in this order */
static long fullmax(uint32_t g, const uint32_t *lift, long K, long *tmax){
  long q = 32 * K, W = (q + 63) / 64, best = -1;
  uint64_t P[64] = {0}, Q[64];
  for (long i = 0; i < K; i++){ uint32_t x = g | (lift[i] << 16);
    for (int b = 0; b < 32; b++) if ((x >> b) & 1){ long pos = i + K * b; P[pos >> 6] |= 1ULL << (pos & 63); } }
  for (long t = 0; t < q; t++){
    long wt = 0; for (long k = 0; k < W; k++) wt += __builtin_popcountll(P[k]);
    if (wt > best){ best = wt; *tmax = t; }
    Q[0] = P[0] ^ (P[0] << 1);
    for (long k = 1; k < W; k++) Q[k] = P[k] ^ ((P[k] << 1) | (P[k - 1] >> 63));
    memcpy(P, Q, W * 8);
  }
  uint64_t chk[64] = {0};                       /* period check: back at the seed */
  for (long i = 0; i < K; i++){ uint32_t x = g | (lift[i] << 16);
    for (int b = 0; b < 32; b++) if ((x >> b) & 1){ long pos = i + K * b; chk[pos >> 6] |= 1ULL << (pos & 63); } }
  if (memcmp(chk, P, W * 8)){ printf("PERIOD CHECK FAILED\n"); exit(1); }
  return best;
}
static void shuffle(uint32_t *a, long n){ for (long i = n - 1; i > 0; i--){ long j = rnd() % (i + 1); uint32_t t = a[i]; a[i] = a[j]; a[j] = t; } }
int main(void){
  for (int gi = 0; gi < 7; gi++){
    uint32_t g = reps[gi]; table(g);
    /* Part 1 */
    long long found1 = 0; long first1a = -1, first1b = -1; long least1 = 99;
    #pragma omp parallel for schedule(dynamic, 64) reduction(+:found1) num_threads(2)
    for (long R1 = 0; R1 < N; R1++){
      long loc = 99;
      for (long R2 = R1; R2 < N; R2++){
        int m = 0, t;
        for (t = 0; t < 32; t++){ int s = w[t][R1] + w[t][R2]; if (s >= 32 && loc <= s) break; if (s > m) m = s; }
        if (t == 32){ if (m < loc) loc = m; if (m < 32){ found1++;
          #pragma omp critical
          { if (first1a < 0 || R1 < first1a){ first1a = R1; first1b = R2; } } } }
      }
      #pragma omp critical
      { if (loc < least1) least1 = loc; }
    }
    printf("g=%x | K=2, all pairs: witnesses %lld (first %lx,%lx) | least critical maximum %ld (need < 32)\n", g, found1, first1a, first1b, least1);
    /* Part 2 */
    long long found2 = 0; long least2 = 999; long keep[50][2]; int nk = 0;
    #pragma omp parallel for schedule(dynamic, 64) reduction(+:found2) num_threads(2)
    for (long R1 = 0; R1 < N; R1++){
      long loc = 999;
      for (long R2 = R1; R2 < N; R2++){
        int m = 0, t;
        for (t = 0; t < 16; t++){ int s = A[t][R1] + A[t][R2]; if (s >= 64 && loc <= s) break; if (s > m) m = s; }
        if (t == 16){ if (m < loc) loc = m; if (m < 64){ found2++;
          #pragma omp critical
          { if (nk < 50){ keep[nk][0] = R1; keep[nk][1] = R2; nk++; } } } }
      }
      #pragma omp critical
      { if (loc < least2) least2 = loc; }
    }
    printf("g=%x | K=4, two symmetric pairs: critical witnesses %lld | least critical maximum %ld (need < 64)\n", g, found2, least2);
    long bestfull = 9999, bt = 0; uint32_t bl[4] = {0};
    for (int i = 0; i < nk; i++){
      uint32_t base[4] = { keep[i][0], keep[i][0] ^ g, keep[i][1], keep[i][1] ^ g };
      int p[4];
      for (p[0] = 0; p[0] < 4; p[0]++) for (p[1] = 0; p[1] < 4; p[1]++) for (p[2] = 0; p[2] < 4; p[2]++) for (p[3] = 0; p[3] < 4; p[3]++){
        if (p[0]==p[1]||p[0]==p[2]||p[0]==p[3]||p[1]==p[2]||p[1]==p[3]||p[2]==p[3]) continue;
        uint32_t l[4] = { base[p[0]], base[p[1]], base[p[2]], base[p[3]] }; long tm;
        long f = fullmax(g, l, 4, &tm);
        if (f < bestfull){ bestfull = f; bt = tm; memcpy(bl, l, sizeof l); }
      }
    }
    if (nk) printf("g=%x | K=4 full check on %d kept: least full maximum %ld (need < 64) at t=%ld, lifts %x %x %x %x\n", g, nk, bestfull, bt, bl[0], bl[1], bl[2], bl[3]);
    fflush(stdout);
  }
  /* Part 3 */
  for (int gi = 0; gi < 7; gi++){
    uint32_t g = reps[gi]; table(g);
    for (long K = 8; K <= 32; K *= 2){
      long np = K / 2, target = 16 * K - 1, bestobj = 1L << 40, bestmax = 1L << 40; uint32_t bestset[16] = {0};
      rs = 20261228ULL * 31 + g + K;
      for (int restart = 0; restart < 8 && bestmax > target; restart++){
        uint32_t cur[16]; long S[16] = {0};
        for (long j = 0; j < np; j++){ cur[j] = rnd() & 0xffff; for (int t = 0; t < 16; t++) S[t] += A[t][cur[j]]; }
        long obj = 0; for (int t = 0; t < 16; t++){ long e = S[t] - target; if (e > 0) obj += e * e; }
        double T = 4.0;
        for (long it = 0; it < 3000000 && obj > 0; it++, T *= 0.999998){
          long j = rnd() % np; uint32_t old = cur[j], nw = (rnd() & 3) ? old ^ (1u << (rnd() & 15)) : (uint32_t)(rnd() & 0xffff);
          if ((rnd() & 7) == 0) nw ^= 1u << (rnd() & 15);
          long S2[16], o2 = 0, mx = 0;
          for (int t = 0; t < 16; t++){ S2[t] = S[t] - A[t][old] + A[t][nw]; long e = S2[t] - target; if (e > 0) o2 += e * e; if (S2[t] > mx) mx = S2[t]; }
          double u = (rnd() >> 11) * (1.0 / 9007199254740992.0);
          if (o2 <= obj || u < __builtin_exp((obj - o2) / T)){ cur[j] = nw; memcpy(S, S2, sizeof S); obj = o2;
            if (mx < bestmax){ bestmax = mx; memcpy(bestset, cur, sizeof cur); } }
        }
        if (obj < bestobj) bestobj = obj;
      }
      printf("g=%x | K=%ld annealing: least critical maximum reached %ld (need <= %ld)", g, K, bestmax, target);
      if (bestmax <= target){
        uint32_t l[32]; long bestfull = 1L << 40, bt = 0; uint32_t bl[32];
        for (long j = 0; j < np; j++){ l[2 * j] = bestset[j]; l[2 * j + 1] = bestset[j] ^ g; }
        for (int o = 0; o < 200; o++){ long tm; long f = fullmax(g, l, K, &tm); if (f < bestfull){ bestfull = f; bt = tm; memcpy(bl, l, sizeof l); } shuffle(l, K); }
        printf(" | full maximum, best of 200 orders: %ld (need < %ld) at t=%ld | lifts", bestfull, 16 * K, bt);
        for (long i = 0; i < K; i++) printf(" %x", bl[i]);
      }
      printf("\n"); fflush(stdout);
    }
  }
  return 0;
}
