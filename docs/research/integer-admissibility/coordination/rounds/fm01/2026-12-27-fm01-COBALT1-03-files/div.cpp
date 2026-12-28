// COBALT1 wave 2 run 8: equal-weight pairs with d | c_U -/+ c_V for every divisor d of a rational integer g.
// usage: div eps m v g   (eps=+1: difference event, U != V; eps=-1: sum event, all ordered pairs)
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
struct E { ll a, b; };
static inline E mul(E x, E y) { return { x.a*y.a - 2*x.b*y.b, x.a*y.b + x.b*y.a + x.b*y.b }; }
static inline E add(E x, E y) { return { x.a+y.a, x.b+y.b }; }
int m, v; E Bp[64], Mel; vector<E> half;
void dfs(int i, int w, E c) { if (w > v || w + (m - i) < v) return; if (i == m) { half.push_back(c); return; } dfs(i+1, w, c); dfs(i+1, w+1, add(mul(Mel, c), Bp[i])); }
int main(int argc, char **argv) {
  int eps = atoi(argv[1]); m = atoi(argv[2]); v = atoi(argv[3]); ll g = atoll(argv[4]);
  Mel = { -eps, -eps }; Bp[0] = {1,0}; for (int i = 1; i < 64; i++) Bp[i] = mul(Bp[i-1], E{0,1});
  dfs(0, 0, E{0,0}); double K = half.size();
  long double sa = 0, sb = 0, s2 = 0; for (auto &c : half) { sa += c.a; sb += c.b; s2 += (long double)c.a*c.a + (long double)c.a*c.b + 2.0L*c.b*c.b; }
  long double mean2 = (sa/K)*(sa/K) + (sa/K)*(sb/K) + 2*(sb/K)*(sb/K), msq = s2 / K;
  printf("eps=%+d m=%d v=%d K=%.0f  mean N(c_U)=%.4Lg  N(mean c_U)=%.4Lg  %s event\n", eps, m, v, K, msq, mean2, eps == 1 ? "difference" : "sum");
  for (ll d = 2; d <= g; d++) if (g % d == 0) {
    vector<unsigned long long> key(half.size());
    for (size_t i = 0; i < half.size(); i++) { ll a = ((half[i].a % d) + d) % d, b = ((half[i].b % d) + d) % d; key[i] = (unsigned long long)a * d + b; }
    unordered_map<unsigned long long, unsigned> cnt; cnt.reserve(half.size() * 2);
    for (auto k : key) cnt[k]++;
    long double pairs = 0;
    if (eps == 1) { for (auto &pr : cnt) pairs += (long double)pr.second * (pr.second - 1); }
    else { for (auto &pr : cnt) { ll a = pr.first / d, b = pr.first % d; unsigned long long nk = (unsigned long long)((d - a) % d) * d + (d - b) % d; auto it = cnt.find(nk); if (it != cnt.end()) pairs += (long double)pr.second * it->second; } }
    long double unif = eps == 1 ? K * (K - 1) / ((long double)d * d) : K * K / ((long double)d * d);
    long double meanxi = (eps == 1 ? 2 * msq - 2 * mean2 : 2 * msq + 2 * mean2) / ((long double)d * d);
    printf("  d=%lld norm %lld: pairs %.0Lf ; uniform %.1Lf ; ratio %.4Lf ; mean N(xi) %.4Lg ; classes occupied %zu of %lld\n", d, d * d, pairs, unif, pairs / unif, meanxi, cnt.size(), d * d);
  }
  return 0;
}
