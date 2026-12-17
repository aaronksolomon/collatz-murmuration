"""ONEGA1/03 run P2: three systems on one parameter: kappa*m*A^4, Y*A^4 and Y*A^8.

Usage: python3 pardon3.py

With U_i = F^i U_0, a_i, b_i its two low digits, z_i = U_i(1) + U_0(1), a kill time is an
i >= 1 with z_i = 0 and a_i = 0. Claim: the root pair (0, U_0) of Y*A^8 takes the root loop at
its first kill time with (a_(i-1), b_(i-1)) = (1, 0), and is captured if there is none in a period.
Checked against the seven-state table built by closure.
"""
import sys

sys.path.insert(0, "../2026-12-16-oo01-ONEGA1-02-files")
from build_tables import build  # noqa: E402
from poly import mul  # noqa: E402

M = 0b111
sysd = build("m11q8", M, 8, 0b1011, 0)
C = {}
for key, (s2, e, B, u) in sysd["cells"].items():
    s, a = map(int, key.split(","))
    C[(s, a)] = (s2, e, B)
F = lambda A: A ^ (A >> 1) ^ (A >> 2)
at1 = lambda p: bin(p).count("1") & 1
ok = True
print("d | odd roots | no kill time (trapped at kappa*m*A^4) | none after an odd parameter (no exit at Y*A^4) |"
      " none after digits 1,0 (captured at Y*A^8)")
for d in range(2, 15):
    q = 1
    while q <= d:
        q *= 2
    n = c1 = c2 = c3 = 0
    for U in range((1 << d) | 1, 1 << (d + 1), 2):
        seq = [U]
        for _ in range(q):
            seq.append(F(seq[-1]))
        kills = [i for i in range(1, q + 1) if (at1(seq[i]) ^ at1(U)) == 0 and seq[i] & 1 == 0]
        k2 = [i for i in kills if seq[i - 1] & 1]
        k3 = [i for i in k2 if seq[i - 1] >> 1 & 1 == 0]
        ok &= set(k3) <= set(k2) <= set(kills)
        # the seven-state table
        s, A, seen, blocks = 0, U, set(), 0
        while True:
            if (s, A & 1) == (0, 0):
                real = ("loop", blocks)
                break
            if (s, A) in seen:
                real = ("captured",)
                break
            seen.add((s, A))
            s2, e, B = C[(s, A & 1)]
            A = (mul(M, A >> 1) if e else A >> 1) ^ B
            s, blocks = s2, blocks + 1
        pred = ("loop", 2 * k3[0]) if k3 else ("captured",)
        if pred != real:
            ok = False
            print("FAIL at", U, pred, real)
        n += 1
        c1 += not kills
        c2 += not k2
        c3 += not k3
    print(d, "|", n, "|", c1, "|", c2, "|", c3)
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
