/* BI01 COPPER1/11 run 1: the exact distribution, over all odd seeds N modulo 2^j, of the window total
   T(N) = number of digit changes among the lowest j binary digits of 3^t N, t = 0..D-1, D = ceil(0.64 j),
   and of the residual R(N) = 2T - (cells - A) - E, where A counts the cells lying in runs of at least LAM
   consecutive non-changes and E the changes forced at the ends of those runs inside the window.
   "Fair coins outside long runs" predicts that R has mean near 0 and Gaussian extremes over the 2^(j-1) seeds.
   Integers only. Usage: ./run1 JMAX   (j = 8, 10, ..., JMAX) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define LAM 8
int main(int argc, char **argv){
  int jmax = argc > 1 ? atoi(argv[1]) : 30;
  for (int j = 8; j <= jmax; j += 2){
    int D = (16 * j + 24) / 25;                       /* ceil(0.64 j) */
    uint64_t mask = (1ULL << j) - 1, cm = (1ULL << (j - 1)) - 1, topbit = 1ULL << (j - 2);
    long cells = (long)(j - 1) * D;
    double sT = 0, sTT = 0, sR = 0, sRR = 0, sR3 = 0, sR4 = 0, sA = 0;
    long minT = 1L << 40, maxT = -1, minR = 1L << 40, maxR = -(1L << 40);
    uint64_t aminT = 0, amaxT = 0, aminR = 0, amaxR = 0, quarter = 0;
    uint64_t half = 1ULL << (j - 1);
    #pragma omp parallel num_threads(2)
    {
      double lT = 0, lTT = 0, lR = 0, lRR = 0, lR3 = 0, lR4 = 0, lA = 0;
      long lminT = 1L << 40, lmaxT = -1, lminR = 1L << 40, lmaxR = -(1L << 40);
      uint64_t laminT = 0, lamaxT = 0, laminR = 0, lamaxR = 0, lq = 0;
      #pragma omp for schedule(static)
      for (uint64_t k = 0; k < half; k++){
        uint64_t N = 2 * k + 1, x = N; long T = 0, A = 0, E = 0;
        for (int t = 0; t < D; t++){
          uint64_t c = (x ^ (x >> 1)) & cm, u = ~c & cm;
          T += __builtin_popcountll(c);
          uint64_t u2 = u & (u >> 1), u4 = u2 & (u2 >> 2), u8 = u4 & (u4 >> 4);
          if (u8){
            uint64_t w = u8 | (u8 << 1); w |= w << 2; w |= w << 4; w &= cm;
            A += __builtin_popcountll(w);
            E += __builtin_popcountll(w & ~(w << 1) & ~1ULL) + __builtin_popcountll(w & ~(w >> 1) & ~topbit);
          }
          x = (3 * x) & mask;
        }
        long R = 2 * T - (cells - A) - E;
        lT += T; lTT += (double)T * T; lR += R; lRR += (double)R * R; lR3 += (double)R * R * R; lR4 += (double)R * R * R * R; lA += A;
        if (T < lminT || (T == lminT && N < laminT)){ lminT = T; laminT = N; }
        if (T > lmaxT || (T == lmaxT && N < lamaxT)){ lmaxT = T; lamaxT = N; }
        if (R < lminR || (R == lminR && N < laminR)){ lminR = R; laminR = N; }
        if (R > lmaxR || (R == lmaxR && N < lamaxR)){ lmaxR = R; lamaxR = N; }
        if (4 * T <= cells) lq++;
      }
      #pragma omp critical
      {
        sT += lT; sTT += lTT; sR += lR; sRR += lRR; sR3 += lR3; sR4 += lR4; sA += lA; quarter += lq;
        if (lminT < minT || (lminT == minT && laminT < aminT)){ minT = lminT; aminT = laminT; }
        if (lmaxT > maxT || (lmaxT == maxT && lamaxT < amaxT)){ maxT = lmaxT; amaxT = lamaxT; }
        if (lminR < minR || (lminR == minR && laminR < aminR)){ minR = lminR; aminR = laminR; }
        if (lmaxR > maxR || (lmaxR == maxR && lamaxR < amaxR)){ maxR = lmaxR; amaxR = lamaxR; }
      }
    }
    double n = (double)half, mT = sT / n, vT = sTT / n - mT * mT, mR = sR / n, vR = sRR / n - mR * mR;
    double m3 = sR3 / n - 3 * mR * sRR / n + 2 * mR * mR * mR, m4 = sR4 / n - 4 * mR * sR3 / n + 6 * mR * mR * sRR / n - 3 * mR * mR * mR * mR;
    double ln = log(n), g = sqrt(2 * ln) - (log(ln) + log(4 * M_PI)) / (2 * sqrt(2 * ln));
    printf("j=%2d D=%2d cells=%4ld | T: mean %.3f (%.4f of cells) sd %.3f | min %ld (share %.4f) at N=%llx, z=%.2f | max %ld at N=%llx, z=%.2f | seeds with T<=cells/4: %llu\n",
           j, D, cells, mT, mT / cells, sqrt(vT), minT, (double)minT / cells, (unsigned long long)aminT, (mT - minT) / sqrt(vT), maxT, (unsigned long long)amaxT, (maxT - mT) / sqrt(vT), (unsigned long long)quarter);
    printf("             | long-run cells: mean %.3f | R: mean %.3f sd %.3f skew %.3f excess kurtosis %.3f | min %ld at N=%llx, z=%.2f | max %ld at N=%llx, z=%.2f | Gaussian extreme for 2^%d samples: %.2f | ratios %.2f %.2f\n",
           sA / n, mR, sqrt(vR), m3 / pow(vR, 1.5), m4 / (vR * vR) - 3, minR, (unsigned long long)aminR, (mR - minR) / sqrt(vR), maxR, (unsigned long long)amaxR, (maxR - mR) / sqrt(vR), j - 1, g, (mR - minR) / sqrt(vR) / g, (maxR - mR) / sqrt(vR) / g);
    fflush(stdout);
  }
  return 0;
}
