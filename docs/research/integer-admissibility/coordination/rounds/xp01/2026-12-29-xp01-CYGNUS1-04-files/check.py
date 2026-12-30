import itertools
import math
from decimal import Decimal, getcontext

getcontext().prec = 120
TWO = Decimal(2)
P = TWO.sqrt().sqrt()
S2 = TWO.sqrt()


def ln(x):
    return Decimal(x).ln()


# (a) constants
print("## (a) constants")
M = 1 + P
gam = ln(P) / ln(M)
H = lambda g: -(g * ln(g) + (1 - g) * ln(1 - g)) / ln(TWO)
h = H(gam)
Q = (1 + S2).sqrt()
q = Decimal("1.01")
a = max(1 / P.sqrt(), Q / (P * M).sqrt())
print("m=4: gamma", round(gam, 6), "h", round(h, 6), "a", round(a, 6), "a*sqrt(q)", round(a * q.sqrt(), 6),
      "K=1/(p(1-0.975))", round(1 / (P * (1 - Decimal("0.975"))), 3))
print("  C^(4/5)", round(Decimal(1024) ** Decimal("0.8"), 4), "q^(-4/5)", round(q ** Decimal("-0.8"), 6), "< 127/128 =",
      round(Decimal(127) / 128, 6), " 1/(1-q^-4/5)", round(1 / (1 - q ** Decimal("-0.8")), 3))
print("  4(1+1/p)*40^2 =", round(4 * (1 + 1 / P) * 1600, 2), "< 12800")
print("  overshoot even p^2/q", round(P * P / q, 4), "odd p^2 M^2/q", round(P * P * M * M / q, 4), "< 7")
r1 = (q / (P * P)) ** Decimal("0.8")
r2 = M ** Decimal("-1.6")
print("  (q/p^2)^(4/5)", round(r1, 5), "M^(-8/5)", round(r2, 5), "ratio", round(r1 * (1 + r2), 5))
print("  (7*12800*1024)^(4/5)", "%.4e" % float((Decimal(7 * 12800 * 1024)) ** Decimal("0.8")))
print("  (1+log t) bound and bh/2 with b=4:", round(4 * h / 2, 4))
for m in (4, 6, 8, 10, 12):
    p = TWO ** (Decimal(1) / m)
    Mm = 1 + p
    g = ln(p) / ln(Mm)
    hm = H(g)
    eta = ln((1 - g) / g) - (m * hm / 2) * ln(Mm)
    worst = Decimal(-1)
    import cmath
    for k in range(1, m // 2):
        xi = complex(float(p) * math.cos(math.pi * k / m * 2), float(p) * math.sin(math.pi * k / m * 2))
        def beta(x):
            v = math.log(abs(1 + x) / float(p)) / math.log(float(Mm) / float(p))
            return max(0.0, v)
        s = beta(xi) + beta(-xi)
        worst = max(worst, Decimal(s))
    ratio = ((Decimal("1.01") / S2) ** Decimal("0.8")) * (1 + Mm ** (Decimal(-2 * m) / 5))
    print(f"m={m}: gamma {float(g):.5f} (<2/9: {g < Decimal(2) / 9}), h {float(hm):.5f}, eta {float(eta):+.5f}, "
          f"max beta pair sum {float(worst):.5f}, 22:30 ratio (q^Theta<=1.01) {float(ratio):.5f}")

# (b), (c) dynamics in Z[p]
P2 = P * P


def ev(z, x):
    return z[0] + z[1] * x + z[2] * x * x + z[3] * x * x * x


def w_of(z):
    return ev(z, -P)


def times_p(z):
    return (2 * z[3], z[0], z[1], z[2])


INV_M = (-1, 1, -1, 1)  # (1+p)^{-1}


def mul(x, y):
    r = [0] * 7
    for i in range(4):
        for j in range(4):
            r[i + j] += x[i] * y[j]
    return (r[0] + 2 * r[4], r[1] + 2 * r[5], r[2] + 2 * r[6], r[3])


assert mul((1, 1, 0, 0), INV_M) == (1, 0, 0, 0)


def pred(y):
    if w_of(y) > -1 / P2:
        return times_p(y), 0
    t = times_p(y)
    return mul((t[0] - 1, t[1], t[2], t[3]), INV_M), 1


def logv(z):
    U = z[0] - z[2] * S2
    V = P * (z[1] - z[3] * S2)
    m2 = U * U + V * V
    return float(m2.ln() / 2) if m2 > 0 else float("-inf")


LQ, LP = math.log(float(Q)), math.log(float(P))

print("## (b) the five-cycle")
z0 = (1, 1, 1, 1)
z, j = z0, 0
cyc_ok = True
for n in range(1, 401):
    z, e = pred(z)
    j += e
    if n == 5:
        cyc_ok = z == z0
s_rem = ev(z, P) * (M ** j) / (P ** n)
print("past returns to the start after 5 steps:", cyc_ok, "; odd steps in 400:", j,
      "; s - Psi_p^(400) =", "%.3e" % float(s_rem), "; log|v - Psi_ip^(400)| =", round(logv(z) + j * LQ - 400 * LP, 2))

print("## (c) whole-order strip points, coordinates in [-6,6], past to depth 300")
cls = {"native": 0, "negative height": 0, "positive heights, non-native": 0}
details, natives = [], []
for z0 in itertools.product(range(-6, 7), repeat=4):
    if not any(z0):
        continue
    wv = w_of(z0)
    if not (-1 <= wv <= 1 / P):
        continue
    z, j, neg, first_nn, lr_first = z0, 0, False, None, None
    nat0 = min(z0) >= 0
    allnat = nat0
    for n in range(1, 301):
        z, e = pred(z)
        j += e
        if ev(z, P) < 0:
            neg = True
            break
        if min(z) < 0 and first_nn is None:
            first_nn = n
            lr_first = logv(z) + j * LQ - n * LP
            allnat = False
    if allnat and not neg:
        cls["native"] += 1
        natives.append(z0)
    elif neg:
        cls["negative height"] += 1
    else:
        cls["positive heights, non-native"] += 1
        details.append((z0, first_nn, round(lr_first, 2), round(logv(z) + j * LQ - 300 * LP, 2)))
print(cls)
print("native to depth 300:", natives)
print("positive heights but non-native: (start, first non-native depth, log remainder there, at 300)")
for d in details[:25]:
    print("  ", d)
if details:
    print("  least log remainder at depth 300 in this class:", min(d[3] for d in details))
