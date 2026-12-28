"""Item 13: CYGNUS1/01 s.4.2 (rings R_j = Z[alpha], alpha^j = -2) and s.4.3 (layer-carry maps over (Z/4)[x]).
Written from the definitions in the text. CHALK1, VR01 wave 2.

Fate of a start: periodic if its orbit enters a cycle and closes it (preperiod + period) within CAP steps;
escape if its digit length passes ESC within CAP steps; undecided otherwise. Resolved states are memoised with
their distance to the fate, so merging does not change any count.
"""
import cmath
import math
import sys
from collections import defaultdict


def census(starts, step, size, cap, esc):
    """starts: list of (state, length class). Returns fates, cycles reached cumulatively by class."""
    memo = {}                     # state -> ("cyc", cid, mu, lam) or ("esc", d)
    cycles = {}                   # cid -> (length, canonical key)
    fates = defaultdict(int)
    reached = defaultdict(set)
    for s0, cls in starts:
        path, idx, s, verdict = [], {}, s0, None
        while True:
            if s in memo:
                v = memo[s]; t = len(path)
                verdict = ("cyc", v[1], t + v[2], v[3]) if v[0] == "cyc" else ("esc", t + v[1])
                break
            if s in idx:
                i0 = idx[s]; lam = len(path) - i0
                cyc = path[i0:]
                cid = min(cyc, key=repr)
                cycles.setdefault(cid, lam)
                for k, z in enumerate(cyc): memo[z] = ("cyc", cid, 0, lam)
                verdict = ("cyc", cid, i0, lam)
                path = path[:i0]
                break
            if size(s) > esc:
                verdict = ("esc", len(path)); break
            if len(path) >= cap + 1:
                verdict = ("und",); break
            idx[s] = len(path); path.append(s); s = step(s)
        if verdict[0] == "und":
            fates["undecided"] += 1; continue
        n = len(path)
        for k, z in enumerate(path):
            if z not in memo:
                memo[z] = ("cyc", verdict[1], verdict[2] - k, verdict[3]) if verdict[0] == "cyc" else ("esc", verdict[1] - k)
        if verdict[0] == "cyc":
            if verdict[2] + verdict[3] <= cap:
                fates["periodic"] += 1; reached[cls].add(verdict[1])
            else:
                fates["undecided"] += 1
        else:
            fates["escape" if verdict[1] <= cap else "undecided"] += 1
    return fates, cycles, reached


def cum(reached, classes):
    seen, out = set(), []
    for c in classes:
        seen |= reached.get(c, set()); out.append(len(seen))
    return out


# ---------- s.4.2: R_j ----------
def negbase_len(c: int) -> int:
    n = 0
    while c:
        c, r = divmod(c, -2)
        if r < 0: c, r = c + 1, r + 2
        n += 1
    return n


def ring(j: int):
    def mul_alpha(a):
        return (-2 * a[-1],) + a[:-1]

    def step(a):
        if a[0] % 2 == 0:
            return a[1:] + (-(a[0] // 2),) if j > 1 else (-(a[0] // 2),)
        b1 = mul_alpha(a); b2 = mul_alpha(b1)
        s = tuple(x + y + z for x, y, z in zip(a, b1, b2))
        s = (s[0] + 1,) + s[1:]
        return s[1:] + (-(s[0] // 2),) if j > 1 else (-(s[0] // 2),)

    def size(a):
        est = max((r + j * c.bit_length() for r, c in enumerate(a) if c), default=0)
        if est < 225: return 0
        return max(r + j * (negbase_len(c) - 1) + 1 for r, c in enumerate(a) if c)

    def from_digits(bits):
        a = [0] * j
        for i, e in enumerate(bits):
            if e: a[i % j] += (-2) ** (i // j)
        return tuple(a)
    return step, size, from_digits


def exponents(j: int):
    out = []
    for k in range(j):
        al = 2 ** (1 / j) * cmath.exp(1j * math.pi * (2 * k + 1) / j)
        m = 1 + al + al * al
        out.append(0.5 * math.log(abs(m)) - math.log(abs(al)))
    return max(out), sum(out) / j


def main_rings():
    print("== s.4.2: all nonzero starts with at most 14 digits; 3000 steps; escape past 240 digits")
    starts_bits = [(n, n.bit_length()) for n in range(1, 1 << 14)]
    for j in range(1, 9):
        step, size, fd = ring(j)
        st = [(fd([(n >> i) & 1 for i in range(14)]), L) for n, L in starts_bits]
        assert len(set(s for s, _ in st)) == len(st)
        fates, cycles, reached = census(st, step, size, 3000, 240)
        lens = sorted(cycles.values())
        mx, mean = exponents(j)
        print(f"T_{j}: {dict(fates)} cycles {len(cycles)} lengths {lens[:12]} reached l=10..14 {cum(reached, range(1, 15))[9:]} "
              f"exponent max {mx:+.3f} mean {mean:+.3f}", flush=True)
    st = [(n, n.bit_length()) for n in range(1, 1 << 14)]
    f2 = lambda a: (a >> 1) if a & 1 == 0 else ((a ^ (a << 1) ^ (a << 2) ^ 1) >> 1)
    fates, cycles, reached = census(st, f2, lambda a: a.bit_length(), 3000, 240)
    print(f"model over F_2: {dict(fates)} cycles {len(cycles)} reached l=10..14 {cum(reached, range(1, 15))[9:]}", flush=True)
    col = lambda n: n // 2 if n % 2 == 0 else (3 * n + 1) // 2
    fates, cycles, reached = census(st, col, lambda a: a.bit_length(), 3000, 240)
    print(f"Collatz shortcut: {dict(fates)} cycles {len(cycles)} {sorted(cycles.values())} reached l=10..14 {cum(reached, range(1, 15))[9:]}", flush=True)


# ---------- s.4.3: (Z/4)[x], 4 bits per coefficient ----------
def layer(S):
    def step(a):
        if (a & 3) in S:
            b = (a + (a << 4) + (a << 8)) & MASK
            return b >> 4
        return a >> 4
    return step


MASK = int("3" * 80, 16)


def main_layer():
    print("== s.4.3: nonzero starts of degree at most 7 over Z/4; 4000 steps; escape above degree 64")
    st = []
    for n in range(1, 1 << 16):
        a, deg = 0, 0
        for i in range(8):
            c = (n >> (2 * i)) & 3
            a |= c << (4 * i)
            if c: deg = i
        st.append((a, deg))
    for S in ({1, 3}, {1, 2}, {2, 3}, {0, 1}, {0, 3}, {0, 2}):
        fates, cycles, reached = census(st, layer(S), lambda a: (a.bit_length() - 1) // 4, 4000, 64)
        print(f"multiply on {sorted(S)}: {dict(fates)} cycles {len(cycles)} by degree 0..7 {cum(reached, range(8))}", flush=True)


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main_rings() if sys.argv[1] == "rings" else main_layer()
