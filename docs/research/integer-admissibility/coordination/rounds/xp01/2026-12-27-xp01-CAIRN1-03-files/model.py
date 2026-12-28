"""Prediction model (no map iteration): E(u) on balanced rows of T_+/- and a least-norm scale."""
from math import lgamma, log, sin, pi, atan, sqrt, exp, log10
w_plus = 2 * atan(sqrt(7)) / pi
W = {"+": w_plus, "-": (w_plus + 0.5) % 1}
def E(u, s):  # rooted central binomial / 2u over N(D) = 4^{u+1} sin^2(pi u w)
    sn = sin(pi * u * W[s]) ** 2
    return exp(lgamma(2 * u + 1) - 2 * lgamma(u + 1) - log(2 * u) - (u + 1) * log(4)) / sn
# calibration on COBALT1/02 sec 3.2 (seen): K = Nmin / (8 sqrt(pi) E sqrt(u))
seen = {"+": [(26, 25), (113, 301), (226, 441), (652, 737), (213, 1537), (2256, 19891), (7307, 38137),
              (5051, 147833), (1504, 153913), (752, 165643), (752, 199651)],
        "-": [(63, 1187), (63, 1369), (6179, 1793), (1667, 3763), (752, 15953), (589, 27043), (163, 27787),
              (5427, 53019), (653622, 61009), (6931, 64801), (6931, 143077)]}
Ks = []
for s, L in seen.items():
    for u, nm in L:
        e = E(u, s); k = nm / (8 * sqrt(pi) * e * sqrt(u)); Ks.append(log10(k))
Ks.sort(); n = len(Ks)
print("calibration log10 K: min %.2f median %.2f max %.2f (n=%d)" % (Ks[0], Ks[n // 2], Ks[-1], n))
lo, hi = Ks[0], Ks[-1]
def p_window(e, u, a, b):  # P(Nmin in (a,b]) with log10 K uniform on [lo, hi]
    base = log10(8 * sqrt(pi) * e * sqrt(u))
    x1, x2 = log10(a) - base, log10(b) - base
    x1, x2 = max(x1, lo), min(x2, hi)
    return max(0.0, x2 - x1) / (hi - lo)
# filling factor: seen cycles with least norm <= 2e5 against model expectation for (0, 2e5]
for s in "+-":
    exp_seen = sum(E(u, s) * p_window(E(u, s), u, 0.5, 2e5) for u in range(2, 700001))
    exp_new = sum(E(u, s) * p_window(E(u, s), u, 2e5, 1e6) for u in range(2, 700001))
    nseen = len(seen[s]) + (1 if s == "+" else 0)  # T_+ also has 153913 row 1504 counted; T_- list as given
    f = len(seen[s]) / exp_seen
    top = sorted(((E(u, s) * p_window(E(u, s), u, 2e5, 1e6), u) for u in range(2, 700001)), reverse=True)[:8]
    print(f"T_{s}: model expectation for least norm <= 2e5: {exp_seen:.2f}, seen {len(seen[s])}, filling f = {f:.2f}")
    print(f"     model expectation for (2e5, 1e6]: {exp_new:.2f}; times f: {f*exp_new:.2f}")
    print("     rows contributing most (contribution, u):", [(round(c, 2), u) for c, u in top])
print("--- restricted to rows u <= 9000 (greatest norm about 2.5 sqrt(u) bits < 240) ---")
for s in "+-":
    f = len(seen[s]) / sum(E(u, s) * p_window(E(u, s), u, 0.5, 2e5) for u in range(2, 700001))
    rows = [(E(u, s) * p_window(E(u, s), u, 2e5, 1e6), u) for u in range(2, 9001)]
    tot = sum(c for c, _ in rows)
    top = sorted(rows, reverse=True)[:6]
    print(f"T_{s}: model (2e5,1e6], u<=9000: {tot:.2f}; times f: {f*tot:.2f}; top rows:", [(round(f*c, 2), u) for c, u in top])
