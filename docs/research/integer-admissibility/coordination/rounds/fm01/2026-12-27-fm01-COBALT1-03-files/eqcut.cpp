// COBALT1 wave 2: equal-weight cut only. Samples independent pairs of halves (U,V) of length m, weight v,
// forms xi = (c_U -/+ c_V)/H and, for each lattice point q with N(q) <= 16 of the admissible class
// (q = u_0+v_0 mod tau, q = 0 mod taubar, q != 0), the fraction of pairs with |xi - q| < radius.
// Prediction of the exact pair count at q: K^2 * fraction * (4 covol / (pi radius^2 N(H))) / P(class),
// printed summed over the points of each norm, to set against the histogram of join.cpp.
// Second model: a pair counts near q only if c_U -/+ c_V has the same valuations at tau and taubar as q;
// the class of such lattice points has density 2^-(i+j+2), so the pair is weighted by 2^(i+j) against the class modulo 2.
// usage: eqcut eps m v samples seed radius
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
struct E { ll a, b; };
static inline E mul(E x, E y) { return { x.a*y.a - 2*x.b*y.b, x.a*y.b + x.b*y.a + x.b*y.b }; }
static inline E add(E x, E y) { return { x.a+y.a, x.b+y.b }; }
static inline E sub(E x, E y) { return { x.a-y.a, x.b-y.b }; }
static inline E conj(E x) { return { x.a+x.b, -x.b }; }
static inline ll nrm(E x) { return x.a*x.a + x.a*x.b + 2*x.b*x.b; }
// valuations at tau and at taubar of a nonzero element (capped at 40)
static inline int vt(E z) { int k = 0; while (k < 40 && (z.a & 1) == 0) { z = E{ z.a/2 + z.b, -(z.a/2) }; k++; } return k; }
static inline int vtb(E z) { int k = 0; while (k < 40 && ((z.a + z.b) & 1) == 0) { z = E{ -z.b, (z.a + z.b)/2 }; k++; } return k; }
ll binom(int n, int k) { LL r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return (ll)r; }
int main(int argc, char **argv) {
  int eps = atoi(argv[1]), m = atoi(argv[2]), v = atoi(argv[3]); ll S = atoll(argv[4]); unsigned seed = atoi(argv[5]); double rad = atof(argv[6]);
  E Mel = { -eps, -eps }, Bp[64], Mp[64]; Bp[0] = Mp[0] = E{1,0};
  for (int i = 1; i < 64; i++) { Bp[i] = mul(Bp[i-1], E{0,1}); Mp[i] = mul(Mp[i-1], Mel); }
  E A = Bp[m], Q = Mp[v], H[2] = { sub(A, Q), add(A, Q) }; double K = (double)binom(m, v);
  mt19937_64 rng(seed); map<ll, ll> near[2]; map<ll, double> adel[2]; ll big[2] = {0,0}; double sumn[2] = {0,0};
  auto draw = [&](int &first) { E c = {0,0}; int need = v; for (int i = 0; i < m; i++) { int left = m - i; if ((int)(rng() % left) < need) { if (i == 0) first = 1; c = add(mul(Mel, c), Bp[i]); need--; } } return c; };
  for (ll s = 0; s < S; s++) {
    int fu = 0, fv = 0; E cu = draw(fu), cv = draw(fv); int t = (fu + fv) & 1;
    for (int h = 0; h < 2; h++) {
      E Z = h ? sub(cu, cv) : add(cu, cv); E hb = conj(H[h]); double N = (double)nrm(H[h]);
      LL za = (LL)Z.a*hb.a - 2*(LL)Z.b*hb.b, zb = (LL)Z.a*hb.b + (LL)Z.b*hb.a + (LL)Z.b*hb.b;
      double p = (double)za / N, q = (double)zb / N; sumn[h] += (p*p + p*q + 2*q*q);
      int pa = t, pb = t;  // a = t (mod 2), a + b = 0 (mod 2)
      ll a0 = 2 * llround((p - pa) / 2.0) + pa, b0 = 2 * llround((q - pb) / 2.0) + pb; double best = 1e300; ll ba = 0, bb = 0;
      for (ll a = a0 - 2; a <= a0 + 2; a += 2) for (ll b = b0 - 2; b <= b0 + 2; b += 2) { double x = p - a, y = q - b, d2 = x*x + x*y + 2*y*y; if (d2 < best) { best = d2; ba = a; bb = b; } }
      if (best < rad * rad) { ll nq = ba*ba + ba*bb + 2*bb*bb; near[h][nq]++;
        if (nq > 0 && (Z.a || Z.b)) { E qq = { ba, bb }; int i = vt(qq), j = vtb(qq);
          if (vt(Z) == i && vtb(Z) == j) adel[h][nq] += ldexp(1.0, i + j); } }
    }
  }
  double area = 4.0 * sqrt(7.0) / 2.0 / (M_PI * rad * rad);
  const char *nm[2] = {"F (sum)", "G (difference)"};
  for (int h = 0; h < 2; h++) { double N = (double)nrm(H[h]);
    printf("eps=%+d m=%d v=%d %s N=%.0f samples=%lld radius=%.2f mean N(xi)=%.3f\n   predicted ordered pairs by N(q):", eps, m, v, nm[h], N, S, rad, sumn[h] / S);
    double tot = 0; int shown = 0;
    for (auto &pr : near[h]) { double pred = K * K * ((double)pr.second / S) * area / N; if (pr.first > 0) tot += pred; if (shown++ < 12) printf(" %lld:%.0f", pr.first, pred); }
    printf("\n   total predicted with q != 0: %.0f ; weight the model would put at q = 0: %.0f\n", tot, near[h].count(0) ? K * K * ((double)near[h][0] / S) * area / N : 0.0);
    double tot2 = 0; shown = 0; printf("   with matching valuations at both primes over 2, by N(q):");
    for (auto &pr : adel[h]) { double pred = K * K * (pr.second / S) * area / N; tot2 += pred; if (shown++ < 12) printf(" %lld:%.0f", pr.first, pred); }
    printf("\n   total with matching valuations: %.0f\n", tot2); }
  return 0;
}
