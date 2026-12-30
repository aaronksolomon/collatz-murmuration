/* BI01 COPPER1/10 run 7: interleaved words of length 128 (control, y = 1+x).
   Word i has common coefficients 0..d-1 (g = 0x135f on 0..15, a searched common word on 16..d-1) and private ones d..127.
   Seed G = sum_{i<K} x^i W_i(x^K), length q = 128K. Annealing on the 128 critical sums (rows t = uK); the target starts
   at 63K - 1 (fraction below 63/128) and is lowered after each success; stop after 5 consecutive failed rounds of
   1,000,000 moves. After every success the exact maximum over ALL 128K rows for 8 orders; the best state seen is kept.
   d = 24, 32, 40; K = 64, 128; generator state 20261229*157+K+1000*d.  Usage: ./run7 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static const u128 g = 0x135f;
static uint64_t rs;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void weights(u128 w, uint8_t *o){ for (int u = 0; u < 128; u++){ o[u] = __builtin_popcountll((uint64_t)w) + __builtin_popcountll((uint64_t)(w >> 64)); w ^= w << 1; } }
#define MAXK 128
static long fullmax(const u128 *word, long K, long *tmax){
  long q = 128 * K, W = q / 64, best = -1;
  static uint64_t P[2 * MAXK], Q[2 * MAXK], S0[2 * MAXK]; memset(P, 0, sizeof P);
  for (long i = 0; i < K; i++) for (int b = 0; b < 128; b++) if ((word[i] >> b) & 1){ long pos = i + K * b; P[pos >> 6] |= 1ULL << (pos & 63); }
  memcpy(S0, P, sizeof P);
  for (long t = 0; t < q; t++){
    long wt = 0; for (long k = 0; k < W; k++) wt += __builtin_popcountll(P[k]);
    if (wt > best){ best = wt; *tmax = t; }
    Q[0] = P[0] ^ (P[0] << 1);
    for (long k = 1; k < W; k++) Q[k] = P[k] ^ ((P[k] << 1) | (P[k - 1] >> 63));
    memcpy(P, Q, W * 8);
  }
  if (memcmp(S0, P, W * 8)){ printf("PERIOD CHECK FAILED\n"); exit(1); }
  return best;
}
static u128 gw[MAXK]; static long gbf = 1L << 40, gK = 0, gt = 0; static int gd = 0;
static void pr(u128 w){ printf(" %016llx%016llx", (unsigned long long)(w >> 64), (unsigned long long)w); }
int main(void){
  for (int d = 24; d <= 40; d += 8) for (long K = 64; K <= 128; K *= 2){
    rs = 20261229ULL * 157 + K + 1000 * d;
    static u128 w[MAXK], sw[MAXK], bw[MAXK]; static uint8_t wt[MAXK][128], swt[MAXK][128], nwt[MAXK][128];
    long S[128], sS[128], S2[128]; int fails = 0; memset(S, 0, sizeof S);
    u128 c = rnd() & ((1ULL << (d - 16)) - 1);
    for (long i = 0; i < K; i++){ u128 hi = ((u128)rnd() << 64) | rnd(); w[i] = g | (c << 16) | (hi << d); weights(w[i], wt[i]); for (int u = 0; u < 128; u++) S[u] += wt[i][u]; }
    long target = 63 * K - 1, critmin = 1L << 40, rounds = 0, succ = 0, bf = 1L << 40, bt = 0, bcrit = 0;
    for (int round = 0; round < 3000 && fails < 5; round++){
      long obj = 0, mx = 0; for (int u = 0; u < 128; u++){ long e = S[u] - target; if (e > 0) obj += e * e; if (S[u] > mx) mx = S[u]; }
      double T = 3.0;
      for (long it = 0; it < 1000000 && obj > 0; it++, T *= 0.999994){
        long o2 = 0, m2 = 0; double x = (rnd() >> 11) * (1.0 / 9007199254740992.0);
        if ((rnd() & 15) == 0){
          u128 bit = (u128)1 << (16 + rnd() % (d - 16));
          memset(S2, 0, sizeof S2);
          for (long i = 0; i < K; i++){ weights(w[i] ^ bit, nwt[i]); for (int u = 0; u < 128; u++) S2[u] += nwt[i][u]; }
          for (int u = 0; u < 128; u++){ long e = S2[u] - target; if (e > 0) o2 += e * e; if (S2[u] > m2) m2 = S2[u]; }
          if (o2 <= obj || x < exp((obj - o2) / T)){ for (long i = 0; i < K; i++) w[i] ^= bit; memcpy(wt, nwt, (size_t)128 * K); memcpy(S, S2, sizeof S); obj = o2; mx = m2; }
        } else {
          long i = rnd() % K; u128 nw = w[i] ^ ((u128)1 << (d + rnd() % (128 - d)));
          if ((rnd() & 3) == 0) nw ^= (u128)1 << (d + rnd() % (128 - d));
          uint8_t one[128]; weights(nw, one);
          for (int u = 0; u < 128; u++){ S2[u] = S[u] - wt[i][u] + one[u]; long e = S2[u] - target; if (e > 0) o2 += e * e; if (S2[u] > m2) m2 = S2[u]; }
          if (o2 <= obj || x < exp((obj - o2) / T)){ w[i] = nw; memcpy(wt[i], one, 128); memcpy(S, S2, sizeof S); obj = o2; mx = m2; }
        }
      }
      rounds++;
      if (obj > 0){ fails++; if (succ){ memcpy(w, sw, sizeof(u128) * K); memcpy(wt, swt, (size_t)128 * K); memcpy(S, sS, sizeof S); } continue; }
      fails = 0; succ++; critmin = mx; memcpy(sw, w, sizeof(u128) * K); memcpy(swt, wt, (size_t)128 * K); memcpy(sS, S, sizeof S);
      target = mx - 1;
      static u128 l[MAXK]; memcpy(l, w, sizeof(u128) * K);
      for (int o = 0; o < 8; o++){ long tm; long f = fullmax(l, K, &tm); if (f < bf){ bf = f; bt = tm; bcrit = mx; memcpy(bw, l, sizeof(u128) * K); }
        for (long i = K - 1; i > 0; i--){ long j = rnd() % (i + 1); u128 t = l[i]; l[i] = l[j]; l[j] = t; } }
    }
    printf("d=%d K=%ld q=%ld | rounds %ld, successes %ld | least critical maximum reached %ld (%.4f q)", d, K, 128 * K, rounds, succ, succ ? critmin : -1L, succ ? critmin / (128.0 * K) : 0.0);
    if (succ){
      printf(" | best exact maximum over all rows seen: %ld at t=%ld (fraction %.5f), with critical maximum %ld | common low word %012llx", bf, bt, bf / (128.0 * K), bcrit, (unsigned long long)((uint64_t)bw[0] & ((1ULL << d) - 1)));
      if (gK == 0 || bf * gK < gbf * K){ gbf = bf; gK = K; gt = bt; gd = d; memcpy(gw, bw, sizeof(u128) * K); }
    }
    printf("\n"); fflush(stdout);
  }
  printf("BEST d=%d K=%ld q=%ld | exact maximum %ld at t=%ld | fraction %.5f | words", gd, gK, 128 * gK, gbf, gt, gK ? gbf / (128.0 * gK) : 0.0);
  for (long i = 0; i < gK; i++) pr(gw[i]);
  printf("\n");
  return 0;
}
