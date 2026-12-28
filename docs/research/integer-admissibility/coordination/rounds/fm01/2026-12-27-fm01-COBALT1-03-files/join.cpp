// COBALT1 wave 2: exact join on a doubled row (2m,2v) of T_eps on Z[tau], tau^2 = tau-2.
// usage: join eps m v [detail]
#include <bits/stdc++.h>
using namespace std;
typedef long long ll; typedef __int128 LL;
struct E { ll a, b; };
static inline E mul(E x, E y) { return { x.a*y.a - 2*x.b*y.b, x.a*y.b + x.b*y.a + x.b*y.b }; }
static inline E add(E x, E y) { return { x.a+y.a, x.b+y.b }; }
static inline E sub(E x, E y) { return { x.a-y.a, x.b-y.b }; }
static inline E conj(E x) { return { x.a+x.b, -x.b }; }
static inline ll nrm(E x) { return x.a*x.a + x.a*x.b + 2*x.b*x.b; }
static inline ll md(LL x, ll N) { ll r = (ll)(x % N); return r < 0 ? r + N : r; }
struct Mod { ll N; E hbar;  // key of x modulo H
  unsigned long long key(E x) const {
    LL a = (LL)x.a*hbar.a - 2*(LL)x.b*hbar.b, b = (LL)x.a*hbar.b + (LL)x.b*hbar.a + (LL)x.b*hbar.b;
    return ((unsigned long long)md(a, N) << 32) | (unsigned long long)md(b, N); }
  bool divides(E x, E &q) const {
    LL a = (LL)x.a*hbar.a - 2*(LL)x.b*hbar.b, b = (LL)x.a*hbar.b + (LL)x.b*hbar.a + (LL)x.b*hbar.b;
    if (a % N || b % N) return false; q = { (ll)(a / N), (ll)(b / N) }; return true; } };
