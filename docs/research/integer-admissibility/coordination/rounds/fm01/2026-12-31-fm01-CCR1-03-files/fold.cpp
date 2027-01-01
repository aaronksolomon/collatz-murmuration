// CCR1/03 run 3: the signed first-return difference s = a - b from (0,1), by forward propagation of
// signed mass on states folded by the exchange of the two paths. Written from CCR1/03's derivation;
// GORGE2's signed.cpp was not opened. Long double arithmetic: a computation, not a certificate.
// Usage: fold GO ZO STEPS
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <map>
#include <utility>
#include <vector>

namespace {

int64_t GO, ZO, ZW;

int64_t pow3(int64_t k) {
  int64_t r = 1;
  for (int64_t i = 0; i < k; ++i) r *= 3;
  return r;
}
struct St {
  int64_t g, z;
};
St step(int64_t g, int64_t z, int64_t e) {
  int64_t f = e ^ (((z % 2) + 2) % 2);
  int64_t g2 = g + f - e;
  int64_t dh = (g >= 1) ? f : (g <= -1 ? e : (e > f ? e : f));
  int64_t num = pow3(dh) * z + pow3(g2 < 0 ? -g2 : 0) * f - pow3(g2 > 0 ? g2 : 0) * e;
  return {g2, num / 2};
}
// Canonical representative under (g,z) -> (-g,-z): g>0, or g=0 and z>=0. Returns sign +1 or -1.
int fold(St& s) {
  if (s.g > 0 || (s.g == 0 && s.z >= 0)) return 1;
  s.g = -s.g;
  s.z = -s.z;
  return -1;
}
bool inside(const St& s) { return s.g >= -GO && s.g <= GO && s.z >= -ZO && s.z <= ZO; }
int64_t idx(const St& s) { return (s.g + GO) * ZW + (s.z + ZO); }

}  // namespace

int main(int argc, char** argv) {
  if (argc != 4) {
    std::fprintf(stderr, "usage: fold GO ZO STEPS\n");
    return 1;
  }
  GO = std::atoll(argv[1]);
  ZO = std::atoll(argv[2]);
  int steps = std::atoi(argv[3]);
  ZW = 2 * ZO + 1;
  int64_t n = (2 * GO + 1) * ZW;
  std::vector<long double> mu(n, 0), nu(n, 0);
  std::map<std::pair<int64_t, int64_t>, long double> exits;  // net signed exit mass per folded class
  long double payoff = 0, fused = 0, exit_gross = 0;
  // One mandatory step from (0,1).
  auto send = [&](St t, long double w, std::vector<long double>& to) {
    int sg = fold(t);
    w *= sg;
    if (t.g == 0 && t.z == 1) {
      payoff += w;  // folded sign: +1 is a first positive, -1 a first negative
    } else if (t.g == 0 && t.z == 0) {
      fused += std::fabs(w);
    } else if (!inside(t)) {
      exits[{t.g, t.z}] += w;
      exit_gross += std::fabs(w);
    } else {
      to[idx(t)] += w;
    }
  };
  send(step(0, 1, 0), 0.5L, mu);
  send(step(0, 1, 1), 0.5L, mu);
  for (int k = 1; k < steps; ++k) {
    std::fill(nu.begin(), nu.end(), 0.0L);
    for (int64_t g = 0; g <= GO; ++g)
      for (int64_t z = (g == 0 ? 0 : -ZO); z <= ZO; ++z) {
        long double w = mu[idx({g, z})];
        if (w == 0) continue;
        send(step(g, z, 0), w / 2, nu);
        send(step(g, z, 1), w / 2, nu);
      }
    mu.swap(nu);
  }
  long double inside_abs = 0;
  for (long double w : mu) inside_abs += std::fabs(w);
  long double exit_net_abs = 0;
  for (auto& kv : exits) exit_net_abs += std::fabs(kv.second);
  std::printf("box GO %lld ZO %lld steps %d (the first is the mandatory step)\n", (long long)GO, (long long)ZO,
              steps);
  std::printf("collected signed payoff %.12Lf\n", payoff);
  std::printf("unfinished inside, absolute %.3Le\n", inside_abs);
  std::printf("exit mass: gross %.9Lf, net over folded classes %.9Lf, classes %zu\n", exit_gross, exit_net_abs,
              exits.size());
  std::printf("s in [%.6Lf, %.6Lf]\n", payoff - inside_abs - exit_net_abs, payoff + inside_abs + exit_net_abs);
  return 0;
}
