// FM01 COBALT1/04. Square-root tower: every cycle all of whose points have real height at most Y.
// usage: sq2peak Y blo bhi     (bhi = -1: to the last b that can occur)
// The least point of a cycle is odd (an even step lowers the height). Every odd strip point z0 = a + b*pi
// with a + b*sqrt2 <= Y is followed forward until it returns (a cycle with least point z0), falls strictly
// below z0 (z0 is not a least point), or passes Y. Strip membership and "below z0" are decided in integers.
#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef long long ll; typedef __int128 LL; typedef long double ld;
static inline bool instrip(ll a, ll b) { // -1 <= a - b sqrt2 <= 1/sqrt2
  LL A = a, B = b; return (A + 1) * (A + 1) >= 2 * B * B && 2 * A * A <= (2 * B + 1) * (2 * B + 1); }
static inline bool below(ll a, ll b, ll a0, ll b0) { // a + b sqrt2 < a0 + b0 sqrt2
  LL da = (LL)a - a0, db = (LL)b - b0;
  if (da >= 0 && db >= 0) return false;
  if (da <= 0 && db <= 0) return true;
  if (da > 0) return da * da < 2 * db * db;
  return da * da > 2 * db * db; }
int main(int argc, char** argv) {
  ld Y = strtold(argv[1], 0); ll lo = atoll(argv[2]), hi = atoll(argv[3]); const ld r2 = sqrtl(2.0L);
  if (hi < 0) hi = (ll)(Y / r2 / 2) + 3;
  ll ncand = 0, nret = 0, nnot = 0, npeak = 0, nsteps = 0; int maxk = 0; const double dY = (double)Y, dr2 = (double)r2;
  for (ll b0 = lo; b0 < hi; b0++) {
    ll c = (ll)floorl(b0 * r2);
    for (ll a0 = c - 2; a0 <= c + 2; a0++) {
      if (a0 < 1 || !(a0 & 1) || !instrip(a0, b0)) continue;
      if ((ld)a0 + b0 * r2 > Y) continue;
      ncand++; ll a = a0, b = b0; int k = 0; double s0 = a0 + b0 * dr2;
      for (;;) {
        if (a & 1) { ll na = a + b, nb = (a + 1) / 2 + b; a = na; b = nb; } else { ll na = b, nb = a / 2; a = na; b = nb; }
        k++; nsteps++;
        if (a == a0 && b == b0) { nret++; printf("cycle length %d least point %lld %lld\n", k, a0, b0); break; }
        double s = a + b * dr2;
        if (s > dY * (1 + 1e-12)) { if ((ld)a + b * r2 > Y) { npeak++; break; } }
        else if (s > dY * (1 - 1e-12)) { if ((ld)a + b * r2 > Y) { npeak++; break; } }
        if (s < s0 * (1 + 1e-12) && below(a, b, a0, b0)) { nnot++; break; }
      }
      if (k > maxk) maxk = k;
    }
  }
  printf("Y %.0Lf b [%lld,%lld) candidates %lld return %lld notleast %lld peak %lld steps %lld maxk %d\n", Y, lo, hi, ncand, nret, nnot, npeak, nsteps, maxk);
  return 0;
}
