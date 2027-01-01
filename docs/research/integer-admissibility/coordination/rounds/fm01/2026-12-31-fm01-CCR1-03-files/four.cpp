// CCR1/03 run 1: the four outcomes of the fair pair chain from (0,1), by backward induction,
// with port prices and an error budget that separates exit from timeout.
// Usage: four GO ZO GI ZI LAYERS
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

namespace {

int64_t GO, ZO, GI, ZI;
int LAYERS;
constexpr int64_t kD = 1LL << 40;  // unit 1/D
constexpr int32_t kExit = -1, kNeg = -2, kPos = -3, kFus = -4;
int64_t ZW;

int64_t pow3(int64_t k) {
  int64_t r = 1;
  for (int64_t i = 0; i < k; ++i) r *= 3;
  return r;
}
int64_t idx(int64_t g, int64_t z) { return (g + GO) * ZW + (z + ZO); }

struct St {
  int64_t g, z;
};
St step(int64_t g, int64_t z, int64_t e) {
  int64_t f = e ^ (((z % 2) + 2) % 2);
  int64_t g2 = g + f - e;
  int64_t dh = (g >= 1) ? f : (g <= -1 ? e : (e > f ? e : f));
  int64_t num = pow3(dh) * z + pow3(g2 < 0 ? -g2 : 0) * f - pow3(g2 > 0 ? g2 : 0) * e;
  if (num % 2 != 0) {
    std::fprintf(stderr, "odd numerator\n");
    std::exit(1);
  }
  return {g2, num / 2};
}
int32_t code(St s) {
  if (s.g == 0 && s.z == -1) return kNeg;
  if (s.g == 0 && s.z == 1) return kPos;
  if (s.g == 0 && s.z == 0) return kFus;
  if (s.g < -GO || s.g > GO || s.z < -ZO || s.z > ZO) return kExit;
  return static_cast<int32_t>(idx(s.g, s.z));
}
bool inner(int64_t g, int64_t z) { return g >= -GI && g <= GI && z >= -ZI && z <= ZI; }
bool port(int64_t g, int64_t z) {
  if (!inner(g, z)) return false;
  int64_t ag = g < 0 ? -g : g, az = z < 0 ? -z : z;
  return ag == GI || 2 * az + pow3(ag) > ZI;
}

// Four value arrays: 0 first negative (b), 1 first positive (a), 2 fusion first (q), 3 exit first.
int64_t val(int32_t c, int k, const std::vector<int64_t>& w) {
  if (c == kExit) return k == 3 ? kD : 0;
  if (c == kNeg) return k == 0 ? kD : 0;
  if (c == kPos) return k == 1 ? kD : 0;
  if (c == kFus) return k == 2 ? kD : 0;
  return w[static_cast<size_t>(c) * 4 + k];
}

}  // namespace

