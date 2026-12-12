/* Exhaustive row enumeration for the carry-free laboratory, m = x^2 + x + 1 over F_2[x].
 * Row (n,u) = (2u,u): D = x^n + m^u, rho_W = sum_j x^{p_j} m^{u-1-j}; counts words with D | rho_W,
 * the primitive ones among them, and the number of distinct residues attained.
 * Usage: ff_rows U   (U <= 16)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t pmul(uint64_t a, uint64_t b) {
  uint64_t r = 0;
  while (b) { if (b & 1) r ^= a; a <<= 1; b >>= 1; }
  return r;
}
static int deg(uint64_t a) { return 63 - __builtin_clzll(a); }
static uint64_t pmod(uint64_t a, uint64_t d) {
  int dd = deg(d);
  while (a && deg(a) >= dd) a ^= d << (deg(a) - dd);
  return a;
}
static int primitive(uint64_t w, int n) {
  uint64_t mask = (n == 64) ? ~0ULL : ((1ULL << n) - 1);
  for (int d = 1; d <= n / 2; d++)
    if (n % d == 0 && (((w >> d) | (w << (n - d))) & mask) == w) return 0;
  return 1;
}

int main(int argc, char **argv) {
  int u = atoi(argv[1]), n = 2 * u;
  if (u < 2 || u > 16) return 2;
  uint64_t mp[20]; mp[0] = 1;
  for (int k = 1; k <= u; k++) mp[k] = pmul(mp[k - 1], 7);
  uint64_t D = (1ULL << n) ^ mp[u];
  int dD = deg(D);
  static uint32_t tab[32][16];
  for (int p = 0; p < n; p++)
    for (int k = 0; k < u; k++) tab[p][k] = (uint32_t)pmod(pmul(1ULL << p, mp[k]), D);
  uint8_t *seen = calloc((size_t)1 << dD, 1);
  uint64_t total = 0, zero = 0, prim = 0, hit = 0;
  uint64_t w = (1ULL << u) - 1, limit = 1ULL << n;
  while (w < limit) {
    uint32_t r = 0; int j = 0; uint64_t t = w;
    while (t) { int p = __builtin_ctzll(t); r ^= tab[p][u - 1 - j]; j++; t &= t - 1; }
    total++;
    if (!seen[r]) { seen[r] = 1; hit++; }
    if (r == 0) { zero++; if (primitive(w, n)) prim++; }
    uint64_t c = w & -w, rr = w + c;           /* next word with the same number of ones */
    w = (((rr ^ w) >> 2) / c) | rr;
  }
  printf("%d %d %d %llu %.2f %llu %llu %llu %llu/%llu\n", u, n, dD, (unsigned long long)total,
         (double)total / (double)(1ULL << dD), (unsigned long long)zero, (unsigned long long)prim,
         (unsigned long long)(prim / n), (unsigned long long)hit, (unsigned long long)(1ULL << dD));
  return 0;
}
