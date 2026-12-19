"""BI01 COPPER1 run 2: longest runs of equal binary digits in 3^k, 16 <= k <= 30000, with a pseudorandom control."""
import math
import random
import re

ZR = re.compile("0+")
OR = re.compile("1+")


def longest(s: str, pat: re.Pattern) -> int:
    return max((len(m) for m in pat.findall(s)), default=0)


def main(kmax: int) -> None:
    rng = random.Random(20261218)
    p = 3 ** 15
    best = {"Z": (0.0, 0, 0), "O": (0.0, 0, 0), "Zr": (0.0, 0, 0), "Or": (0.0, 0, 0)}
    per = {}
    viol = []
    for k in range(16, kmax + 1):
        p *= 3
        s = bin(p)[2:]
        r = bin(rng.getrandbits(len(s) - 2) | 1 | (1 << (len(s) - 1)))[2:]
        lg = math.log2(k)
        vals = {"Z": longest(s, ZR), "O": longest(s, OR), "Zr": longest(r, ZR), "Or": longest(r, OR)}
        for key, v in vals.items():
            if v / lg > best[key][0]:
                best[key] = (v / lg, k, v)
        i = k.bit_length() - 1
        cur = per.get(i, (0, 0, 0, 0))
        per[i] = tuple(max(c, vals[key]) for c, key in zip(cur, ("Z", "O", "Zr", "Or")))
        if vals["Z"] > 3 * lg or vals["O"] > 3 * lg:
            viol.append((k, vals["Z"], vals["O"]))
    for key, (ratio, k, v) in best.items():
        print(f"max {key}/log2 k = {ratio:.4f} at k={k} (run {v})")
    print("largest (Z, O, Z_random, O_random) per range [2^i, 2^(i+1)):")
    for i in sorted(per):
        print(f"  i={i}: {per[i]}")
    print(f"k with Z or O above 3 log2 k: {viol}")


if __name__ == "__main__":
    main(30000)
