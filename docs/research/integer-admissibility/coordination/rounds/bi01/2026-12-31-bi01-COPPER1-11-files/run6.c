/* BI01 COPPER1/11 run 6: the control for COPPER-12 and COPPER-13.
   Rows P_t = (1+x)^t N modulo x^j over F_2 (carry-less tripling), t < D = ceil(0.64 j); the same statistic as in
   runs 1 and 5: Tc(N) = digit changes among the lowest j coefficients of the rows, internal interfaces only.
   Exhaustive over the seeds N with constant term 1, j = 8..30.  Usage: ./run6 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
static long total(uint64_t N, int j, int D){
  uint64_t mask = (1ULL << j) - 1, cm = (1ULL << (j - 1)) - 1, x = N & mask; long T = 0;
  for (int t = 0; t < D; t++){ T += __builtin_popcountll((x ^ (x >> 1)) & cm); x = (x ^ (x << 1)) & mask; }
  return T;
}
int main(void){
  for (int j = 8; j <= 30; j++){
    int D = (16 * j + 24) / 25; uint64_t half = 1ULL << (j - 1);
    long minT = 1L << 40, maxT = -1; uint64_t amin = 0, amax = 0, nmin = 0, nmax = 0; double sum = 0;
    #pragma omp parallel num_threads(2)
    { long lmin = 1L << 40, lmax = -1; uint64_t la = 0, lb = 0, cmin = 0, cmax = 0; double ls = 0;
      #pragma omp for schedule(static)
      for (uint64_t k = 0; k < half; k++){ uint64_t N = 2 * k + 1; long T = total(N, j, D); ls += T;
        if (T < lmin){ lmin = T; la = N; cmin = 1; } else if (T == lmin) cmin++;
        if (T > lmax){ lmax = T; lb = N; cmax = 1; } else if (T == lmax) cmax++; }
      #pragma omp critical
      { sum += ls;
        if (lmin < minT || (lmin == minT && la < amin)){ if (lmin < minT) nmin = 0; minT = lmin; amin = la; } if (lmin == minT) nmin += cmin;
        if (lmax > maxT || (lmax == maxT && lb < amax)){ if (lmax > maxT) nmax = 0; maxT = lmax; amax = lb; } if (lmax == maxT) nmax += cmax; } }
    long cells = (long)(j - 1) * D;
    printf("j=%2d D=%2d cells=%3ld | mean %.4f of cells | least Tc %ld (share %.4f) at N=%llx (%llu seeds) | Tc(1)=%ld | greatest Tc %ld (share %.4f) at N=%llx (%llu seeds)\n",
           j, D, cells, sum / half / cells, minT, (double)minT / cells, (unsigned long long)amin, (unsigned long long)nmin, total(1, j, D),
           maxT, (double)maxT / cells, (unsigned long long)amax, (unsigned long long)nmax);
    fflush(stdout);
  }
  return 0;
}
