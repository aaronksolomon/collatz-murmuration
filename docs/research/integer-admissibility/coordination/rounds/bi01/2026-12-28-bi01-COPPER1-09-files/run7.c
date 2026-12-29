/* BI01 COPPER1/09 run 7: the trinomial control.  M3(q) = min over units G of length q of the maximum over one period
   of weight((1+x+x^2)^t G mod x^q), q = 2..32, exhaustive; and a check that the substitution x -> x+x^2 carries
   multiplication by 1+x to multiplication by 1+x+x^2 modulo x^q. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
static uint64_t rs = 20261228ULL;
static uint64_t rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static uint64_t mulmod(uint64_t a, uint64_t b, int q){ uint64_t r = 0, mask = q == 64 ? ~0ULL : (1ULL << q) - 1; for (int i = 0; i < q; i++) if ((a >> i) & 1) r ^= b << i; return r & mask; }
static uint64_t subst(uint64_t G, int q){ /* G(x+x^2) mod x^q */
  uint64_t r = 0, p = 1, u = 6 >> 1; /* u = x + x^2 = binary 110 */ u = 6;
  for (int i = 0; i < q; i++){ if ((G >> i) & 1) r ^= p; p = mulmod(p, u, q); }
  return r;
}
int main(void){
  int M1[6] = {0, 2, 3, 6, 10, 18};
  for (int a = 1; a <= 5; a++){
    int q = 1 << a; uint64_t mask = (1ULL << q) - 1, half = 1ULL << (q - 1); int best = q, period_ok = 1;
    #pragma omp parallel num_threads(2)
    { int lb = q, ok = 1;
      #pragma omp for schedule(dynamic, 1 << 14)
      for (uint64_t i = 0; i < half; i++){ uint64_t P = 2 * i + 1; int mx = 0, t;
        for (t = 0; t < q; t++){ int w = __builtin_popcountll(P); if (w > mx){ mx = w; if (mx > lb) break; } P = (P ^ (P << 1) ^ (P << 2)) & mask; }
        if (t == q && P != 2 * i + 1) ok = 0;
        if (mx < lb) lb = mx; }
      #pragma omp critical
      { if (lb < best) best = lb; if (!ok) period_ok = 0; } }
    uint64_t count = 0, smallest = ~0ULL;
    #pragma omp parallel for schedule(dynamic, 1 << 14) reduction(+:count) num_threads(2)
    for (uint64_t i = 0; i < half; i++){ uint64_t P = 2 * i + 1; int mx = 0;
      for (int t = 0; t < q; t++){ int w = __builtin_popcountll(P); if (w > mx){ mx = w; if (mx > best) break; } P = (P ^ (P << 1) ^ (P << 2)) & mask; }
      if (mx == best){ count++;
        #pragma omp critical
        { if (2 * i + 1 < smallest) smallest = 2 * i + 1; } } }
    /* seed 1 and the image of the binomial minimum */
    uint64_t P = 1; int m1 = 0; for (int t = 0; t < q; t++){ int w = __builtin_popcountll(P); if (w > m1) m1 = w; P = (P ^ (P << 1) ^ (P << 2)) & mask; }
    printf("q=%2d | M3(q)=%2d | seeds at the minimum %llu, smallest %llx | q/2=%2d | binomial M(q)=%2d | seed 1 peaks at %d | period %s\n",
           q, best, (unsigned long long)count, (unsigned long long)smallest, q / 2, M1[a], m1, period_ok ? "closed" : "FAILED");
    fflush(stdout);
  }
  long bad = 0, n = 0;
  for (int q = 2; q <= 64; q *= 2) for (int k = 0; k < 20000; k++){ uint64_t mask = q == 64 ? ~0ULL : (1ULL << q) - 1, G = rnd() & mask;
    uint64_t lhs = subst((G ^ (G << 1)) & mask, q), s = subst(G, q), rhs = (s ^ (s << 1) ^ (s << 2)) & mask; n++; if (lhs != rhs) bad++; }
  printf("substitution x -> x+x^2 carries (1+x)G to (1+x+x^2)G(x+x^2): %ld tests, %ld failures\n", n, bad);
  return 0;
}
