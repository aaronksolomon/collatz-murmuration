// FM01 COBALT1/04. Fourth-root tower: every cycle whose least point has real height at most X.
// usage: tube4 X a3lo a3hi      (a3hi = -1: up to the last a3 that can occur)
// A candidate is an odd native point z0 with w in [-1/2, 1/(2p)], |v| <= c0 and s <= X (04 section 1, Lemma A).
// From z0 the unique predecessor in the ring strip is taken repeatedly until one of:
//   return   the predecessor is z0: a cycle with least point z0
//   cone     a coefficient is negative: z0 has a finite native past, so it is not periodic
//   notmin   s(y) < s(z0): z0 is not the least point of a cycle
//   env      |v(y)| (s(z0)+1) > c1 (s(y)+1): z0 is not the least point of a cycle (Lemma A)
// Coefficients are exact 64-bit integers. The branch of the inverse is decided in double with a margin,
// repeated in long double and then in __float128 when inside it; a comparison still undecided is reported,
// never guessed. The three stopping rules are applied with margins that can only delay a stop.
// The candidate set is fixed in long double: a0 odd, s <= X, -1/2-1e-9 <= w <= 1/(2p)+1e-9, |v| <= c0 (1+1e-9).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <quadmath.h>
typedef long long ll; typedef long double ld; typedef __float128 fq;
static ld p, p2, p3, c0, c1; static fq qp, qp2, qp3;
static ll ncand, nret, ncone, nnot, nenv, nsteps, nflag, nq, nl; static int maxk;
int main(int argc, char** argv) {
  ld X = strtold(argv[1], 0); ll lo = atoll(argv[2]), hi = atoll(argv[3]);
  p = powl(2.0L, 0.25L); p2 = p * p; p3 = p2 * p; qp = powq(2.0Q, 0.25Q); qp2 = qp * qp; qp3 = qp2 * qp;
  c1 = 1.0L / (1.0L + p - sqrtl(1.0L + p2));
  { ld lam = logl(1.0L + p) / logl(p), q = sqrtl(1.0L + p2); c0 = 0; ld f = 1;
    for (int i = 1; i < 300; i++) { c0 += f * powl(p, -ceill(i * lam)); f *= q; } }
  const ld EPS = 1e-9L, c0m = c0 * (1 + EPS), whi = 0.5L / p, ilo = -1.0L / p2;
  if (hi < 0) hi = (ll)(X / p3) + 2;
  const double dp = (double)p, dp2 = (double)p2, dp3 = (double)p3, dc0 = (double)c0, dwhi = (double)whi, dilo = (double)ilo, dc1 = (double)c1, MG = 1e-3;
  for (ll a3 = lo; a3 < hi; a3++) {
    double ce = a3 * dp2;
    for (ll a1 = (ll)ceil(ce - dc0 / dp - MG); a1 <= (ll)floor(ce + dc0 / dp + MG); a1++) {
      if (a1 < 0) continue;
      double q0 = a1 * dp + a3 * dp3;
      ll l2 = (ll)ceil((q0 - 0.5 - dc0) / 2 / dp2 - MG), h2 = (ll)floor((q0 + dwhi + dc0) / 2 / dp2 + MG);
      for (ll a2 = l2; a2 <= h2; a2++) {
        if (a2 < 0) continue;
        double e = a2 * dp2, lo0 = fmax(q0 - 0.5 - e, e - dc0), hi0 = fmin(q0 + dwhi - e, e + dc0);
        for (ll a0 = (ll)ceil(lo0 - MG); a0 <= (ll)floor(hi0 + MG); a0++) {
          if (a0 < 1 || !(a0 & 1)) continue;
          ld s0 = a0 + a1 * p + a2 * p2 + a3 * p3;
          if (s0 > X) continue;
          ld w0 = (ld)a0 - a1 * p + a2 * p2 - a3 * p3;
          if (w0 < -0.5L - EPS || w0 > whi + EPS) continue;
          ld vr = a0 - a2 * p2, vi = a1 * p - a3 * p3;
          if (vr * vr + vi * vi > c0m * c0m) continue;
          ncand++;
          double ds0 = (double)s0, dS0 = ds0 + 1; ll y0 = a0, y1 = a1, y2 = a2, y3 = a3; int k = 0; bool flag = false;
          for (;;) {
            ll m = llabs(y0); if (llabs(y1) > m) m = llabs(y1); if (llabs(y2) > m) m = llabs(y2); if (llabs(y3) > m) m = llabs(y3);
            if (m > (1LL << 60) || k > 1000000) { flag = true; break; }
            double dd = (double)y0 - y1 * dp + y2 * dp2 - y3 * dp3 - dilo; bool even;
            if (fabs(dd) > (double)m * 1e-14 + 1e-12) even = dd > 0;
            else {
              nl++; ld d = (ld)y0 - y1 * p + y2 * p2 - y3 * p3 - ilo;
              if (fabsl(d) > m * 1e-16L + 1e-15L) even = d > 0;
              else { nq++; fq dq = (fq)y0 - (fq)y1 * qp + (fq)y2 * qp2 - (fq)y3 * qp3 + 1.0Q / qp2;
                     if (fabsq(dq) > (fq)m * 1e-30Q + 1e-30Q) even = dq > 0; else { flag = true; break; } }
            }
            ll x0, x1, x2, x3;
            if (even) { x0 = 2 * y3; x1 = y0; x2 = y1; x3 = y2; }
            else { ll t0 = 2 * y3 - 1, t1 = y0, t2 = y1, t3 = y2; x0 = 2 * (t3 - t2 + t1) - t0; x1 = t1 - x0; x2 = t2 - t1 + x0; x3 = t3 - t2 + t1 - x0; }
            y0 = x0; y1 = x1; y2 = x2; y3 = x3; k++; nsteps++;
            if (y0 == a0 && y1 == a1 && y2 == a2 && y3 == a3) { nret++; printf("cycle length %d least point %lld %lld %lld %lld s %.6Lf\n", k, a0, a1, a2, a3, s0); break; }
            if (y0 < 0 || y1 < 0 || y2 < 0 || y3 < 0) { ncone++; break; }
            double sy = y0 + y1 * dp + y2 * dp2 + y3 * dp3;
            if (sy < ds0 * (1 - 1e-12)) { nnot++; break; }
            double ur = y0 - y2 * dp2, ui = y1 * dp - y3 * dp3, mm = fmax(fmax((double)y0, (double)y1), fmax((double)y2, (double)y3));
            double lhs = sqrt(ur * ur + ui * ui) * dS0, rhs = dc1 * (sy + 1) * (1 + 1e-6) + mm * 1e-13 * dS0;
            if (lhs > rhs) { nenv++; break; }
          }
          if (flag) { nflag++; printf("undecided %lld %lld %lld %lld after %d steps\n", a0, a1, a2, a3, k); }
          if (k > maxk) maxk = k;
        }
      }
    }
  }
  printf("X %.0Lf a3 [%lld,%lld) c0 %.12Lf c1 %.12Lf candidates %lld return %lld cone %lld notmin %lld env %lld undecided %lld steps %lld longdouble %lld quad %lld maxk %d\n",
         X, lo, hi, c0, c1, ncand, nret, ncone, nnot, nenv, nflag, nsteps, nl, nq, maxk);
  return 0;
}
