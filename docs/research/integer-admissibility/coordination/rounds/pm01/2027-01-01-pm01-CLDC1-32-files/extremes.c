// Window totals T(N): internal digit changes in the lowest j binary digits of 3^t N, t < D = ceil(0.64 j),
// over every odd residue N modulo 2^j. Reports the least and greatest totals and where they occur.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc, char **argv){
  int j = atoi(argv[1]); int D = (int)ceil(0.64 * j - 1e-12);
  uint64_t mask = (j == 64) ? ~0ull : ((1ull << j) - 1), inner = mask >> 1;   // j-1 interfaces
  uint64_t n = 1ull << (j - 1);
  int best = 1 << 30, worst = -1; uint64_t nb = 0, nw = 0, wb[8], ww[8];
  #pragma omp parallel
  {
    int lb = 1 << 30, lw = -1; uint64_t lnb = 0, lnw = 0, lwb[8], lww[8];
    #pragma omp for schedule(static)
    for (uint64_t k = 0; k < n; k++){
      uint64_t x = 2 * k + 1; int T = 0;
      for (int t = 0; t < D; t++){ T += __builtin_popcountll((x ^ (x >> 1)) & inner); x = (x * 3) & mask; }
      if (T < lb){ lb = T; lnb = 0; } if (T == lb){ if (lnb < 8) lwb[lnb] = 2 * k + 1; lnb++; }
      if (T > lw){ lw = T; lnw = 0; } if (T == lw){ if (lnw < 8) lww[lnw] = 2 * k + 1; lnw++; }
    }
    #pragma omp critical
    {
      if (lb < best){ best = lb; nb = 0; } if (lb == best){ for (uint64_t i = 0; i < lnb && i < 8 && nb < 8; i++) wb[nb++] = lwb[i]; }
      if (lw > worst){ worst = lw; nw = 0; } if (lw == worst){ for (uint64_t i = 0; i < lnw && i < 8 && nw < 8; i++) ww[nw++] = lww[i]; }
    }
  }
  printf("j=%d rows=%d cells=%d | least %d at", j, D, D * (j - 1), best);
  for (uint64_t i = 0; i < nb; i++){ uint64_t w = wb[i]; printf(" %s", w == 1 ? "1" : (w == mask ? "-1" : "other")); if (w != 1 && w != mask) printf("(%llx)", (unsigned long long)w); }
  printf(" | greatest %d at", worst);
  for (uint64_t i = 0; i < nw; i++){ uint64_t w = ww[i], s = (w * 7) & mask; const char *nm = s == 1 ? "1/7" : s == mask ? "-1/7" : s == 3 ? "3/7" : s == (mask - 2) ? "-3/7" : "other"; printf(" %s", nm); if (nm[0] == 'o') printf("(%llx)", (unsigned long long)w); }
  printf("\n"); return 0;
}
