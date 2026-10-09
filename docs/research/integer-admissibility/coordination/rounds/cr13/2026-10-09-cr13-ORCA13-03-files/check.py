#!/usr/bin/env python3
"""ORCA13-MR1 small-row falsification; exact rational numerator arithmetic."""
from decimal import Decimal, ROUND_FLOOR, localcontext
from math import gcd

with localcontext() as ctx:
    ctx.prec = 70
    lam = Decimal(3).ln() / Decimal(2).ln()
    total = 0
    rows = 0
    for u in range(3, 13):
        for n in range(u + 1, 2 * u):
            D = 2**n - 3**u
            if D <= 0:
                continue
            k = n - u
            q = [t * k // u for t in range(u + 1)]
            eta = Decimal(n) - Decimal(u) * lam
            b = [0] * u
            tally = [0, 0, False]
            sample = [None]

            def rec(t: int, count: int) -> None:
                if tally[0] >= 50_000:
                    tally[2] = True
                    return
                if t == u:
                    if count != k:
                        return
                    E = [0]
                    for x in b:
                        E.append(E[-1] + 1 + x)
                    numerator = sum(
                        2**E[i] * 3**(u - 1 - i) for i in range(u)
                    )
                    roots = [numerator]
                    for x in b:
                        current = 3 * roots[-1] + D
                        divisor = 2**(1 + x)
                        assert current % divisor == 0
                        roots.append(current // divisor)
                    assert roots[-1] == numerator
                    low = [
                        i for i in range(1, u) if roots[i] <= numerator
                    ]
                    assert all(2**E[i] > 3**i for i in low)
                    if gcd(n, u) == 1:
                        bound = int(
                            (u * eta).to_integral_value(
                                rounding=ROUND_FLOOR
                            )
                        )
                        assert len(low) <= bound
                        if u * eta <= 1:
                            assert not low
                    tally[0] += 1
                    if low:
                        tally[1] += 1
                    if (
                        any(roots[i] < numerator for i in low)
                        and sample[0] is None
                    ):
                        sample[0] = (b.copy(), roots)
                    return

                for x in range(
                    min(k - count, q[t + 1] - count) + 1
                ):
                    b[t] = x
                    rec(t + 1, count + x)
                    if tally[0] >= 50_000:
                        return

            rec(0, 0)
            rows += 1
            total += tally[0]
            print(
                f"u={u} n={n} D={D} profiles={tally[0]}"
                f" nonunique={tally[1]} capped={int(tally[2])}",
                flush=True,
            )
    print(f"TOTAL rows={rows} profiles={total}", flush=True)
