"""VEGA1/04 Run 9: RIGEL1/03 Propositions 1 and 2 and the counts (5), (6), by exhaustive count on small levels."""

import time
from fractions import Fraction

from levels import Level, ceil_log3, native_block

T0 = time.time()


def depth_sets(N, mmax):
    Y = [set(range(N, 2 * N))]
    for _ in range(mmax):
        Y.append({z for z in (native_block(y, N) for y in Y[-1]) if z is not None})
    return Y


def successes(z, B, cap):
    j = 0
    while j < cap:
        z = native_block(z, B)
        if z is None:
            break
        j += 1
    return j


def predecessor(z, B):
    """The native predecessor of z in [B, 2B), or None."""
    for k in (1, 2):
        num = (1 << k) * z - 1
        if num % 3 == 0:
            y = num // 3
            if B <= y < 2 * B and native_block(y, B) == z:
                return y
    return None


cells5 = 0
worst5 = 0.0
worst6 = 0.0
p1 = p2 = 0
for ell in range(4, 15):
    N = 1 << (ell - 1)
    h = ceil_log3(N)
    Y = depth_sets(N, h + 1)
    L = Level(ell)
    for m in range(1, h + 2):
        L.step()
        pw = 3**m
        down = {y // 2 for y in Y[m] if y % 2 == 0}
        up = {(3 * y + 1) // 2 for y in Y[m] if y % 2 == 1 and native_block(y, N) is None}
        # P1
        for z, B in [(z, N // 2) for z in down] + [(z, 2 * N) for z in up]:
            assert B <= z < 2 * B
            assert z % 3 == (2 if 2 * z < 3 * B else 1), ("residue", ell, m, z)
            assert predecessor(z, B) is None, ("predecessor", ell, m, z)
            w, j = z, 0
            while True:
                back, v = 0, w
                while True:
                    pv = predecessor(v, B)
                    if pv is None:
                        break
                    v = pv
                    back += 1
                assert back == j and v == z, ("depth", ell, m, z, j)
                nw = native_block(w, B)
                if nw is None:
                    break
                w, j = nw, j + 1
            p1 += 1
        # P2 and (5), (6)
        listed_down, listed_up = set(), set()
        Kdown, Kup = [], []
        for a0, a1, s, b, _ in L.pieces:
            J0, J1 = (pw * a0 + b) / (1 << s), (pw * a1 + b) / (1 << s)
            r = (b * pow(1 << s, -1, pw)) % pw
            Kdown.append((J0 / 2, J1 / 2))
            z = -(-(J0 / 2).numerator // (J0 / 2).denominator)
            while z < J1 / 2:
                if (2 * z - r) % pw == 0:
                    listed_down.add(z)
                z += 1
            H0, H1 = max(J0, Fraction(4 * N - 1, 3)), J1
            if H0 < H1:
                K0, K1 = (3 * H0 + 1) / 2, (3 * H1 + 1) / 2
                Kup.append((K0, K1))
                rr = ((3 * r + 1) * pow(2, -1, 3 * pw)) % (3 * pw)
                z = -(-K0.numerator // K0.denominator)
                while z < K1:
                    if z % 2 == 1 and (z - rr) % (3 * pw) == 0:
                        listed_up.add(z)
                    z += 1
        assert listed_down == down, ("P2 down", ell, m)
        assert listed_up == up, ("P2 up", ell, m)
        p2 += 2
        for direction, K, entries, B, delta in (("down", Kdown, down, N // 2, 0), ("up", Kup, up, 2 * N, 1)):
            fresh = []
            for K0, K1 in K:
                z = -(-K0.numerator // K0.denominator)
                while z < K1:
                    fresh.append(z)
                    z += 1
            assert len(fresh) == len(set(fresh))
            fs = {z: successes(z, B, h + 2) for z in fresh}
            es = {z: fs[z] for z in entries}
            for j in range(0, h + 2):
                if j == 0:
                    F = sum(1 for z in fresh if z % 2 == 1) if direction == "up" else len(fresh)
                    bound = m + 1
                else:
                    F = sum(1 for z in fresh if fs[z] >= j)
                    bound = m + j + 1
                D = sum(1 for z in entries if es[z] >= j)
                dev = abs(D - Fraction(F, 3 ** (m + delta)))
                assert dev <= bound, ("(5)", direction, ell, m, j, D, F)
                worst5 = max(worst5, float(dev) / bound)
                cells5 += 1
                if direction == "down":
                    worst6 = max(worst6, float(abs(D - Fraction(N // 2, 3 ** (m + j)))) / (m + j + 1))
print(f"P1 (table (1), no native predecessor, backward depth exactly j): PASS for {p1} entries")
print(f"P2 (entry lists of Proposition 2 = actual entries): PASS in {p2} cells")
print(f"(5): PASS in {cells5} cells; largest |D - F / 3^(m+delta)| / bound = {worst5:.3f}")
print(f"(6): largest |D - (N/2) / 3^(m+j)| / (m+j+1) on the down side = {worst6:.3f}")
print(f"wall time {time.time() - T0:.1f} s")
