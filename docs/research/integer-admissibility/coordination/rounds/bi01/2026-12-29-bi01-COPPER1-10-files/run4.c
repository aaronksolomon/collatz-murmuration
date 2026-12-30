/* BI01 COPPER1/10 run 4: as run 3 with a common low part of length d = 20, 24, 28 and K = 64, 128 (control, y = 1+x).
   The common coefficients are 0..d-1 (g on 0..15, c on 16..d-1), the private ones d..63. Generator state 20261229*149+K+1000*d.
   Word i = g + X^16 c + X^32 p_i: g = 0x135f fixed, c (16 coefficients) common to all words and searched, p_i (32) private.
   Annealing on the 64 critical sums as in runs 1 and 2; a move flips one or two private coefficients of one word, or
   (one move in eight) one coefficient of c in every word. After every success the exact maximum over ALL 64K rows is
   computed for 12 orders of the words and the best state seen is kept. Stop after 6 consecutive failed rounds.
   Usage: ./run3 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static const uint64_t g = 0x135f;
static uint64_t rs;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static void weights(uint64_t w, uint8_t *o){ for (int u = 0; u < 64; u++){ o[u] = __builtin_popcountll(w); w ^= w << 1; } }
#define MAXK 128
static long fullmax(const uint64_t *word, long K, long *tmax){
  long q = 64 * K, W = q / 64, best = -1;
  uint64_t P[MAXK], Q[MAXK], S0[MAXK]; memset(P, 0, sizeof P);
  for (long i = 0; i < K; i++) for (int b = 0; b < 64; b++) if ((word[i] >> b) & 1){ long pos = i + K * b; P[pos >> 6] |= 1ULL << (pos & 63); }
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
int main(void){
  for (int d = 20; d <= 28; d += 4) for (long K = 64; K <= 128; K *= 2){
    rs = 20261229ULL * 149 + K + 1000 * d;
    static uint64_t w[MAXK], sw[MAXK], bw[MAXK]; static uint8_t wt[MAXK][64], swt[MAXK][64], nwt[MAXK][64];
    long S[64] = {0}, sS[64], S2[64]; int fails = 0;
    uint64_t c = rnd() & ((1ULL << (d - 16)) - 1);
    for (long i = 0; i < K; i++){ w[i] = g | (c << 16) | (rnd() << d); weights(w[i], wt[i]); for (int u = 0; u < 64; u++) S[u] += wt[i][u]; }
    long target = 63 * K / 2 - 1, critmin = 1L << 40, rounds = 0, succ = 0, bf = 1L << 40, bt = 0, bcrit = 0;
    for (int round = 0; round < 3000 && fails < 6; round++){
      long obj = 0, mx = 0; for (int u = 0; u < 64; u++){ long e = S[u] - target; if (e > 0) obj += e * e; if (S[u] > mx) mx = S[u]; }
      double T = 3.0;
      for (long it = 0; it < 2000000 && obj > 0; it++, T *= 0.999997){
        long o2 = 0, m2 = 0; double x = (rnd() >> 11) * (1.0 / 9007199254740992.0);
        if ((rnd() & 7) == 0){
          uint64_t bit = 1ULL << (16 + rnd() % (d - 16));
          memset(S2, 0, sizeof S2);
          for (long i = 0; i < K; i++){ weights(w[i] ^ bit, nwt[i]); for (int u = 0; u < 64; u++) S2[u] += nwt[i][u]; }
          for (int u = 0; u < 64; u++){ long e = S2[u] - target; if (e > 0) o2 += e * e; if (S2[u] > m2) m2 = S2[u]; }
          if (o2 <= obj || x < exp((obj - o2) / T)){ for (long i = 0; i < K; i++) w[i] ^= bit; memcpy(wt, nwt, sizeof(uint8_t) * 64 * K); memcpy(S, S2, sizeof S); obj = o2; mx = m2; }
        } else {
          long i = rnd() % K; uint64_t nw = w[i] ^ (1ULL << (d + rnd() % (64 - d)));
          if ((rnd() & 3) == 0) nw ^= 1ULL << (d + rnd() % (64 - d));
          uint8_t one[64]; weights(nw, one);
          for (int u = 0; u < 64; u++){ S2[u] = S[u] - wt[i][u] + one[u]; long e = S2[u] - target; if (e > 0) o2 += e * e; if (S2[u] > m2) m2 = S2[u]; }
          if (o2 <= obj || x < exp((obj - o2) / T)){ w[i] = nw; memcpy(wt[i], one, 64); memcpy(S, S2, sizeof S); obj = o2; mx = m2; }
        }
      }
      rounds++;
      if (obj > 0){ fails++; if (succ){ memcpy(w, sw, sizeof(uint64_t) * K); memcpy(wt, swt, sizeof(uint8_t) * 64 * K); memcpy(S, sS, sizeof S); } continue; }
      fails = 0; succ++; critmin = mx; memcpy(sw, w, sizeof(uint64_t) * K); memcpy(swt, wt, sizeof(uint8_t) * 64 * K); memcpy(sS, S, sizeof S);
      target = mx - 1;
      uint64_t l[MAXK]; memcpy(l, w, sizeof(uint64_t) * K);
      for (int o = 0; o < 12; o++){ long tm; long f = fullmax(l, K, &tm); if (f < bf){ bf = f; bt = tm; bcrit = mx; memcpy(bw, l, sizeof(uint64_t) * K); }
        for (long i = K - 1; i > 0; i--){ long j = rnd() % (i + 1); uint64_t t = l[i]; l[i] = l[j]; l[j] = t; } }
    }
    printf("d=%d K=%ld q=%ld | rounds %ld, successes %ld | least critical maximum reached %ld (%.4f q)", d, K, 64 * K, rounds, succ, succ ? critmin : -1L, succ ? critmin / (64.0 * K) : 0.0);
    if (succ){
      printf(" | best exact maximum over all %ld rows seen: %ld at t=%ld (fraction %.5f), with critical maximum %ld | common low word %08llx | words", 64 * K, bf, bt, bf / (64.0 * K), bcrit, (unsigned long long)(bw[0] & ((1ULL << d) - 1)));
      for (long i = 0; i < K; i++) printf(" %016llx", (unsigned long long)bw[i]);
    }
    printf("\n"); fflush(stdout);
  }
  return 0;
}
