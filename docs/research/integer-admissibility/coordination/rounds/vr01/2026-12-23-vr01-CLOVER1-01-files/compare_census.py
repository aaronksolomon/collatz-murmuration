"""CLOVER1, VR01. Compare a census output (census.c / subst.c format) with COPPER1/01 run1.out part B.
Usage: python3 -I compare_census.py MINE THEIRS"""
import re
import sys


def name(mask: int) -> str:
    terms = []
    for e in range(mask.bit_length() - 1, -1, -1):
        if mask >> e & 1:
            terms.append("1" if e == 0 else "x" if e == 1 else f"x^{e}")
    return "+".join(terms)


def mine(path: str) -> dict[str, dict[int, tuple[int, int, int, int]]]:
    out: dict[str, dict[int, tuple[int, int, int, int]]] = {}
    cur = ""
    for line in open(path):
        m = re.match(r"h=0x([0-9a-f]+)", line)
        if m:
            cur = name(int(m.group(1), 16)); out[cur] = {}
            continue
        m = re.search(r"k=(\d+) min=(\d+) count=(\d+) first=(\d+) at2k=(\d+)", line)
        if m:
            k, a, c, f, t = map(int, m.groups()); out[cur][k] = (a, c, f, t)
    return out


def theirs(path: str) -> dict[str, tuple[list[int], list[int]]]:
    out = {}
    for line in open(path):
        m = re.match(r"\s+h=(\S+): min=\[([^\]]*)\] at2\^k=\[([^\]]*)\]", line)
        if m:
            out[m.group(1)] = ([int(v) for v in m.group(2).split(",")], [int(v) for v in m.group(3).split(",")])
    return out


a, b = mine(sys.argv[1]), theirs(sys.argv[2])
print(f"bases: mine {len(a)}, theirs {len(b)}, common {len(set(a) & set(b))}")
diff = 0
for h, (mn, at) in b.items():
    for k in range(len(mn)):
        x = a[h][k]
        if (x[0], x[3]) != (mn[k], at[k]):
            diff += 1
            print(f"DIFF h={h} k={k}: mine min={x[0]} at2k={x[3]}; theirs min={mn[k]} at2k={at[k]}")
print("entries compared:", sum(2 * len(v[0]) for v in b.values()), "differences:", diff)
