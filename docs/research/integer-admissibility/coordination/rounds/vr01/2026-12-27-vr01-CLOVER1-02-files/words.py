"""CLOVER1, VR01 wave 2, item 12 (second half): N_k and E_k of CAIRN1/01 section 12.3,
written from that section's definition only.

Function field (F_2[x]): for a residue word W = (r_1, ..., r_k), each step is
A -> (g_r A + c_r)/h with c_r = g_r r mod h (characteristic 2), so after k steps
A_k = (G_W A_0 + C_W)/h^k, G_W = prod g_(r_i). The periodic point is C_W/D_W, D_W = h^k + G_W.
N_k = #{W : D_W | C_W, C_W != 0};  E_k = sum_W 2^(-deg D_W)  (all words, as in run 7).
Integers: T(n) = n/2, (3n+1)/2; A_k = (3^u A_0 + C_W)/2^k, periodic point C_W/(2^k - 3^u);
N_k = #{W : (2^k - 3^u) | C_W, C_W != 0}; E_k = sum_W 1/|2^k - 3^u|.
Usage: python3 -I words.py
"""

from fractions import Fraction as Fr
from math import comb


def pmul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pmod(a: int, h: int) -> int:
    dh = h.bit_length() - 1
    while a and a.bit_length() - 1 >= dh:
        a ^= h << (a.bit_length() - 1 - dh)
    return a


def ff_counts(h: int, g: dict[int, int], k: int) -> tuple[int, Fr, int, Fr]:
    """returns N_k, E_k over all words, and the balanced-word versions (deg G_W = k deg h)."""
    d = h.bit_length() - 1
    c = {r: pmod(pmul(g[r], r), h) for r in g}
    hk = 1
    for _ in range(k):
        hk = pmul(hk, h)
    N = Nb = 0
    E = Eb = Fr(0)

    def rec(i: int, G: int, C: int) -> None:
        nonlocal N, Nb, E, Eb
        if i == k:
            D = hk ^ G
            if D == 0:
                raise ValueError("D_W = 0")
            e = Fr(1, 2 ** (D.bit_length() - 1))
            bal = G.bit_length() - 1 == k * d
            E += e
            if bal:
                Eb += e
            if C and pmod(C, D) == 0:
                N += 1
                Nb += bal
            return
        for r in range(1 << d):
            # A_i = (g_r A_(i-1) + c_r)/h ; in numerator form over h^i: G' = g_r G, C' = g_r C + c_r h^(i)
            hi = 1
            for _ in range(i):
                hi = pmul(hi, h)
            rec(i + 1, pmul(g[r], G), pmul(g[r], C) ^ pmul(c[r], hi))

    rec(0, 1, 0)
    return N, E, Nb, Eb


def int_counts(k: int) -> tuple[int, Fr]:
    N = 0

    def rec(i: int, u: int, C: int) -> None:
        nonlocal N
        if i == k:
            D = 2**k - 3**u
            if C and C % D == 0:
                N += 1
            return
        rec(i + 1, u, C)                     # even step: A -> A/2
        rec(i + 1, u + 1, 3 * C + 2**i)      # odd step: A -> (3A + 1)/2

    rec(0, 0, 0)
    E = sum((Fr(comb(k, u), abs(2**k - 3**u)) for u in range(k + 1)), Fr(0))
    return N, E


MAPS = {
    "M0": (0b10, {0: 1, 1: 0b111}),
    "M5": (0b111, {0: 1, 0b01: 0b1000, 0b10: 0b1000, 0b11: 0b100}),
    "M6": (0b111, {0: 1, 0b01: 0b1000, 0b10: 0b100, 0b11: 0b100}),
    "M7": (0b111, {0: 1, 0b01: 0b1000, 0b10: 0b1010, 0b11: 0b100}),
}

if __name__ == "__main__":
    for name, (h, g) in MAPS.items():
        kmax = 16 if name == "M0" else 9
        for k in range(1, kmax + 1):
            N, E, Nb, Eb = ff_counts(h, g, k)
            print(f"{name} k={k}: N={N} E={float(E):.2f} (exact {E}); balanced words: N={Nb} E={float(Eb):.2f}", flush=True)
    for k in range(1, 19):
        N, E = int_counts(k)
        print(f"INT k={k}: N={N} E={float(E):.2f}", flush=True)
