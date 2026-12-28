"""Paired passes of R_{q,s}(n) = (qn + s(n mod 2))/2 (VR01 CRANE1, wave 2, item 15).

Written from GORGE1/01 sections 6.2 and 6.3 only; the author's code was not read.
A start 2k passes a pair when the state two steps later is even.  Q = q^2.

  sum MAXD       J_q(d) from the sum S: S_0 = Q^d; while S mod 4 != 2, S <- (QS + c)/4 with
                 c = 0, -1, +1 for S = 0, 1, 3 mod 4; J = number of such steps.  Exact modulo
                 2^256 (J <= 120 is decidable).  Prints the largest J and first d per q, the
                 failures of J <= 4 ceil(log2(d+1)) + 6, the residue string at (7,3), the even-d
                 claim for q = 3, 5, and the density law on every full period inside 1..MAXD.
  phys D         the physical starts: every 1 <= k < 4^D passing D pairs under each sign, by the
                 digit tree; their counts, how many pass one more, the largest extra passes for
                 each sign and for the pair (2k under +, 2(4^D - k) under -), and the largest
                 total passes against 3D + 6 for every D' <= D.
"""

import math
import sys

QS = (3, 5, 7, 9)
PREC = 2**256


def J_sum(Q: int, d: int, cap: int = 120) -> tuple[int, str]:
    S = pow(Q, d, PREC)
    res = ""
    for _ in range(cap):
        r = S % 4
        res += str(r)
        if r == 2:
            return len(res) - 1, res
        c = {0: 0, 1: -1, 3: 1}[r]
        S = ((Q * S + c) % PREC) // 4
    raise SystemExit("J cap reached")


def density_formula(h: int, L: int) -> float:
    if 2 * L <= h:
        return 1.0
    return 2.0 ** (-(h % 2)) * 0.75 ** (L - math.ceil(h / 2))


def run_sum(maxd: int) -> None:
    for q in QS:
        Q = q * q
        h = ((Q - 1) & -(Q - 1)).bit_length() - 1
        Js = [None] + [J_sum(Q, d)[0] for d in range(1, maxd + 1)]
        best = max(range(1, maxd + 1), key=lambda d: (Js[d], -d))
        fails = [d for d in range(1, maxd + 1) if Js[d] > 4 * math.ceil(math.log2(d + 1)) + 6]
        print(f"q={q} h={h}: largest J {Js[best]} first at d={best}; J(16)={Js[16]}; "
              f"failures of 4ceil(log2(d+1))+6: {fails}")
        if q in (3, 5):
            print(f"  even d with J != 1: {[d for d in range(2, maxd + 1, 2) if Js[d] != 1][:5]}")
        if q == 7:
            print(f"  (7,3): J={J_sum(Q, 3)[0]}, residues {J_sum(Q, 3)[1]}")
        checks = ok = 0
        L = 1
        while 2 ** max(0, 2 * L - h) <= maxd:
            per = 2 ** max(0, 2 * L - h)
            frac = sum(Js[d] >= L for d in range(1, per + 1)) / per
            checks += 1
            ok += abs(frac - density_formula(h, L)) < 1e-12
            L += 1
        print(f"  full-period density checks: {ok} of {checks} agree")


def passes(n: int, q: int, s: int, limit: int) -> int:
    """Successive pairs passed from even n, up to limit."""
    t = 0
    while t < limit:
        m = q * n // 2
        n2 = (q * m + s * (m % 2)) // 2
        if n2 % 2:
            return t
        t += 1
        n = n2
    return t


def passing_levels(q: int, s: int, D: int) -> list[list[int]]:
    """For each i <= D, the residues k mod 4^i (0 <= k < 4^i) whose start 2k passes i pairs."""
    cur = [0]
    levels = [cur]
    for i in range(D):
        nxt = []
        for r in cur:
            for b in range(4):
                k = r + b * 4**i
                if passes(2 * k, q, s, i + 1) == i + 1:
                    nxt.append(k)
        cur = nxt
        levels.append(cur)
    return levels


def run_phys(D: int) -> None:
    for q in QS:
        worst = []
        lv = {s: passing_levels(q, s, D) for s in (1, -1)}
        for dd in range(1, D + 1):
            best_tot = 0
            for s in (1, -1):
                for k in lv[s][dd]:
                    if k == 0:
                        continue
                    best_tot = max(best_tot, passes(2 * k, q, s, 3 * dd + 200))
            worst.append((dd, best_tot, 3 * dd + 6))
        viol = [w for w in worst if w[1] > w[2]]
        print(f"q={q}: largest total passes per d (d, max, 3d+6): {worst}; violations {viol}")
        plus = [k for k in lv[1][D] if k]
        minus = set(4**D - k for k in lv[-1][D] if k)
        lim = 3 * D + 200
        ext_p = {k: passes(2 * k, q, 1, lim) - D for k in plus}
        ext_m = {k: passes(2 * (4**D - k), q, -1, lim) - D for k in minus}
        both = [k for k in plus if k in minus]
        one_p = sum(v >= 1 for v in ext_p.values())
        one_m = sum(v >= 1 for v in ext_m.values())
        one_b = sum(ext_p[k] >= 1 and ext_m[k] >= 1 for k in both)
        joint = max(min(ext_p[k], ext_m[k]) for k in both)
        print(f"  d={D}: prefixes plus {len(plus)}, minus {len(minus)}, paired {len(both)}; "
              f"one more: plus {one_p}, minus {one_m}, both {one_b}; max extra plus "
              f"{max(ext_p.values())}, minus {max(ext_m.values())}, joint {joint}")


if __name__ == "__main__":
    if sys.argv[1] == "sum":
        run_sum(int(sys.argv[2]))
    else:
        run_phys(int(sys.argv[2]))
