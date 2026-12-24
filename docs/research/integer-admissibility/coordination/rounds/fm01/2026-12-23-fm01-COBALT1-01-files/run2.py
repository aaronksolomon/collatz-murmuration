# COBALT1 run 2: independent reproduction of GROVE1/02 counts. Exact integers; sqrt(2) tests by integer squaring.
from fractions import Fraction
from decimal import Decimal, getcontext
from math import isqrt
import sys
getcontext().prec = 60

def cmp_lin(a, b, c):
    """sign of a + b*sqrt2 - c ... returns sign of (a - c) + b*sqrt2 exactly"""
    x = a - c
    if x >= 0 and b >= 0: return 0 if (x == 0 and b == 0) else 1
    if x <= 0 and b <= 0: return -1
    # opposite signs: compare |x| with |b| sqrt2
    l, r = x * x, 2 * b * b
    if x > 0: return 1 if l > r else -1
    return 1 if r > l else -1
def s_gt(a, b, H):  # a + b sqrt2 > H ?
    return cmp_lin(a, b, H) > 0
def in_strip(a, b):  # -1 < a - b sqrt2 < 1/sqrt2
    lo = cmp_lin(a + 1, -b, 0) > 0
    # a - b sqrt2 < 1/sqrt2  <=> a sqrt2 - 2b - 1 < 0 <=> (-2b-1) + a sqrt2 < 0
    hi = cmp_lin(-2 * b - 1, a, 0) < 0
    return lo and hi
def qstep(a, b):
    return (b, a // 2) if a % 2 == 0 else (a + b, b + (a + 1) // 2)
for d in (8, 12, 16):
    H = 2 ** d; exits = 0; surv = 0; endabove = 0
    for b in range(0, H + 2):
        f = isqrt(2 * b * b)
        for a in (f, f + 1):
            if (a, b) == (0, 0) or not in_strip(a, b) or s_gt(a, b, H): continue
            z = qstep(a, b)
            if not s_gt(z[0], z[1], H): continue
            exits += 1; ok = True
            for _ in range(16):
                z = qstep(*z)
                if not s_gt(z[0], z[1], H): ok = False
            surv += ok and True; endabove += s_gt(z[0], z[1], H)
            # recount survivors properly: ok is False if any of the 16 states fell to <= H
    print("a: quadratic H=2^%d exits %d survive16 %d endpoint-above %d" % (d, exits, surv, endabove))
H = 2 ** 16
for q, r in [(3, 1), (3, -1), (5, 1), (7, 1)]:
    exits = surv = 0
    for x in range(1, H + 1, 2):
        y = (q * x + r) // 2
        if y <= H: continue
        exits += 1; ok = True
        for _ in range(16):
            y = (q * y + r) // 2 if y & 1 else y >> 1
            if y <= H: ok = False; break
        surv += ok
    print("a: %dx%+d H=2^16 exits %d survive16 %d" % (q, r, exits, surv))
sys.stdout.flush()
# (b) F_16 quadratic
p = Decimal(2).sqrt(); M = 1 + p; A = M / p
tot = Decimal(0)
def rec(i, P, mx):
    global tot
    if mx >= A: return
    if i == 16:
        tot += A - mx; return
    for sl in (1 / p, M / p):
        Pn = P * sl; rec(i + 1, Pn, max(mx, 1 / Pn))
rec(0, Decimal(1), Decimal(1))
F16 = tot / (2 ** 16) / (A - 1)
print("b: F_16 quadratic =", F16, " claimed closed form =", (Decimal(19224986) - Decimal(13575157) * p) / 65536)
sys.stdout.flush()
# (c) quarter test
for q in (5, 7):
    for d in range(8, 21):
        H = 2 ** d; exits = surv = 0; T = d * d
        for x in range(1, H + 1, 2):
            y = (q * x + 1) >> 1
            if y <= H: continue
            exits += 1; ok = True
            for _ in range(T):
                y = (q * y + 1) >> 1 if y & 1 else y >> 1
                if y <= H: ok = False; break
            surv += ok
        print("c: q=%d d=%d exits %d survive d^2 %d quarter-pass %s" % (q, d, exits, surv, 4 * surv >= exits))
        sys.stdout.flush()
# (d) certificate for F_inf(2,5)
n = 512; cells = 256
def survivors(num):  # v = num/512 ; counts by u of words with v*5^u > 2^i at all prefixes i<=n
    cnt = {0: 1} if num > 512 else {}
    for i in range(1, n + 1):
        new = {}
        for u, c in cnt.items():
            for uu in (u, u + 1):
                if num * 5 ** uu > 512 * 2 ** i: new[uu] = new.get(uu, 0) + c
        cnt = new
    return cnt
pow5 = [5 ** u for u in range(n + 2)]
upper = Fraction(0); lower = Fraction(0)
for k in range(0, cells + 1):
    num = 512 + 3 * k  # v = 1 + 1.5 k / 256
    cnt = survivors(num)
    if k >= 1: upper += Fraction(sum(cnt.values()), 2 ** n)
    if k <= cells - 1:
        acc = Fraction(0)
        for u, c in cnt.items():
            b = max(0, min(16, ((pow5[u].bit_length() - 1) - 512) // 3))
            acc += Fraction(c, 2 ** n) * (1 - Fraction(1, 2 ** b))
        lower += acc
print("d: lower", float(lower / cells), "upper", float(upper / cells), " claimed [0.257760, 0.259182]")
