import itertools
import sys
import numpy as np
sys.path.insert(0, ".")
from polyz import from_bits, mul, power, trim, weight

def w(P: np.ndarray, j: int) -> int:
    return int(np.count_nonzero(power(P, 2 ** (j - 1), 2 ** j)))

print("# (a) w_j(P) = number of coefficients of P^(2^(j-1)) not divisible by 2^j, j=1..12")
polys = [n for n in range(3, 32) if n & 1]  # P(0)=1, degree 1..4
for n in polys:
    P = from_bits(n)
    print("P=" + "".join(map(str, P)), [w(P, j) for j in range(1, 13)])

print("# (b) direct check of Proposition L")
cases = []
for D in range(2, 6):
    cases.append((f"x^{D}", from_bits(1 << D), from_bits(2), D, from_bits(2)))        # x^D = h
    cases.append((f"x^{D}+1", from_bits((1 << D) | 1), from_bits(2), D, from_bits(3)))  # x^D = h+1
cases.append(("(x+1)^3 via x+1", from_bits(3), from_bits(2), 1, from_bits(3)))
cases.append(("(x+1)^5 via x+1", from_bits(3), from_bits(2), 1, from_bits(3)))
cases.append(("model h=x,g=m", from_bits(2), from_bits(7), 1, from_bits(7)))
fails = 0
for name, h, g, D, P in cases:
    row = []
    for j in range(1, 5):
        M = 2 ** j
        Q = power(P, 2 ** (j - 1), M)
        for k in range(j - 1, 11):
            lhs = power(g, D * 2 ** k, M)
            H = power(h, 2 ** (k - j + 1), M)
            rhs = np.zeros(1, dtype=np.int64)
            Ht = np.array([1], dtype=np.int64)
            for t, q in enumerate(Q):
                if q:
                    term = trim(Ht * q % M)
                    n = max(len(rhs), len(term))
                    rhs = trim((np.pad(rhs, (0, n - len(rhs))) + np.pad(term, (0, n - len(term)))) % M)
                Ht = mul(Ht, H, M)
            ok = len(lhs) == len(rhs) and np.array_equal(lhs, rhs)
            direct = weight(lhs, h, M) if len(lhs) <= 700 else None
            pred = int(np.count_nonzero(Q))
            if not ok or (direct is not None and direct != pred):
                fails += 1
                print("FAIL", name, j, k, ok, direct, pred)
        row.append(pred)
    print(name, "predicted weights j=1..4:", row)
print("failures:", fails)
