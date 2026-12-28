// COBALT1 wave 2: near-miss predictor for H | c_W on a doubled row (2m,2v) of T_eps, H = F, G.
// usage: near eps m v samples seed radius
// Samples uniform rooted words of length 2m and weight 2v; over all 2m rotations takes the cut whose reduced
// combination Z = X -/+ Y is shortest (the tightest cut), puts xi = Z/H and counts words with xi within `radius` of a lattice point of the
// residue class modulo 2 that xi must have if it is integral (origin excluded at equal weights).
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
struct E { ll a, b; };
static inline E mul(E x, E y) { return { x.a*y.a - 2*x.b*y.b, x.a*y.b + x.b*y.a + x.b*y.b }; }
static inline E add(E x, E y) { return { x.a+y.a, x.b+y.b }; }
static inline E sub(E x, E y) { return { x.a-y.a, x.b-y.b }; }
static inline E conj(E x) { return { x.a+x.b, -x.b }; }
static inline ll nrm(E x) { return x.a*x.a + x.a*x.b + 2*x.b*x.b; }
ll binom(int n, int k) { if (k < 0 || k > n) return 0; LL r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return (ll)r; }
int mobius(int d) { int r = 1; for (int p = 2; p * p <= d; p++) if (d % p == 0) { d /= p; if (d % p == 0) return 0; r = -r; } if (d > 1) r = -r; return r; }
int main(int argc, char **argv) {
  int eps = atoi(argv[1]), m = atoi(argv[2]), v = atoi(argv[3]); ll S = atoll(argv[4]); unsigned seed = atoi(argv[5]); double rad = atof(argv[6]);
  E Mel = { -eps, -eps }, Bp[64], Mp[64]; Bp[0] = Mp[0] = E{1,0};
  for (int i = 1; i < 64; i++) { Bp[i] = mul(Bp[i-1], E{0,1}); Mp[i] = mul(Mp[i-1], Mel); }
  E A = Bp[m], Q = Mp[v], H[2] = { sub(A, Q), add(A, Q) }; int n = 2*m, u = 2*v;
  ll P = 0; for (int d = 1; d <= n; d++) if (n % d == 0 && u % d == 0) P += mobius(d) * binom(n/d, u/d); P /= n;
  mt19937_64 rng(seed); vector<int> w(n);
  ll near[2] = {0, 0}, eq = 0; double sa = 0, sb = 0, s2 = 0; double bestZ[2]; bool isnear[2] = {false, false};
  for (ll s = 0; s < S; s++) {
    // uniform word of weight u: Floyd-free simple selection
    int need = u; for (int i = 0; i < n; i++) { int left = n - i; if ((int)(rng() % left) < need) { w[i] = 1; need--; } else w[i] = 0; }
    for (int h = 0; h < 2; h++) { bestZ[h] = 1e300; }
    for (int k = 0; k < n; k++) {
      E cu = {0,0}, cv = {0,0}; int wu = 0;
      for (int i = 0; i < m; i++) if (w[(k+i) % n]) { cu = add(mul(Mel, cu), Bp[i]); wu++; }
      for (int i = 0; i < m; i++) if (w[(k+m+i) % n]) { cv = add(mul(Mel, cv), Bp[i]); }
      E X, Y; if (wu <= v) { X = mul(Mp[v - wu], cu); Y = cv; } else { X = cu; Y = mul(Mp[wu - v], cv); }
      if (k == 0 && wu == v) { eq++; sa += cu.a; sb += cu.b; s2 += (double)nrm(cu); }
      int t = (w[k] + w[(k+m) % n]) & 1, sc = (wu != v) ? 1 : 0; int pa = t, pb = ((sc - t) % 2 + 2) % 2;
      for (int h = 0; h < 2; h++) {
        E Z = h ? sub(X, Y) : add(X, Y); double zz = (double)nrm(Z);
        if (zz < bestZ[h]) { bestZ[h] = zz; E hb = conj(H[h]); double N = (double)nrm(H[h]);
          LL za = (LL)Z.a*hb.a - 2*(LL)Z.b*hb.b, zb = (LL)Z.a*hb.b + (LL)Z.b*hb.a + (LL)Z.b*hb.b;
          double p = (double)za / N, q = (double)zb / N;
          ll a0 = 2 * llround((p - pa) / 2.0) + pa, b0 = 2 * llround((q - pb) / 2.0) + pb; double best = 1e300;
          for (ll a = a0 - 2; a <= a0 + 2; a += 2) for (ll b = b0 - 2; b <= b0 + 2; b += 2) {
            if (wu == v && a == 0 && b == 0) continue;
            double x = p - a, y = q - b, d2 = x*x + x*y + 2*y*y; if (d2 < best) best = d2; }
          isnear[h] = best < rad * rad; }
      }
    }
    for (int h = 0; h < 2; h++) if (isnear[h]) near[h]++;
  }
  double area = 4.0 * sqrt(7.0) / 2.0 / (M_PI * rad * rad);
  double ma = sa / eq, mb = sb / eq, mean2 = ma*ma + ma*mb + 2*mb*mb;
  printf("eps=%+d m=%d v=%d samples=%lld radius=%.2f P=%lld  equal-weight cuts: %.4f of samples; |mean c_U|^2 / mean |c_U|^2 = %.4f\n", eps, m, v, S, rad, P, (double)eq / S, mean2 / (s2 / eq));
  const char *nm[2] = {"F (sum)", "G (difference)"};
  for (int h = 0; h < 2; h++) {
    double N = (double)nrm(H[h]), frac = (double)near[h] / S, pred = (double)P * frac * area / N;
    printf("  %s: N=%.0f near=%lld (%.5f) predicted necklaces %.1f (sampling s.d. %.1f%%) ; uniform %.1f ; predicted ratio %.4f\n", nm[h], N, near[h], frac, pred, near[h] ? 100.0 / sqrt((double)near[h]) : 0.0, (double)P / N, frac * area);
  }
  return 0;
}
