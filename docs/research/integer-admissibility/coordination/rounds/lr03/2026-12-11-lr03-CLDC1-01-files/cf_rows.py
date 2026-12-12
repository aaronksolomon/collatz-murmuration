"""Scale calibration: where can a nontrivial cycle sit relative to LRNA-R1's one-third class?

Uses the crude bounds Lambda <= u/(3 m) and c(m) <= 1/(3 m), with m > 2^71 taken from the
published verification limit. Rows are upper convergents and upper intermediate fractions
of alpha = log_2 3; only record-small positive detunings are compared.
"""

from decimal import Decimal, getcontext

getcontext().prec = 140
LN2 = Decimal(2).ln()
LN3 = Decimal(3).ln()
BOUND = Decimal(2) ** 71


def main() -> None:
    x = LN3 / LN2
    cf: list[int] = []
    for _ in range(60):
        a = int(x)
        cf.append(a)
        x = 1 / (x - a)
    print("continued fraction of log_2 3:", cf[:40])
    h0, h1, k0, k1 = 1, cf[0], 0, 1
    conv = [(h1, k1)]
    for a in cf[1:]:
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        conv.append((h1, k1))
    rows: list[tuple[int, int, Decimal]] = []
    for i in range(1, len(conv) - 1):
        (n0, u0), (n1, u1) = conv[i - 1], conv[i]
        for t in range(1, cf[i + 1] + 1):
            n, u = n0 + t * n1, u0 + t * u1
            lam = n * LN2 - u * LN3
            if lam > 0:
                rows.append((u, n, lam))
    rows.sort()
    best = Decimal(10)
    feasible = None
    concentrated = None
    for u, n, lam in rows:
        if lam >= best:
            continue
        best = lam
        if feasible is None and Decimal(u) / (3 * lam) > BOUND:
            feasible = (n, u, lam)
        if concentrated is None and 1 / lam > BOUND:
            concentrated = (n, u, lam)
    assert feasible is not None and concentrated is not None
    n, u, lam = feasible
    print(f"first record row with u/(3 Lambda) > 2^71: (n,u)=({n},{u}), Lambda={lam:.3e}")
    print(f"  largest single-visit share there, at most (1/(3*2^71))/Lambda = {(1 / (3 * BOUND)) / lam:.2e}")
    n, u, lam = concentrated
    print(f"first record row with 1/Lambda > 2^71: (n,u)=({n},{u}), Lambda={lam:.3e}")
    for n, u in ((485, 306), (1539, 971), (2593, 1636), (10456, 6597)):
        lam = n * LN2 - u * LN3
        print(f"laboratory row ({n},{u}): Lambda={lam:.3e}, 1/Lambda={1 / lam:.3e}, u/(3 Lambda)={Decimal(u) / (3 * lam):.3e}")


if __name__ == "__main__":
    main()
