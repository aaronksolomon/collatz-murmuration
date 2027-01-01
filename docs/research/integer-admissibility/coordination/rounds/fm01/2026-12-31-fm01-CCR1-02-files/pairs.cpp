// CCR1/02 run 2: certificate F against C58, computed again from my own derivation.
// Pair chain of two shortcut 3x+1 paths; state (g, z), one fair coin per step.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

namespace {

constexpr int64_t kGO = 10;      // outer box |g| <= 10
constexpr int64_t kZO = 32768;   // outer box |z| <= 32768
constexpr int64_t kGI = 8;       // inner box |g| <= 8
constexpr int64_t kZI = 8192;    // inner box |z| <= 8192
constexpr int kLayers = 1200;
constexpr int64_t kD = 20LL << 40;   // unit 1/D
constexpr int64_t kC = 11LL << 40;   // exit price 11/20 in units
constexpr int32_t kExit = -1, kTarget = -2, kFusion = -3;

constexpr int64_t kZW = 2 * kZO + 1;
constexpr int64_t kStates = (2 * kGO + 1) * kZW;

int64_t pow3(int64_t k) {
  int64_t r = 1;
  for (int64_t i = 0; i < k; ++i) r *= 3;
  return r;
}

int64_t index_of(int64_t g, int64_t z) { return (g + kGO) * kZW + (z + kZO); }

struct Next {
  int64_t g, z;
};

Next step(int64_t g, int64_t z, int64_t e) {
  int64_t zpar = ((z % 2) + 2) % 2;
  int64_t f = e ^ zpar;
  int64_t g2 = g + f - e;
  int64_t dh = (g >= 1) ? f : (g <= -1 ? e : (e > f ? e : f));
  int64_t num = pow3(dh) * z + pow3(g2 < 0 ? -g2 : 0) * f - pow3(g2 > 0 ? g2 : 0) * e;
  if (num % 2 != 0) {
    std::fprintf(stderr, "odd numerator at g=%lld z=%lld e=%lld\n", (long long)g, (long long)z,
                 (long long)e);
    std::exit(1);
  }
  return {g2, num / 2};
}

int32_t classify(Next n) {
  if (n.g == 0 && n.z == -1) return kTarget;
  if (n.g == 0 && n.z == 0) return kFusion;
  if (n.g < -kGO || n.g > kGO || n.z < -kZO || n.z > kZO) return kExit;
  return static_cast<int32_t>(index_of(n.g, n.z));
}

bool in_inner(int64_t g, int64_t z) { return g >= -kGI && g <= kGI && z >= -kZI && z <= kZI; }

bool in_ports(int64_t g, int64_t z) {
  if (!in_inner(g, z)) return false;
  int64_t ag = g < 0 ? -g : g;
  int64_t az = z < 0 ? -z : z;
  return ag == kGI || 2 * az + pow3(ag) > kZI;
}

int64_t value(int32_t code, const std::vector<int64_t>& w) {
  if (code == kExit) return kC;
  if (code == kTarget) return kD;
  if (code == kFusion) return 0;
  return w[code];
}

}  // namespace

int main() {
  std::vector<int32_t> s0(kStates), s1(kStates);
  int64_t entries_outside_ports = 0;
  for (int64_t g = -kGO; g <= kGO; ++g) {
    for (int64_t z = -kZO; z <= kZO; ++z) {
      int64_t i = index_of(g, z);
      Next a = step(g, z, 0), b = step(g, z, 1);
      s0[i] = classify(a);
      s1[i] = classify(b);
      // Machine check of the port lemma inside O: an entrance into I from O \ I lands in B.
      if (!in_inner(g, z)) {
        for (Next n : {a, b}) {
          if (in_inner(n.g, n.z) && !in_ports(n.g, n.z)) ++entries_outside_ports;
        }
      }
    }
  }
  std::vector<int64_t> w(kStates, 0), nw(kStates, 0);
  for (int layer = 0; layer < kLayers; ++layer) {
    for (int64_t i = 0; i < kStates; ++i) {
      nw[i] = (value(s0[i], w) + value(s1[i], w)) / 2;  // nonnegative: rounds down
    }
    w.swap(nw);
  }
  int64_t best = kD + 1, bg = 0, bz = 0, ports = 0;
  for (int64_t g = -kGI; g <= kGI; ++g) {
    for (int64_t z = -kZI; z <= kZI; ++z) {
      if (!in_ports(g, z)) continue;
      ++ports;
      int64_t v = w[index_of(g, z)];
      if (v < best) {
        best = v;
        bg = g;
        bz = z;
      }
    }
  }
  auto one_step = [&](int64_t g, int64_t z) {
    int64_t i = index_of(g, z);
    return (value(s0[i], w) + value(s1[i], w)) / 2;
  };
  int64_t r = one_step(0, 1), big_r = one_step(0, -1);
  std::printf("D %lld\n", (long long)kD);
  std::printf("cD %lld\n", (long long)kC);
  std::printf("layers %d\n", kLayers);
  std::printf("ports %lld\n", (long long)ports);
  std::printf("entrances from O minus I landing outside B %lld\n", (long long)entries_outside_ports);
  std::printf("min over B of W %lld at g=%lld z=%lld\n", (long long)best, (long long)bg,
              (long long)bz);
  std::printf("min over B exceeds cD: %s\n", best > kC ? "yes" : "no");
  std::printf("r numerator %lld\n", (long long)r);
  std::printf("R numerator %lld\n", (long long)big_r);
  std::printf("r + R - D %lld\n", (long long)(r + big_r - kD));
  std::printf("r + R > D: %s\n", r + big_r > kD ? "yes" : "no");
  return 0;
}