int m, v, eps; E Bp[64], Mp[64]; E Mel;
vector<vector<E>> half;   // half[w] = c_U for every U of length m and weight w
void dfs(int i, int w, E c) {
  if (w > 2*v) return;
  if (i == m) { half[w].push_back(c); return; }
  dfs(i+1, w, c);
  dfs(i+1, w+1, add(mul(Mel, c), Bp[i]));
}
ll binom(int n, int k) { if (k < 0 || k > n) return 0; LL r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return (ll)r; }
int mobius(int d) { int r = 1; for (int p = 2; p * p <= d; p++) if (d % p == 0) { d /= p; if (d % p == 0) return 0; r = -r; } if (d > 1) r = -r; return r; }
int main(int argc, char **argv) {
  eps = atoi(argv[1]); m = atoi(argv[2]); v = atoi(argv[3]); bool detail = argc > 4;
  Mel = { -eps, -eps }; Bp[0] = {1,0}; Mp[0] = {1,0};
  for (int i = 1; i < 64; i++) { Bp[i] = mul(Bp[i-1], E{0,1}); Mp[i] = mul(Mp[i-1], Mel); }
  E A = Bp[m], Q = Mp[v], F = sub(A, Q), G = add(A, Q); int n = 2*m, u = 2*v;
  ll P = 0; for (int d = 1; d <= n; d++) if (n % d == 0 && u % d == 0) P += mobius(d) * binom(n/d, u/d); P /= n;
  half.assign(2*v+1, {}); dfs(0, 0, E{0,0});
  printf("eps=%+d m=%d v=%d  N(F)=%lld N(G)=%lld  primitive necklaces P=%lld  halves of weight v: %zu\n", eps, m, v, nrm(F), nrm(G), P, half[v].size());
  const char *nm[2] = {"F","G"};
  for (int h = 0; h < 2; h++) {
    E H = h ? G : F; Mod mo{ nrm(H), conj(H) };
    // all cuts: H | M^{2v-w} c_U + A c_V
    unsigned long long rooted = 0;
    for (int w = 0; w <= 2*v; w++) {
      int w2 = 2*v - w; if (w > m || w2 > m) continue;
      vector<unsigned long long> X, Y; X.reserve(half[w].size()); Y.reserve(half[w2].size());
      // reduce c modulo N(H) coordinatewise before the large multiplications
      E mw = Mp[w2];
      for (auto &c : half[w]) { E r = { md((LL)c.a, mo.N), md((LL)c.b, mo.N) }; E mr = { md((LL)mw.a, mo.N), md((LL)mw.b, mo.N) };
        LL a = (LL)r.a*mr.a - 2*(LL)r.b*mr.b, b = (LL)r.a*mr.b + (LL)r.b*mr.a + (LL)r.b*mr.b; X.push_back(mo.key(E{ md(a, mo.N), md(b, mo.N) })); }
      E Ar = { md((LL)A.a, mo.N), md((LL)A.b, mo.N) };
      for (auto &c : half[w2]) { E r = { md((LL)c.a, mo.N), md((LL)c.b, mo.N) };
        LL a = (LL)r.a*Ar.a - 2*(LL)r.b*Ar.b, b = (LL)r.a*Ar.b + (LL)r.b*Ar.a + (LL)r.b*Ar.b; Y.push_back(mo.key(E{ md(-a, mo.N), md(-b, mo.N) })); }
      sort(X.begin(), X.end()); sort(Y.begin(), Y.end());
      size_t i = 0, j = 0;
      while (i < X.size() && j < Y.size()) {
        if (X[i] < Y[j]) i++; else if (X[i] > Y[j]) j++;
        else { size_t i2 = i, j2 = j; while (i2 < X.size() && X[i2] == X[i]) i2++; while (j2 < Y.size() && Y[j2] == Y[j]) j2++;
          rooted += (unsigned long long)(i2 - i) * (j2 - j); i = i2; j = j2; }
      }
    }
    // proper powers: W = P^k, primitive P of length d, k = n/d; c_W = c_P * sum_{i<k} A_P^i Q_P^{k-1-i}
    unsigned long long powers = 0;
    for (int d = 1; d < n; d++) if (n % d == 0) { int k = n / d; if (u % k) continue; int wp = u / k;
      E Ap = Bp[d], Qp = Mp[wp]; E S = {0,0};
      { // S modulo N(H)
        vector<E> ap(k), qp(k); ap[0] = qp[0] = E{1,0};
        auto mm = [&](E x, E y) { LL a = (LL)x.a*y.a - 2*(LL)x.b*y.b, b = (LL)x.a*y.b + (LL)x.b*y.a + (LL)x.b*y.b; return E{ md(a, mo.N), md(b, mo.N) }; };
        E Apr = { md((LL)Ap.a, mo.N), md((LL)Ap.b, mo.N) }, Qpr = { md((LL)Qp.a, mo.N), md((LL)Qp.b, mo.N) };
        for (int i = 1; i < k; i++) { ap[i] = mm(ap[i-1], Apr); qp[i] = mm(qp[i-1], Qpr); }
        for (int i = 0; i < k; i++) { E t = mm(ap[i], qp[k-1-i]); S = { (S.a + t.a) % mo.N, (S.b + t.b) % mo.N }; }
        for (unsigned long long wd = 0; wd < (1ULL << d); wd++) {
          if (__builtin_popcountll(wd) != wp) continue;
          bool prim = true;
          for (int e = 1; e < d && prim; e++) if (d % e == 0) { unsigned long long mask = (1ULL << d) - 1, rot = ((wd >> e) | (wd << (d - e))) & mask; if (rot == wd) prim = false; }
          if (!prim) continue;
          E c = {0,0}; E Mr = { md((LL)Mel.a, mo.N), md((LL)Mel.b, mo.N) };
          for (int i = 0; i < d; i++) if ((wd >> i) & 1) { c = mm(Mr, c); E bi = { md((LL)Bp[i].a, mo.N), md((LL)Bp[i].b, mo.N) }; c = { (c.a + bi.a) % mo.N, (c.b + bi.b) % mo.N }; }
          E t = mm(c, S);
          if (mo.key(t) == 0) powers++;
        }
      }
    }
    unsigned long long prim = rooted - powers;
    printf("  %s: rooted words with %s | c_W: %llu ; proper powers among them: %llu ; primitive necklaces: %llu (rem %llu) ; uniform P/N: %.2f ; ratio %.4f\n",
           nm[h], nm[h], rooted, powers, prim / n, prim % n, (double)P / mo.N, (double)(prim / n) * mo.N / P);
    // equal-weight cut: F | c_U + c_V ; G | c_U - c_V ; exact quotients
    vector<E> &hv = half[v]; size_t K = hv.size();
    vector<pair<unsigned long long, unsigned>> kx(K), ky(K);
    for (size_t i = 0; i < K; i++) { kx[i] = { mo.key(hv[i]), (unsigned)i }; E y = h ? hv[i] : E{ -hv[i].a, -hv[i].b }; ky[i] = { mo.key(y), (unsigned)i }; }
    sort(kx.begin(), kx.end()); sort(ky.begin(), ky.end());
    map<ll, unsigned long long> hist; unsigned long long pairs = 0, diag = 0; size_t i = 0, j = 0;
    while (i < K && j < K) {
      if (kx[i].first < ky[j].first) i++; else if (kx[i].first > ky[j].first) j++;
      else { size_t i2 = i, j2 = j; while (i2 < K && kx[i2].first == kx[i].first) i2++; while (j2 < K && ky[j2].first == ky[j].first) j2++;
        for (size_t x = i; x < i2; x++) for (size_t y = j; y < j2; y++) {
          if (h && kx[x].second == ky[y].second) { diag++; continue; }
          E cu = hv[kx[x].second], cv = hv[ky[y].second]; E s = h ? sub(cu, cv) : add(cu, cv); E q;
          if (!mo.divides(s, q)) { fprintf(stderr, "key mismatch\n"); return 1; }
          pairs++; hist[nrm(q)]++; }
        i = i2; j = j2; }
    }
    printf("  %s, equal cut, %s event: ordered pairs %llu (diagonal removed: %llu) ; uniform K^2/N: %.1f ; ratio %.4f\n    N(q): count:", nm[h], h ? "difference" : "sum", pairs, diag, (double)K * K / mo.N, (double)pairs * mo.N / ((double)K * K));
    int shown = 0; for (auto &pr : hist) { if (shown++ < 14) printf(" %lld:%llu", pr.first, pr.second); } if (hist.size() > 14) printf(" ... (%zu values, largest %lld)", hist.size(), hist.rbegin()->first); printf("\n");
    if (detail) { // quantiles of N(c_U)/N(H)
      vector<double> r(K); for (size_t t = 0; t < K; t++) r[t] = (double)nrm(hv[t]) / mo.N; sort(r.begin(), r.end());
      printf("    N(c_U)/N(%s) quantiles 1%%,10%%,25%%,50%%,75%%,90%%,99%%: %.3f %.3f %.3f %.3f %.3f %.3f %.3f\n", nm[h], r[K/100], r[K/10], r[K/4], r[K/2], r[3*K/4], r[9*K/10], r[99*K/100]);
    }
  }
  return 0;
}
