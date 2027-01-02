"""CEDAR1/02: the signed first-return difference s of the fair pair chain,
by exact forward propagation with folding and no box.

Shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd). Two paths X, Y = X + d,
X Haar on the 2-adic integers. After t steps with weights u (X) and v (Y),
g = v - u and z = 3^((-g)+) Y_t - 3^(g+) X_t, which does not depend on X.
For g >= 0: the parity p of X_t is a fair coin, the parity of Y_t is
r = (z + p) mod 2, g' = g + r - p and
    z' = (3^r z + r - 3^g' p) / 2      if g' >= 0,
    z' = (3 z - 1) / 2                 if g' = -1 (g = 0, p = 1, r = 0).
Exchange of the paths is (g, z) -> (-g, -z). Folded representatives:
g > 0, or g = 0 and z > 0; folding negates the mass.
At g' = 0: z' = +1 or -1 is a first sign visit (payoff +mass or -mass),
z' = 0 is fusion (payoff 0). Start (0, 1), mass +1, one step before absorbing.
s = P(first sign visit is +1) - P(it is -1). Masses are exact integers over
2^t; nothing is rounded. Enclosure at depth n: S_n +- R_n, where R_n is the
sum of |mass| over unresolved folded states, since |V_s| <= 1.

Usage: python3 sfold.py N [STEP]   or   python3 sfold.py control N
"""
import sys
from fractions import Fraction


def step(states: dict) -> tuple:
    """One step of folded signed mass. Returns (new states, signed hits)."""
    new: dict = {}
    hits = 0
    for (g, z), m in states.items():
        if m == 0:
            continue
        for p in (0, 1):
            r = (z + p) & 1
            g2 = g + r - p
            if g2 >= 0:
                z2 = (3 ** r * z + r - 3 ** g2 * p) // 2
            else:
                z2 = (3 * z - 1) // 2
            if g2 == 0:
                if z2 == 1:
                    hits += m
                    continue
                if z2 == -1:
                    hits -= m
                    continue
                if z2 == 0:
                    continue
            mm = m
            if g2 < 0 or (g2 == 0 and z2 < 0):
                g2, z2, mm = -g2, -z2, -m
            key = (g2, z2)
            new[key] = new.get(key, 0) + mm
    return new, hits


def step_unfolded(states: dict) -> tuple:
    """One step without folding: states keep both orientations; mass >= 0.
    Returns (new states, mass hitting +1, mass hitting -1)."""
    new: dict = {}
    hp = hm = 0
    for (g, z), m in states.items():
        if g < 0:
            # use the exchanged frame for the rule, then map back
            G, Z, sgn = -g, -z, -1
        else:
            G, Z, sgn = g, z, 1
        for p in (0, 1):
            r = (Z + p) & 1
            g2 = G + r - p
            if g2 >= 0:
                z2 = (3 ** r * Z + r - 3 ** g2 * p) // 2
            else:
                z2 = (3 * Z - 1) // 2
            g2, z2 = sgn * g2, sgn * z2
            if g2 == 0 and z2 in (1, -1, 0):
                if z2 == 1:
                    hp += m
                elif z2 == -1:
                    hm += m
                continue
            new[(g2, z2)] = new.get((g2, z2), 0) + m
    return new, hp, hm


def control(n: int) -> None:
    """Folded payoff against unfolded (a - b) partial sums, exact, depth n."""
    F = {(0, 1): 1}
    U = {(0, 1): 1}
    SF = SU = 0
    A = B = 0
    for t in range(1, n + 1):
        F, h = step(F)
        U, hp, hm = step_unfolded(U)
        SF = 2 * SF + h
        SU = 2 * SU + hp - hm
        A = 2 * A + hp
        B = 2 * B + hm
        if SF != SU:
            print(f"MISMATCH at t={t}: folded {SF} unfolded {SU}")
            return
    den = 1 << n
    print(f"control to depth {n}: folded and unfolded payoffs agree at every step; "
          f"a_n {A / den:.9f} b_n {B / den:.9f} a_n - b_n {SU / den:.9f}; "
          f"unfolded states {len(U)}, folded {len(F)}")


def main() -> None:
    if sys.argv[1] == "control":
        control(int(sys.argv[2]))
        return
    n = int(sys.argv[1])
    every = int(sys.argv[2]) if len(sys.argv) > 2 else 64
    states = {(0, 1): 1}
    S = 0  # numerator of collected payoff over 2^t
    for t in range(1, n + 1):
        states, h = step(states)
        states = {k: v for k, v in states.items() if v != 0}
        S = 2 * S + h
        if t % every == 0 or t == n:
            den = 1 << t
            R = sum(abs(v) for v in states.values())
            lo = Fraction(S - R, den)
            hi = Fraction(S + R, den)
            gmax = max((k[0] for k in states), default=0)
            print(f"t={t:5d} states {len(states):9d} gmax {gmax:3d} "
                  f"S {S / den:.10f} R {R / den:.3e} "
                  f"s in [{float(lo):.9f}, {float(hi):.9f}]")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
