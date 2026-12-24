"""Run 4 part a: check prod_r gamma_r^{u_r} = 1 mod t^{m+1} on every cycle printed by run 3."""
import re, sys

MAPS = {  # h, {r: g_r}; g_0 = 1
    "M0": (0b10, {1: 0b111}),
    "M1": (0b1011, {r: 0b1010 for r in range(1, 8)}),
    "M1b": (0b1011, {r: 0b1000 for r in range(1, 8)}),
    "M2": (0b1011, {r: 0b10111 for r in range(1, 8)}),
    "M3a": (0b1011, {r: (0b10000 if r <= 3 else 0b1000) for r in range(1, 8)}),
    "M3b": (0b1011, {r: (0b10111 if r <= 3 else 0b1010) for r in range(1, 8)}),
    "M4": (0b1011, {r: (0b10000 if r <= 2 else 0b1000) for r in range(1, 8)}),
    "M5": (0b111, {1: 0b1000, 2: 0b1000, 3: 0b100}),
    "M6": (0b111, {1: 0b1000, 2: 0b100, 3: 0b100}),
    "M7": (0b111, {1: 0b1000, 2: 0b1010, 3: 0b100}),
}
import sys as _s
if len(_s.argv) > 1: MAPS = {k: MAPS[k] for k in _s.argv[1:]}
def rev(p):  # t^deg p(1/t)
    return int(bin(p)[2:][::-1], 2)
def mul(a, b, n):  # product mod t^n
    r = 0; m = (1 << n) - 1
    while b:
        if b & 1: r ^= a
        a = (a << 1) & m; b >>= 1
    return r & m
def inv(a, n):  # a(0) = 1
    r = 1
    for i in range(1, n):
        if (mul(a, r, n) >> i) & 1: r ^= 1 << i
    return r
def pw(a, e, n):
    r = 1
    while e:
        if e & 1: r = mul(r, a, n)
        a = mul(a, a, n); e >>= 1
    return r
def order(a, n):
    k, b = 1, a
    while b != 1: b = mul(b, b, n); k *= 2
    return k
def gammas(mapname, n):
    h, G = MAPS[mapname]; ih = inv(rev(h), n)
    d = h.bit_length() - 1
    out = {0: mul(1, ih, n)}  # g_0 = 1: gamma_0 = x^d/h = 1/rev(h)
    for r, g in G.items(): out[r] = mul(rev(g), ih, n)
    return out, d
for mp in MAPS:
    gm, d = gammas(mp, 21)
    orders = {r: order(g, 21) for r, g in gm.items()}
    vals = {r: ((g ^ 1) & -(g ^ 1)).bit_length() - 1 if g != 1 else None for r, g in gm.items()}
    print(f"{mp}: val(gamma_r - 1) = {vals}; order mod t^21 = {orders}")
    tot = bad = 0
    for line in open(f"USER_HOME/work/{mp}.b"):
        if " cycle " not in line: continue
        m = int(re.search(r"mindeg=(\d+)", line).group(1))
        if m > 20: continue
        u = list(map(int, line.split("residues:")[1].split()))
        g, _ = gammas(mp, m + 1)
        prod = 1
        for r, ur in enumerate(u): prod = mul(prod, pw(g[r], ur, m + 1), m + 1)
        tot += 1; bad += prod != 1
    print(f"   cycles checked {tot}, failures {bad}")
