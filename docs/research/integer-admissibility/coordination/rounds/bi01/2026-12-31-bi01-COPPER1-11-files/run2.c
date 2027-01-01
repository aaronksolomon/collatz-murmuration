/* BI01 COPPER1/11 run 2: the waves of the seed 1.
   Part A: check of the exact finite identity  delta_i(x) - 1/2 = sum over odd m mod 2^i of c_m e(m x / 2^i),
           c_m = -chi_{-4}(m) 2^{-i} (cot(pi m / 2^i) + i),  for 2 <= i <= 12 and every x mod 2^i.
   Part B: w_m(t) = sum over interior cells i (33 <= i <= L_t - 32, L_t the bit length of 3^t) of e(m 3^t / 2^i),
           for m = 1, 5, 7, 11, 13 (prime to 3) and m = 3, and 100 <= t < J.  z_m(t) = w_m(t)/sqrt(number of cells).
           For a uniformly random integer in place of 3^t: E z = 0, E|z|^2 = 1, E z^2 = 0, and no correlation
           between rows or between different m prime to 3.  Also w_3(t) against w_1(t+1) (equal up to two cells).
   Usage: ./run2 J */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#define NM 6
static const int ms[NM] = {1, 5, 7, 11, 13, 3};
int main(int argc, char **argv){
  int J = argc > 1 ? atoi(argv[1]) : 6000;
  /* Part A */
  double worst = 0;
  for (int i = 2; i <= 12; i++){
    long q = 1L << i;
    for (long x = 0; x < q; x++){
      double complex s = 0;
      for (long m = 1; m < q; m += 2){
        int chi = (m & 3) == 1 ? 1 : -1;
        double complex c = -chi * (1.0 / tan(M_PI * m / q) + I) / q;
        s += c * cexp(2 * M_PI * I * (double)((m * x) % q) / q);
      }
      long r = x % q; double d = (r >= q / 4 && r < 3 * q / 4) ? 0.5 : -0.5;
      double e = cabs(s - d); if (e > worst) worst = e;
    }
  }
  printf("A: exact identity, 2<=i<=12, all x: largest error %.3e\n", worst);
  /* Part B */
  int limbs = (int)(J * 1.585 / 64) + 4;
  uint64_t *p = calloc(limbs, 8), *y = calloc(limbs + 1, 8);
  double complex (*w)[NM] = malloc(sizeof(double complex[NM]) * J);
  long *nc = calloc(J, sizeof(long));
  p[0] = 1; int len = 1;
  for (int t = 0; t < J; t++){
    int L = 64 * (len - 1) + (64 - __builtin_clzll(p[len - 1]));
    nc[t] = 0;
    if (t >= 100){
      int lo = 33, hi = L - 32; nc[t] = hi - lo + 1;
      for (int a = 0; a < NM; a++){
        unsigned __int128 carry = 0; int ylen = len;
        for (int k = 0; k < len; k++){ unsigned __int128 v = (unsigned __int128)p[k] * ms[a] + carry; y[k] = (uint64_t)v; carry = v >> 64; }
        if (carry) y[ylen++] = (uint64_t)carry; y[ylen] = 0;
        double complex s = 0;
        for (int i = lo; i <= hi; i++){
          int pos = i - 52, k = pos >> 6, sh = pos & 63;   /* i >= 53 here except i in 33..52 */
          uint64_t v;
          if (pos >= 0){ v = sh ? (y[k] >> sh) | (y[k + 1] << (64 - sh)) : y[k]; v &= (1ULL << 52) - 1; }
          else { v = (y[0] & ((1ULL << i) - 1)) << (52 - i); }
          double ang = 2 * M_PI * (double)v / 4503599627370496.0;
          s += cos(ang) + I * sin(ang);
        }
        w[t][a] = s;
      }
    }
    unsigned __int128 carry = 0;
    for (int k = 0; k < len; k++){ unsigned __int128 v = (unsigned __int128)p[k] * 3 + carry; p[k] = (uint64_t)v; carry = v >> 64; }
    if (carry) p[len++] = (uint64_t)carry;
  }
  int T0 = 100; long n = J - T0;
  for (int a = 0; a < NM; a++){
    double complex mean = 0, z2 = 0, ac[4] = {0}; double e2 = 0;
    for (int t = T0; t < J; t++){ double complex z = w[t][a] / sqrt((double)nc[t]); mean += z; e2 += creal(z * conj(z)); z2 += z * z; }
    for (int k = 1; k <= 3; k++) for (int t = T0; t + k < J; t++) ac[k] += (w[t + k][a] / sqrt((double)nc[t + k])) * conj(w[t][a] / sqrt((double)nc[t]));
    printf("B: m=%2d | mean z %+.4f%+.4fi | E|z|^2 %.4f | E z^2 %+.4f%+.4fi | correlation at lags 1,2,3: %+.4f%+.4fi, %+.4f%+.4fi, %+.4f%+.4fi\n",
           ms[a], creal(mean) / n, cimag(mean) / n, e2 / n, creal(z2) / n, cimag(z2) / n,
           creal(ac[1]) / (n - 1), cimag(ac[1]) / (n - 1), creal(ac[2]) / (n - 2), cimag(ac[2]) / (n - 2), creal(ac[3]) / (n - 3), cimag(ac[3]) / (n - 3));
  }
  printf("B: correlation between different m prime to 3, same row (real, imaginary):");
  for (int a = 0; a < 5; a++) for (int b = a + 1; b < 5; b++){
    double complex s = 0; for (int t = T0; t < J; t++) s += (w[t][a] * conj(w[t][b])) / (double)nc[t];
    printf(" (%d,%d) %+.3f%+.3fi", ms[a], ms[b], creal(s) / n, cimag(s) / n);
  }
  printf("\n");
  { double complex s = 0; double e1 = 0, e3 = 0;
    for (int t = T0; t + 1 < J; t++){ s += w[t][5] * conj(w[t + 1][0]); e3 += creal(w[t][5] * conj(w[t][5])); e1 += creal(w[t + 1][0] * conj(w[t + 1][0])); }
    printf("B: correlation of w_3(t) with w_1(t+1): %+.5f%+.5fi\n", creal(s) / sqrt(e1 * e3), cimag(s) / sqrt(e1 * e3)); }
  printf("B: partial sums |sum_{100<=t<J'} w_m(t)| / sqrt(cells), for J' = J/8, J/4, J/2, J:\n");
  for (int a = 0; a < 5; a++){
    printf("   m=%2d:", ms[a]);
    for (int f = 8; f >= 1; f /= 2){ int JJ = J / f; double complex s = 0; double c = 0; for (int t = T0; t < JJ; t++){ s += w[t][a]; c += nc[t]; } printf(" %.3f", cabs(s) / sqrt(c)); }
    printf("\n");
  }
  long cells = 0; for (int t = T0; t < J; t++) cells += nc[t];
  printf("B: J=%d, rows %ld, cells per m %ld; standard error of a mean or a correlation about %.4f\n", J, n, cells, 1 / sqrt((double)n));
  return 0;
}
