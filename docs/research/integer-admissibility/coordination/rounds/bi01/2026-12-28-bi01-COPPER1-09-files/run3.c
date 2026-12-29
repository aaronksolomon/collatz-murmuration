/* BI01 COPPER1/09 run 3: an explicit test of GALENA1 22:21 (control, y = 1+x).
   (a) recompute GALENA1's law on the 65536 lifts of the low seed 0x135f (its run 3 algorithm);
   (b) seed G = sum_{i<K} x^i W_i(x^K), W_i = g + X^16 R_i, R_i in the law's proportions,
       symmetrized by R -> R^g, in a fixed pseudorandom order;
   (c) exact maximum over all 32K rows of wt(y^t G mod x^{32K}).
   Usage: ./run3 [largest log2 K, default 16] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define N 65536
static const uint32_t g = 0x135f;
static int8_t A[16][N];
static int64_t v[N], acc[N];
static int wt32(uint32_t x){ return __builtin_popcount(x); }
static uint64_t rs = 20261228ULL;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
typedef struct { long max, tmax, crit, exc, oth; } res_t;
static int cmpfrac(const void *a, const void *b){
  const int64_t *x = a, *y = b;            /* larger remainder first, then smaller lift */
  if (x[0] != y[0]) return x[0] > y[0] ? -1 : 1;
  return x[1] < y[1] ? -1 : 1;
}
int main(int argc, char **argv){
  int kmax = argc > 1 ? atoi(argv[1]) : 16;
  for (uint32_t R = 0; R < N; R++){
    uint32_t x = g | (R << 16); int w[32];
    for (int t = 0; t < 32; t++){ w[t] = wt32(x); x ^= x << 1; }
    if (x != (g | (R << 16))){ printf("period check failed\n"); return 1; }
    for (int t = 0; t < 16; t++) A[t][R] = w[t] + w[t + 16];
  }
  /* (a) GALENA1 run 3 algorithm, integer for integer */
  int mult[16] = {0}, feasible = 0; int64_t sum = 0;
  for (long R = 0; R < N; R++) v[R] = 1LL << 30;
  for (int j = 0; j < 128; j++){
    int64_t counts[16]; sum = 0;
    for (long R = 0; R < N; R++) sum += v[R];
    int tb = 0;
    for (int t = 0; t < 16; t++){
      int64_t c = 0; for (long R = 0; R < N; R++) c += A[t][R] * v[R];
      counts[t] = c; if (c > counts[tb]) tb = t;
    }
    if (counts[tb] < 32 * sum){
      long sup = 0; for (long R = 0; R < N; R++) sup += v[R] != 0;
      printf("law: feasible at iteration %d, worst numerator %lld, denominator %lld, support %ld\n",
             j, (long long)counts[tb], (long long)sum, sup);
      printf("law: multiplicities"); for (int t = 0; t < 16; t++) printf(" %d", mult[t]); printf("\n");
      printf("law: worst mean weight at a critical time %.6f (of 16)\n", counts[tb] / (2.0 * sum));
      feasible = 1; break;
    }
    mult[tb]++;
    int amin = 127; int64_t accmin = INT64_MAX;
    for (long R = 0; R < N; R++){ acc[R] += A[tb][R]; if (acc[R] < accmin) accmin = acc[R]; if (A[tb][R] < amin) amin = A[tb][R]; }
    if (accmin >= 32 * (j + 1)){ printf("law: separated at iteration %d\n", j); break; }
    int64_t vmax = 0;
    for (long R = 0; R < N; R++){ int s = (A[tb][R] - amin) / 2; if (s > 25) s = 25; v[R] >>= s; if (v[R] > vmax) vmax = v[R]; }
    if (vmax == 0) break;
    for (long R = 0; R < N; R++) v[R] = (v[R] << 30) / vmax;
  }
  if (!feasible){ printf("no law; stop\n"); return 0; }
  static int64_t fr[N][2];
  for (int k = 10; k <= kmax; k += 2){
    long K = 1L << k, q = 32 * K, W = q / 64, pairs = K / 2, used = 0;
    uint32_t *lift = malloc(K * sizeof *lift);
    long *cnt = calloc(N, sizeof *cnt), nf = 0;
    for (long R = 0; R < N; R++) if (v[R]){
      __int128 p = (__int128)pairs * v[R];
      cnt[R] = (long)(p / sum); used += cnt[R];
      fr[nf][0] = (int64_t)(p % sum); fr[nf][1] = R; nf++;
    }
    qsort(fr, nf, sizeof fr[0], cmpfrac);
    for (long i = 0; used < pairs; i++, used++) cnt[fr[i][1]]++;
    long n = 0, distinct = 0;
    for (long R = 0; R < N; R++){ if (cnt[R]) distinct++; for (long c = 0; c < cnt[R]; c++){ lift[n++] = R; lift[n++] = R ^ g; } }
    if (n != K){ printf("allocation error\n"); return 1; }
    rs = 20261228ULL + k;
    for (long i = K - 1; i > 0; i--){ long j = rnd() % (i + 1); uint32_t t = lift[i]; lift[i] = lift[j]; lift[j] = t; }
    long crit[32], cmax = 0;
    for (int u = 0; u < 32; u++){ crit[u] = 0; }
    for (long i = 0; i < K; i++){ uint32_t x = g | (lift[i] << 16); for (int u = 0; u < 32; u++){ crit[u] += wt32(x); x ^= x << 1; } }
    for (int u = 0; u < 32; u++) if (crit[u] > cmax) cmax = crit[u];
    uint64_t *G = calloc(W, 8);
    for (long i = 0; i < K; i++){ uint32_t x = g | (lift[i] << 16);
      for (int b = 0; b < 32; b++) if ((x >> b) & 1){ long pos = i + K * b; G[pos >> 6] |= 1ULL << (pos & 63); } }
    res_t r[2]; int bad = 0; double t0 = omp_get_wtime();
    uint64_t *endstate = malloc(W * 8), *start1 = malloc(W * 8);
    memcpy(start1, G, W * 8);
    for (long w = W / 2; w < W; w++) start1[w] ^= G[w - W / 2];   /* y^(q/2) = 1 + x^(q/2) */
    #pragma omp parallel num_threads(2) reduction(|:bad)
    {
      int id = omp_get_thread_num();
      uint64_t *P = malloc(W * 8), *Q = malloc(W * 8), *T;
      memcpy(P, id ? start1 : G, W * 8);
      res_t z = { -1, -1, -1, -1, -1 };
      long tstart = id ? q / 2 : 0;
      for (long t = tstart; t < tstart + q / 2; t++){
        long wt = __builtin_popcountll(P[0]); Q[0] = P[0] ^ (P[0] << 1);
        for (long w = 1; w < W; w++){ wt += __builtin_popcountll(P[w]); Q[w] = P[w] ^ ((P[w] << 1) | (P[w - 1] >> 63)); }
        long vv = t & (K - 1), d = K - vv;
        if (wt > z.max){ z.max = wt; z.tmax = t; }
        if (vv == 0){ if (wt > z.crit) z.crit = wt; if (wt != crit[(t >> k) & 31]) bad = 1; }
        else if ((d & (d - 1)) == 0){ if (wt > z.exc) z.exc = wt; }
        else if (wt > z.oth) z.oth = wt;
        T = P; P = Q; Q = T;
      }
      if (id == 0) memcpy(endstate, P, W * 8);
      r[id] = z; free(P); free(Q);
    }
    if (memcmp(endstate, start1, W * 8)) bad |= 2;
    res_t z = r[0];
    if (r[1].max > z.max){ z.max = r[1].max; z.tmax = r[1].tmax; }
    if (r[1].crit > z.crit) z.crit = r[1].crit;
    if (r[1].exc > z.exc) z.exc = r[1].exc;
    if (r[1].oth > z.oth) z.oth = r[1].oth;
    printf("K=2^%d q=%ld distinct pairs %ld | 16K=%ld | max %ld (%+ld) at t=%ld (u=%ld, v=%ld) | critical max %ld (%+ld; table %ld) | v=K-2^a max %ld (%+ld) | other max %ld (%+ld) | checks %s | %.1f s\n",
           k, q, distinct, 16 * K, z.max, z.max - 16 * K, z.tmax, z.tmax >> k, z.tmax & (K - 1),
           z.crit, z.crit - 16 * K, cmax, z.exc, z.exc - 16 * K, z.oth, z.oth - 16 * K, bad ? "FAILED" : "pass", omp_get_wtime() - t0);
    fflush(stdout);
    free(lift); free(cnt); free(G); free(endstate); free(start1);
  }
  return 0;
}
