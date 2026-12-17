"""VEGA1/03 Run 1: the bridge to OO01. Exact, standard library only."""

import time
from fractions import Fraction
from math import gcd

T0 = time.time()


def maj(a, b, c):
    return 1 if a + b + c >= 2 else 0


def lam(n):
    return (3 * n + 1) // 4


def b1():
    for n in range(10**6):
        assert lam(n) == n - n // 2 + n // 4
        assert (3 * n + 1) // 2 == 2 * n - n // 2
    for n in range(2 * 10**5):
        L = n.bit_length() + 4
        b = [(n >> i) & 1 for i in range(L + 3)]
        c = [0] * (L + 2)
        c[0] = b[0]
        for i in range(L):
            c[i + 1] = maj(b[i + 1], b[i + 2], c[i])
        lin = sum((b[i] ^ b[i + 1] ^ b[i + 2]) << i for i in range(L))
        w = sum((b[i] ^ c[i]) << i for i in range(L))
        assert lam(n) == lin ^ w, n
        # signed carries of the signed-digit string e_i = b_i - b_{i-1} + b_{i-2} of 3n, with +1 at position 0
        e = [b[i] - (b[i - 1] if i >= 1 else 0) + (b[i - 2] if i >= 2 else 0) for i in range(L + 2)]
        sc = [0] * (L + 3)
        sc[0] = 1  # the +1
        for i in range(L + 2):
            sc[i + 1] = (e[i] + sc[i]) // 2
            assert sc[i + 1] in (-1, 0, 1)
        for i in range(L):
            assert (b[i] ^ c[i]) == (1 if sc[i + 2] != 0 else 0), (n, i)
    print("B1 PASS: Lambda = 1 - s + s^2, U = 2 - s on n < 10^6; digit form and signed carries on n < 2*10^5")


def b2():
    for a in range(1500):
        for b in range(1500):
            z = lam(a + b) - lam(a) - lam(b)
            assert z == -(a & 1) * (b & 1) + ((a % 4) + (b % 4)) // 4
            assert z in (-1, 0, 1)
            y = (3 * (a + b) + 1) // 2 - (3 * a + 1) // 2 - (3 * b + 1) // 2
            assert y == -(a & 1) * (b & 1)
    table = [[lam(a + b) - lam(a) - lam(b) for b in range(4)] for a in range(4)]
    print("B2 PASS: additivity defects are the stated cocycles; table z(a mod 4, b mod 4) =", table)


def b3():
    for q in range(25000):
        assert [lam(4 * q + r) for r in range(4)] == [3 * q, 3 * q + 1, 3 * q + 1, 3 * q + 2]
    print("B3 PASS: Lambda(4q + r) = 3q + (0, 1, 1, 2)")


def level_stats(ell, plus):
    lo, hi = 1 << (ell - 1), 1 << ell
    N = hi - lo
    img = [0] * N
    kap = bytearray(N)
    prev_lift = None
    for n in range(lo, hi):
        v = 3 * n + plus
        k = 1 if v >= (1 << (ell + 1)) else 0
        y = v >> (1 + k)
        assert lo <= y < hi, (ell, n)
        img[n - lo] = y - lo
        kap[n - lo] = k
        lift = y + (N if k else 0)  # one full turn of the level for an upper-branch step
        assert prev_lift is None or lift >= prev_lift, (ell, n)
        prev_lift = lift
    assert prev_lift <= img[0] + lo + N  # lift(x + N) = lift(x) + N keeps the order across the seam
    image_size = len(set(img))
    # periodic points: iterate the image set until stable
    state = bytearray(N)  # 0 unseen, 1 on current path, 2 done
    periodic = bytearray(N)
    for s in range(N):
        if state[s]:
            continue
        path = []
        x = s
        while state[x] == 0:
            state[x] = 1
            path.append(x)
            x = img[x]
        if state[x] == 1:
            i = path.index(x)
            for y in path[i:]:
                periodic[y] = 1
        for y in path:
            state[y] = 2
    cycles = []
    seen = bytearray(N)
    for s in range(N):
        if periodic[s] and not seen[s]:
            q = p = 0
            x = s
            while not seen[x]:
                seen[x] = 1
                q += 1
                p += kap[x]
                x = img[x]
            cycles.append((q, p, s + lo))
    return N, image_size, sum(periodic), cycles


def b4():
    for plus, name in ((1, "Phi (with +1)"), (0, "Phi0 (no +1)")):
        print(f"B4 {name}: ell, level size, image size, periodic points, number of cycles, distinct (q, p), least periodic point")
        for ell in range(2, 23):
            N, im, per, cycles = level_stats(ell, plus)
            qp = sorted(set((q, p) for q, p, _ in cycles))
            assert len(set(Fraction(p, q) for q, p in qp)) == 1, (ell, qp)
            print(f"   {ell:2d} {N:8d} {im:8d} {per:6d} {len(cycles):4d} {qp} {min(c[2] for c in cycles)}")
    print("B4 PASS: level preserved, lift nondecreasing, one rotation number per level")


def b5():
    rows = []
    for ell in range(2, 23):
        lo, hi = 1 << (ell - 1), 1 << ell
        N = hi - lo
        nxt = [-1] * N  # native block successor inside the level, or -1
        for n in range(lo + 1 - (lo & 1), hi, 2):  # odd n
            v = 3 * n + 1
            if v >= (1 << (ell + 1)):
                if n % 4 == 1:
                    nxt[n - lo] = (v >> 2) - lo
            else:
                nxt[n - lo] = (v >> 1) - lo
        # chain length = number of consecutive native blocks whose starts are all native
        best, arg = 0, None
        memo = [-1] * N

        def native(i):
            return nxt[i] >= 0

        for s in range(N):
            if not native(s) or memo[s] >= 0:
                continue
            path = []
            x = s
            on = {}
            while native(x) and memo[x] < 0 and x not in on:
                on[x] = len(path)
                path.append(x)
                x = nxt[x]
            if native(x) and memo[x] < 0:
                # a cycle of native blocks inside the level
                base = None
                for y in path[on[x]:]:
                    memo[y] = 10**9
                path = path[: on[x]]
                base = 10**9
            else:
                base = memo[x] if native(x) else 0
            for j, y in enumerate(reversed(path)):
                memo[y] = min(10**9, base + j + 1)
            if memo[s] > best:
                best, arg = memo[s], s + lo
        rows.append((ell, best if best < 10**9 else "cycle", arg))
    print("B5 longest native chain per level (ell, blocks, a start):", rows)


if __name__ == "__main__":
    b1()
    b2()
    b3()
    b4()
    b5()
    print(f"wall time {time.time() - T0:.1f} s")
