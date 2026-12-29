// FM01 COBALT1/06. The integers, shortcut map x -> x/2 (even), (5x+1)/2 (odd). usage: w5b N
// As w5.cpp, with two additions for run 8: a walk longer than 200000 steps is printed as undecided,
// and every start with S*m > 8 + 2 log2(m) is printed as a violation of Conjecture W.
// For every start 1 <= x0 <= N the orbit is followed until it meets one of the three known cycles
// (through 1, 13, 17) or passes 2^120. For the others: S = sum of 1/x over the odd values met,
// m = the least value met. Printed by band of m: count, mean and largest of S*m.
#include <cstdio>
#include <cstdlib>
#include <cmath>
typedef unsigned __int128 u128; typedef unsigned long long ull;
int main(int argc, char** argv) {
  ull N = strtoull(argv[1], 0, 10); const u128 CAP = (u128)1 << 120;
  static double sum[64], mx[64]; static ull cnt[64], arg[64]; ull ncyc = 0, nopen = 0, steps = 0, nviol = 0, nund = 0;
  const ull cyc[] = {1, 3, 8, 4, 2, 13, 33, 83, 208, 104, 52, 26, 17, 43, 108, 54, 27, 68, 34};
  for (ull x0 = 1; x0 <= N; x0++) {
    u128 x = x0; double S = 0; ull m = x0; bool c = false; ull k = 0;
    while (x < CAP) {
      if (++k > 200000) break;
      if (x < 256) { for (ull v : cyc) if (x == v) { c = true; break; } if (c) break; }
      if (x < m) m = (ull)x;
      if (x & 1) { S += 1.0 / (double)x; x = (5 * x + 1) / 2; } else x >>= 1;
      steps++;
    }
    if (c) { ncyc++; continue; }
    if (k > 200000) { nund++; printf("undecided start %llu\n", x0); continue; }
    nopen++; int j = 63 - __builtin_clzll(m); double v = S * (double)m;
    cnt[j]++; sum[j] += v; if (v > mx[j]) { mx[j] = v; arg[j] = x0; }
    if (v > 8 + 2 * log2((double)m)) { nviol++; printf("violation start %llu least %llu S*m %.4f\n", x0, m, v); }
  }
  printf("N %llu: %llu starts reach a known cycle, %llu pass 2^120, %llu undecided, %llu violations; %llu steps\n", N, ncyc, nopen, nund, nviol, steps);
  for (int j = 0; j < 64; j++) if (cnt[j]) printf("least value in [2^%d,2^%d): %llu starts, S*m mean %.4f, largest %.4f at start %llu\n", j, j + 1, cnt[j], sum[j] / cnt[j], mx[j], arg[j]);
  return 0;
}
