"""CLOVER1, VR01, run 9. For the ten slow bases: is s_h(x^(2^k)), k >= 4, annihilated by (E^p - 1)^d on a
stretch of at least 2^D - 1 consecutive terms? Then it is annihilated for all k (the sequence is 1 . M_0^k e_x,
so it obeys the order-(2^D - 1) recurrence of the characteristic polynomial of M_0; so does its image under
(E^p - 1)^d, and a solution of that recurrence vanishing on 2^D - 1 consecutive terms vanishes thereafter).
Reads run9.out (subst output). Usage: python3 -I slow_all.py"""
import re

data: dict[int, dict[int, int]] = {}
cur = 0
for line in open("run9.out"):
    m = re.match(r"h=0x([0-9a-f]+)", line)
    if m:
        cur = int(m.group(1), 16)
        data[cur] = {}
        continue
    m = re.search(r"k=(\d+) .*at2k=(\d+)", line)
    if m:
        data[cur][int(m.group(1))] = int(m.group(2))
for h, at in data.items():
    D = h.bit_length() - 1
    seq = [at[k] for k in range(4, 30)]
    found = None
    for d in (2, 3):
        for p in (1, 2, 3):
            s = list(seq)
            for _ in range(d):
                s = [s[i + p] - s[i] for i in range(len(s) - p)]
            if all(v == 0 for v in s):
                found = (p, d, len(s))
                break
        if found:
            break
    if found:
        p, d, n = found
        print(f"h=0x{h:x} D={D}: (E^{p}-1)^{d} annihilates k>=4 on {n} consecutive terms; recurrence order {2**D - 1}; holds for all k: {n >= 2**D - 1}")
    else:
        print(f"h=0x{h:x} D={D}: no (E^p-1)^d with p<=3, d<=3 on k=4..29")
