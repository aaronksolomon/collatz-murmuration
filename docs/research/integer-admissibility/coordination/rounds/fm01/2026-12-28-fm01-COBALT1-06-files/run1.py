# FM01 COBALT1/06 run 1. Members of the frame of degree three with a unit multiplier and a place
# where both branches expand. Base B a root of x^3 + a x^2 + b x + c, c = +-2; multiplier M = B - 1
# (needs P(1) = +-1 and a real root > 1) or M = B + 1 (needs P(-1) = +-1 and a real root < -1).
import itertools, math
import numpy as np
def irreducible(a, b, c):
    return all(r ** 3 + a * r * r + b * r + c != 0 for r in (1, -1, 2, -2))
found = []
for a, b in itertools.product(range(-12, 13), repeat=2):
    for c in (2, -2):
        if not irreducible(a, b, c): continue
        roots = np.roots([1, a, b, c])
        for sh, val in ((-1, 1 + a + b + c), (1, -1 + a - b + c)):   # M = B + sh
            if abs(val) != 1: continue
            for i, r1 in enumerate(roots):
                if abs(r1.imag) > 1e-9: continue
                r1 = r1.real
                if not ((sh == -1 and r1 > 1) or (sh == 1 and r1 < -1)): continue
                others = [roots[j] for j in range(3) if j != i]
                info = []
                seen = False
                for r in others:
                    if r.imag < -1e-9: continue
                    e = 1 / abs(r); o = abs(r + sh) / abs(r)
                    kind = "both expand" if e > 1 and o > 1 else ("both contract" if e < 1 and o < 1 else "mixed")
                    info.append(("real" if abs(r.imag) < 1e-9 else "complex", complex(r), e, o, kind))
                found.append((abs(a) + abs(b), a, b, c, sh, r1, info))
found.sort(key=lambda t: t[0])
print("irreducible cubics x^3+ax^2+bx+c, |a|,|b|<=12, c=+-2, with a unit multiplier B-1 or B+1 tiling at a real place: %d" % len(found))
good = [f for f in found if any(k[4] == "both expand" for k in f[6])]
print("of these, with another place where both branches expand: %d" % len(good))
for _, a, b, c, sh, r1, info in good[:12]:
    print("  x^3 %+d x^2 %+d x %+d, M = B%+d, tiling place B = %.6f" % (a, b, c, sh, r1))
    for typ, r, e, o, kind in info:
        print("      other %s place B = %s: even slope %.4f, odd slope %.4f: %s" % (typ, ("%.6f" % r.real) if typ == "real" else ("%.4f%+.4fi" % (r.real, r.imag)), e, o, kind))
kinds = {}
for f in found:
    key = tuple(sorted(k[4] for k in f[6])); kinds[key] = kinds.get(key, 0) + 1
print("pattern of the other places over all %d: %s" % (len(found), kinds))