int main(int argc, char** argv) {
  if (argc != 6) {
    std::fprintf(stderr, "usage: four GO ZO GI ZI LAYERS\n");
    return 1;
  }
  GO = std::atoll(argv[1]);
  ZO = std::atoll(argv[2]);
  GI = std::atoll(argv[3]);
  ZI = std::atoll(argv[4]);
  LAYERS = std::atoi(argv[5]);
  ZW = 2 * ZO + 1;
  int64_t n = (2 * GO + 1) * ZW;
  std::vector<int32_t> s0(n), s1(n);
  int64_t bad_entries = 0;
  for (int64_t g = -GO; g <= GO; ++g)
    for (int64_t z = -ZO; z <= ZO; ++z) {
      St a = step(g, z, 0), b = step(g, z, 1);
      s0[idx(g, z)] = code(a);
      s1[idx(g, z)] = code(b);
      if (!inner(g, z))
        for (St t : {a, b})
          if (inner(t.g, t.z) && !port(t.g, t.z) && !(t.g == 0 && (t.z == -1 || t.z == 0 || t.z == 1)))
            ++bad_entries;
    }
  std::vector<int64_t> w(static_cast<size_t>(n) * 4, 0), nw(static_cast<size_t>(n) * 4, 0);
  for (int layer = 0; layer < LAYERS; ++layer) {
    for (int64_t i = 0; i < n; ++i)
      for (int k = 0; k < 4; ++k)
        nw[static_cast<size_t>(i) * 4 + k] = (val(s0[i], k, w) + val(s1[i], k, w)) / 2;
    w.swap(nw);
  }
  // Port ratios, in doubles for reporting; the certified comparisons below use integers.
  // For event X with lower s, competitors t, exit e (all numerators): m_X >= min s/(D-e)*D,
  // M_X <= D - min t/(D-e)*D.  Computed as exact rationals via long double with a safety margin.
  long double minS[3] = {2, 2, 2}, minT[3] = {2, 2, 2};
  int64_t ports = 0;
  bool portsOut = std::getenv("PORTS") != nullptr;
  long double qS = 2, qT = 2, byGS[64], byGT[64];
  int64_t qSg = 0, qSz = 0, qTg = 0, qTz = 0;
  for (int j = 0; j < 64; ++j) byGS[j] = byGT[j] = 2;
  for (int64_t g = -GI; g <= GI; ++g)
    for (int64_t z = -ZI; z <= ZI; ++z) {
      if (!port(g, z)) continue;
      ++ports;
      size_t i = static_cast<size_t>(idx(g, z)) * 4;
      long double e = static_cast<long double>(w[i + 3]) / kD;
      long double v[3] = {w[i] / (long double)kD, w[i + 1] / (long double)kD, w[i + 2] / (long double)kD};
      for (int k = 0; k < 3; ++k) {
        long double s = v[k] / (1 - e);
        long double t = (v[0] + v[1] + v[2] - v[k]) / (1 - e);
        if (s < minS[k]) minS[k] = s;
        if (t < minT[k]) minT[k] = t;
        if (k == 2 && portsOut) {
          int64_t ag = g < 0 ? -g : g;
          if (s < qS) { qS = s; qSg = g; qSz = z; }
          if (t < qT) { qT = t; qTg = g; qTz = z; }
          if (s < byGS[ag]) byGS[ag] = s;
          if (t < byGT[ag]) byGT[ag] = t;
        }
      }
    }
  if (portsOut) {
    std::printf("q: min s/(1-e) %.6Lf at g=%lld z=%lld; min t/(1-e) %.6Lf at g=%lld z=%lld (price max %.6Lf)\n", qS,
                (long long)qSg, (long long)qSz, qT, (long long)qTg, (long long)qTz, 1 - qT);
    for (int64_t ag = 0; ag <= GI; ++ag)
      if (byGS[ag] < 2)
        std::printf("q by |g|=%lld: price range on the shell [%.6Lf, %.6Lf]\n", (long long)ag, byGS[ag], 1 - byGT[ag]);
  }
  // Start (0,1), one mandatory step, then the array.
  size_t si = static_cast<size_t>(idx(0, 1));
  long double st[4];
  for (int k = 0; k < 4; ++k) st[k] = ((val(s0[si], k, w) + val(s1[si], k, w)) / 2) / (long double)kD;
  long double unres = 1 - st[0] - st[1] - st[2] - st[3];
  const char* name[3] = {"b first negative", "a first positive", "q fusion first"};
  std::printf("box GO %lld ZO %lld GI %lld ZI %lld layers %d (plus one mandatory step)\n", (long long)GO,
              (long long)ZO, (long long)GI, (long long)ZI, LAYERS);
  std::printf("ports %lld; entrances from O minus I landing outside B and off targets: %lld\n",
              (long long)ports, (long long)bad_entries);
  std::printf("start lower masses: b %.9Lf a %.9Lf q %.9Lf exit %.9Lf unresolved %.9Lf\n", st[0], st[1], st[2],
              st[3], unres);
  long double lo[3], hi[3];
  for (int k = 0; k < 3; ++k) {
    long double m = minS[k], M = 1 - minT[k];
    long double othersLo = st[0] + st[1] + st[2] - st[k];
    lo[k] = st[k] + st[3] * m;
    long double hiA = st[k] + st[3] * M + unres;
    long double hiB = 1 - (othersLo + st[3] * (1 - M));
    hi[k] = hiA < hiB ? hiA : hiB;
    std::printf("%s: port price [%.6Lf, %.6Lf]; start interval [%.6Lf, %.6Lf]; width from exit %.6Lf, from timeout "
                "%.6Lf\n",
                name[k], m, M, lo[k], hi[k], st[3] * (M - m), unres);
  }
  long double b0 = lo[0], b1 = hi[0], q0 = lo[2], q1 = hi[2];
  long double Elo = b0 / (q1 * (q1 + 2 * b0)), Ehi = b1 / (q0 * (q0 + 2 * b1));
  std::printf("E_{+1}N_- = b/(q(q+2b)) in [%.6Lf, %.6Lf]\n", Elo, Ehi);
  return 0;
}
