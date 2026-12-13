/* Carry-free laboratory, m = x^2 + x + 1 over F_2[x]: exact number Z(u) of rooted words on
 * row (n,u) = (2u,u) with D | rho_W, by meet in the middle. A word is split into its first
 * and last u steps; with a odd steps in the first half,
 *   rho_W = sum_{j<a} x^{p_j} m^{u-1-j}  +  sum_{j'<u-a} x^{u+q_j'} m^{u-a-1-j'}   (char 2),
 * so W is a zero word exactly when the two half-sums agree modulo D.
 * Usage: ff_mitm U   (2 <= U <= 30; memory about 16 * C(U, U/2) bytes)
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;

static int deg128(u128 a) { int d = -1; while (a) { d++; a >>= 1; } return d; }
static u128 pmul(u128 a, u128 b) { u128 r = 0; while (b) { if (b & 1) r ^= a; a <<= 1; b >>= 1; } return r; }
static uint64_t pmod(u128 a, u128 d) {
  int dd = deg128(d), da;
  while ((da = deg128(a)) >= dd) a ^= d << (da - dd);
  return (uint64_t)a;
}
static int cmp(const void *p, const void *q) {
  uint64_t a = *(const uint64_t *)p, b = *(const uint64_t *)q;
  return a < b ? -1 : a > b;
}
static uint64_t X[64][32];

static uint64_t fill(uint64_t *out, int u, int ones, int offset, int top) {
  /* all subsets of {0..u-1} with `ones` elements; j-th element p contributes X[offset+p][top-j] */
  uint64_t cnt = 0;
  if (ones == 0) { out[0] = 0; return 1; }
  uint64_t w = (1ULL << ones) - 1, limit = 1ULL << u;
  while (w < limit) {
    uint64_t r = 0, t = w; int j = 0;
    while (t) { int p = __builtin_ctzll(t); r ^= X[offset + p][top - j]; j++; t &= t - 1; }
    out[cnt++] = r;
    uint64_t c = w & -w, rr = w + c;
    w = (((rr ^ w) >> 2) / c) | rr;
  }
  return cnt;
}

int main(int argc, char **argv) {
  int u = atoi(argv[1]), n = 2 * u;
  if (u < 2 || u > 30) return 2;
  u128 mp[32]; mp[0] = 1;
  for (int k = 1; k <= u; k++) mp[k] = pmul(mp[k - 1], 7);
  u128 D = ((u128)1 << n) ^ mp[u];
  int dD = deg128(D);
  for (int p = 0; p < n; p++)
    for (int e = 0; e < u; e++) X[p][e] = pmod(pmul((u128)1 << p, mp[e]), D);
  uint64_t maxc = 1;
  for (int i = 1; i <= u / 2; i++) maxc = maxc * (uint64_t)(u - i + 1) / (uint64_t)i;
  uint64_t *L = malloc(maxc * 8), *R = malloc(maxc * 8);
  if (!L || !R) return 3;
  unsigned long long zero = 0, total = 0;
  for (int a = 0; a <= u; a++) {
    int b = u - a;
    uint64_t nl = fill(L, u, a, 0, u - 1);
    uint64_t nr = fill(R, u, b, u, b - 1);
    total += (unsigned long long)nl * nr;
    qsort(L, nl, 8, cmp); qsort(R, nr, 8, cmp);
    uint64_t i = 0, j = 0;
    while (i < nl && j < nr) {
      if (L[i] < R[j]) i++;
      else if (L[i] > R[j]) j++;
      else {
        uint64_t v = L[i], ci = 0, cj = 0;
        while (i < nl && L[i] == v) { i++; ci++; }
        while (j < nr && R[j] == v) { j++; cj++; }
        zero += (unsigned long long)ci * cj;
      }
    }
  }
  printf("%d %d %d %llu %llu\n", u, n, dD, total, zero);
  return 0;
}
