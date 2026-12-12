/* Carry-free laboratory over F_2[x]: T(f) = f/x if f(0)=0, else (m(x) f + 1)/x.
 * Every f of degree <= maxdeg is tested as the least element (integer order of its bitmask)
 * of a cycle: iterate until the orbit returns to f (cycle), drops below f (not a minimum),
 * exceeds 120 bits, or reaches the step cap. Each cycle is therefore found once, with its
 * least period. Usage: ff_cycles MULTIPLIER_MASK MAXDEG STEP_CAP
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;

static inline u128 mulm(u128 f, unsigned m) {
  u128 r = 0;
  for (int i = 0; i < 8; i++)
    if ((m >> i) & 1) r ^= f << i;
  return r;
}

int main(int argc, char **argv) {
  if (argc < 4) return 2;
  unsigned m = (unsigned)strtoul(argv[1], 0, 0);
  int maxdeg = atoi(argv[2]);
  long cap = atol(argv[3]);
  enum { HIST = 4096 };
  static long hist[HIST];
  long ncyc = 0, capped = 0, overflow = 0, longest = 0;
  for (uint64_t f0 = 1; f0 < (1ULL << (maxdeg + 1)); f0++) {
    u128 f = f0;
    long k = 0, odd = 0;
    int res = 0;
    while (k < cap) {
      if (f & 1) { f = (mulm(f, m) ^ 1) >> 1; odd++; } else f >>= 1;
      k++;
      if (f == f0) { res = 1; break; }
      if (f < f0) { res = 2; break; }
      if (f >> 120) { res = 3; break; }
    }
    if (res == 1) {
      ncyc++;
      if (odd < HIST) hist[odd]++;
      if (k > longest) longest = k;
      if (ncyc <= 8) printf("  cycle: min=0x%llx length=%ld odd_steps=%ld\n", (unsigned long long)f0, k, odd);
    } else if (res == 0) capped++;
    else if (res == 3) overflow++;
  }
  printf("m=0x%x maxdeg=%d cap=%ld: cycles=%ld longest=%ld step_capped=%ld overflowed=%ld\n",
         m, maxdeg, cap, ncyc, longest, capped, overflow);
  printf("  cycles by odd-step count u (u:count):");
  for (int i = 0; i < HIST; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]);
  printf("\n");
  return 0;
}
