/* BI01 COPPER1/10 run 2: as run 1, pushed further (control, y = 1+x).
   Words of length 64 with common low 16 coefficients g = 0x135f; seed G = sum_{i<K} x^i W_i(x^K), length q = 64K.
   Start: the eight words of the length-256 seed (COPPER1/09 run 5), each used K/8 times, high 32 coefficients random.
   Annealing on the 48 free coefficients of every word, objective: all 64 critical sums (rows t = uK) at most a target;
   the target starts at 31.5K - 1 (peak fraction below 63/128) and is lowered after each success.
   Then the exact maximum over ALL 64K rows, best of 300 orders of the words, with a period check.
   Changes from run 1: K = 32, 64, 128; up to 3000 rounds of 2,000,000 moves; stop after 6 consecutive failed rounds
   (a failed round keeps the last successful state and reheats); generator state 20261229*137+K.
   Usage: ./run2  (no arguments) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static const uint32_t base[8] = {0x8, 0x1357, 0x24e, 0x1111, 0x99e1, 0x8abe, 0xaab9, 0xb9e6};
static const uint64_t g = 0x135f;
static uint64_t rs;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void weights(uint64_t w, uint8_t *o){ for (int u = 0; u < 64; u++){ o[u] = __builtin_popcountll(w); w ^= w << 1; } }
#define MAXW 128
static long fullmax(const uint64_t *word, long K, long *tmax, long *offcrit){
  long q = 64 * K, W = q / 64, best = -1; *offcrit = -1;
  uint64_t P[MAXW], Q[MAXW], S0[MAXW]; memset(P, 0, sizeof P);
  for (long i = 0; i < K; i++) for (int b = 0; b < 64; b++) if ((word[i] >> b) & 1){ long pos = i + K * b; P[pos >> 6] |= 1ULL << (pos & 63); }
  memcpy(S0, P, sizeof P);
  for (long t = 0; t < q; t++){
    long wt = 0; for (long k = 0; k < W; k++) wt += __builtin_popcountll(P[k]);
    if (wt > best){ best = wt; *tmax = t; }
    if (t % K && wt > *offcrit) *offcrit = wt;
    Q[0] = P[0] ^ (P[0] << 1);
    for (long k = 1; k < W; k++) Q[k] = P[k] ^ ((P[k] << 1) | (P[k - 1] >> 63));
    memcpy(P, Q, W * 8);
  }
  if (memcmp(S0, P, W * 8)){ printf("PERIOD CHECK FAILED\n"); exit(1); }
  return best;
}
int main(void){
  for (long K = 32; K <= 128; K *= 2){
    rs = 20261229ULL * 137 + K;
    uint64_t w[128], bestw[128]; static uint8_t wt[128][64], bwt[128][64]; long bS[64]; int fails = 0; long S[64] = {0};
    for (long i = 0; i < K; i++){ w[i] = g | ((uint64_t)base[i % 8] << 16) | ((rnd() & 0xffffffffULL) << 32); weights(w[i], wt[i]); for (int u = 0; u < 64; u++) S[u] += wt[i][u]; }
    long target = 63 * K / 2 - 1, bestmax = 1L << 40, rounds = 0, succ = 0;
    for (int round = 0; round < 3000 && fails < 6; round++){
      long obj = 0, mx = 0; for (int u = 0; u < 64; u++){ long e = S[u] - target; if (e > 0) obj += e * e; if (S[u] > mx) mx = S[u]; }
      double T = 3.0;
      for (long it = 0; it < 2000000 && obj > 0; it++, T *= 0.9999985){
        long i = rnd() % K; uint64_t nw = w[i] ^ (1ULL << (16 + rnd() % 48));
        if ((rnd() & 3) == 0) nw ^= 1ULL << (16 + rnd() % 48);
        uint8_t nwt[64]; weights(nw, nwt);
        long o2 = 0, m2 = 0, S2[64];
        for (int u = 0; u < 64; u++){ S2[u] = S[u] - wt[i][u] + nwt[u]; long e = S2[u] - target; if (e > 0) o2 += e * e; if (S2[u] > m2) m2 = S2[u]; }
        double x = (rnd() >> 11) * (1.0 / 9007199254740992.0);
        if (o2 <= obj || x < exp((obj - o2) / T)){ w[i] = nw; memcpy(wt[i], nwt, 64); memcpy(S, S2, sizeof S); obj = o2; mx = m2; }
      }
      rounds++;
      if (obj > 0){ fails++; if (succ){ memcpy(w, bestw, sizeof w); memcpy(wt, bwt, sizeof wt); memcpy(S, bS, sizeof S); } continue; }
      fails = 0; succ++; bestmax = mx; memcpy(bestw, w, sizeof w); memcpy(bwt, wt, sizeof wt); memcpy(bS, S, sizeof S);
      target = mx - 1;
    }
    printf("K=%ld q=%ld | threshold 63q/128 = %.1f | rounds %ld, successes %ld | least critical maximum reached %ld", K, 64 * K, 31.5 * K, rounds, succ, succ ? bestmax : -1L);
    if (succ){
      uint64_t l[128], bl[128]; long bf = 1L << 40, bt = 0, boff = 0; memcpy(l, bestw, sizeof l);
      for (int o = 0; o < 300; o++){ long tm, off; long f = fullmax(l, K, &tm, &off); if (f < bf){ bf = f; bt = tm; boff = off; memcpy(bl, l, sizeof l); }
        for (long i = K - 1; i > 0; i--){ long j = rnd() % (i + 1); uint64_t t = l[i]; l[i] = l[j]; l[j] = t; } }
      printf(" | exact maximum over all %ld rows, best of 300 orders: %ld at t=%ld (fraction %.5f; 63/128 = %.5f) | largest row off the critical times %ld | words", 64 * K, bf, bt, bf / (64.0 * K), 63.0 / 128, boff);
      for (long i = 0; i < K; i++) printf(" %016llx", (unsigned long long)bl[i]);
    }
    printf("\n"); fflush(stdout);
  }
  return 0;
}
