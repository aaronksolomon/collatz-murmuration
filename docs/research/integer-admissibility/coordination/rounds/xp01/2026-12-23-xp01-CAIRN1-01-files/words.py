"""Run 7: rational cycles by residue word, N_k against the divisibility heuristic E_k."""
import sys
from fractions import Fraction

def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r
def pmod(a, h):
    dh = h.bit_length() - 1
    while a and a.bit_length() - 1 >= dh:
        a ^= h << (a.bit_length() - 1 - dh)
    return a
MAPS = {"M0": (0b10, {1: 0b111}), "M5": (0b111, {1: 0b1000, 2: 0b1000, 3: 0b100}),
        "M6": (0b111, {1: 0b1000, 2: 0b100, 3: 0b100}), "M7": (0b111, {1: 0b1000, 2: 0b1010, 3: 0b100})}

def field(name, kmax):
    h, G0 = MAPS[name]; d = h.bit_length() - 1; q = 1 << d
    g = {0: 1, **G0}
    c = {r: pmod(pmul(g[r], r), h) for r in range(q)}
    hp = [1]
    for _ in range(kmax + 1): hp.append(pmul(hp[-1], h))
    N = [0] * (kmax + 1); E = [0.0] * (kmax + 1)
    def rec(j, G, C):
        if j >= 1:
            D = hp[j] ^ G
            E[j] += 2.0 ** (-(D.bit_length() - 1))
            if C and pmod(C, D) == 0: N[j] += 1
        if j == kmax: return
        for r in range(q):
            rec(j + 1, pmul(g[r], G), pmul(g[r], C) ^ pmul(c[r], hp[j]))
    rec(0, 1, 0)
    for k in range(1, kmax + 1):
        print(f"{name} k={k:2d}  N_k={N[k]:8d}  E_k={E[k]:10.2f}  ratio={N[k]/E[k] if E[k] else 0:6.2f}")

def integers(kmax):
    N = [0] * (kmax + 1); E = [0.0] * (kmax + 1)
    def rec(j, u, C):  # T_W(n) = (3^u n + C)/2^j
        if j >= 1:
            D = 2 ** j - 3 ** u
            E[j] += 1.0 / abs(D)
            if C % D == 0 and C != 0: N[j] += 1
        if j == kmax: return
        rec(j + 1, u, C)                      # even step: n/2
        rec(j + 1, u + 1, 3 * C + 2 ** j)     # odd step: (3n+1)/2
    rec(0, 0, 0)
    for k in range(1, kmax + 1):
        print(f"INT k={k:2d}  N_k={N[k]:8d}  E_k={E[k]:10.3f}")

if __name__ == "__main__":
    field("M0", 18)
    for m in ("M5", "M6", "M7"): field(m, 9)
    integers(18)
