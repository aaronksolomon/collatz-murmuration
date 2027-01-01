/* BI01 COPPER1/11 run 5: an attack on COPPER-12 (the poorest window is the seed 1 or -1).
   Part A: exhaustive over odd N modulo 2^j for odd j = 9..31: least and greatest window total T and where.
   Part B: annealing for a small T and for a large T at j = 48 and j = 64, against T(1), T(-1) and T(-1/7).
   T(N) = digit changes among the lowest j binary digits of 3^t N, t < D = ceil(0.64 j), internal interfaces only.
   Usage: ./run5 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
static uint64_t rs = 20261231ULL;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static long total(uint64_t N, int j, int D){
  uint64_t mask = j == 64 ? ~0ULL : (1ULL << j) - 1, cm = (1ULL << (j - 1)) - 1, x = N & mask; long T = 0;
  for (int t = 0; t < D; t++){ T += __builtin_popcountll((x ^ (x >> 1)) & cm); x = (3 * x) & mask; }
  return T;
}
static uint64_t inv7(int j){ uint64_t mask = j == 64 ? ~0ULL : (1ULL << j) - 1, y = 1; for (int k = 0; k < 7; k++) y *= 2 - 7 * y; return y & mask; }
int main(void){
  for (int j = 9; j <= 31; j += 2){
    int D = (16 * j + 24) / 25; uint64_t half = 1ULL << (j - 1), mask = (1ULL << j) - 1;
    long minT = 1L << 40, maxT = -1; uint64_t amin = 0, amax = 0, nmin = 0, nmax = 0;
    #pragma omp parallel num_threads(2)
    { long lmin = 1L << 40, lmax = -1; uint64_t la = 0, lb = 0, cmin = 0, cmax = 0;
      #pragma omp for schedule(static)
      for (uint64_t k = 0; k < half; k++){ uint64_t N = 2 * k + 1; long T = total(N, j, D);
        if (T < lmin){ lmin = T; la = N; cmin = 1; } else if (T == lmin) cmin++;
        if (T > lmax){ lmax = T; lb = N; cmax = 1; } else if (T == lmax) cmax++; }
      #pragma omp critical
      { if (lmin < minT || (lmin == minT && la < amin)){ if (lmin < minT) nmin = 0; minT = lmin; amin = la; } if (lmin == minT) nmin += cmin;
        if (lmax > maxT || (lmax == maxT && lb < amax)){ if (lmax > maxT) nmax = 0; maxT = lmax; amax = lb; } if (lmax == maxT) nmax += cmax; } }
    uint64_t i7 = inv7(j);
    printf("A: j=%2d D=%2d | least T %ld at N=%llx (%llu seeds) | T(1)=%ld T(-1)=%ld | greatest T %ld at N=%llx (%llu seeds) | T(1/7)=%ld T(-1/7)=%ld T(3/7)=%ld T(-3/7)=%ld | 7*argmax mod 2^j = %llx\n",
           j, D, minT, (unsigned long long)amin, (unsigned long long)nmin, total(1, j, D), total(mask, j, D),
           maxT, (unsigned long long)amax, (unsigned long long)nmax, total(i7, j, D), total((0 - i7) & mask, j, D), total((3 * i7) & mask, j, D), total((0 - 3 * i7) & mask, j, D),
           (unsigned long long)((7 * amax) & mask));
    fflush(stdout);
  }
  for (int j = 48; j <= 64; j += 16){
    int D = (16 * j + 24) / 25; uint64_t mask = j == 64 ? ~0ULL : (1ULL << j) - 1, i7 = inv7(j);
    for (int sign = -1; sign <= 1; sign += 2){          /* -1: minimise, +1: maximise */
      long best = sign < 0 ? 1L << 40 : -1; uint64_t bN = 0;
      for (int rep = 0; rep < 24; rep++){
        uint64_t N = (rnd() | 1) & mask; long T = total(N, j, D); double temp = 6.0;
        for (long it = 0; it < 1500000; it++, temp *= 0.999996){
          uint64_t M = N ^ (1ULL << (1 + rnd() % (j - 1)));
          if ((rnd() & 3) == 0) M ^= 1ULL << (1 + rnd() % (j - 1));
          if ((rnd() & 15) == 0) M = (3 * M) & mask;
          long T2 = total(M, j, D); double u = (rnd() >> 11) * (1.0 / 9007199254740992.0);
          if (sign * (T2 - T) >= 0 || u < exp(sign * (T2 - T) / temp)){ N = M; T = T2; if (sign * (T - best) > 0){ best = T; bN = N; } }
        }
      }
      if (sign < 0) printf("B: j=%d D=%d cells=%d | least T found by annealing %ld at N=%llx | T(1)=%ld T(-1)=%ld\n", j, D, (j - 1) * D, best, (unsigned long long)bN, total(1, j, D), total(mask, j, D));
      else printf("B: j=%d D=%d cells=%d | greatest T found by annealing %ld at N=%llx (7N mod 2^j = %llx) | T(1/7)=%ld T(-1/7)=%ld T(3/7)=%ld T(-3/7)=%ld\n", j, D, (j - 1) * D, best, (unsigned long long)bN, (unsigned long long)((7 * bN) & mask), total(i7, j, D), total((0 - i7) & mask, j, D), total((3 * i7) & mask, j, D), total((0 - 3 * i7) & mask, j, D));
      fflush(stdout);
    }
  }
  return 0;
}
