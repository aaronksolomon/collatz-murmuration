"""BISON13/04: bounded absorbed-R=1 near-critical row and entropy check.

Stdlib deterministic verification, not a search for genuine integer cycles.
Preregistered domain: odd a in (3,5,7), <=12 CF pairs per a,
upper-convergent denominator <=100000. A single full D may be
materialized for a row with 512<=u<=2500. Print finite outcomes only.
"""
from __future__ import annotations
from decimal import Decimal, getcontext, ROUND_CEILING
from math import gcd, log

getcontext().prec = 90
THETA = Decimal(3).ln() / Decimal(2).ln()


def unit_order(base: int, mod: int) -> int:
    power = 1
    for j in range(1, mod + 1):
        power = power * base % mod
        if power == 1:
            return j
    raise AssertionError("order bound exhausted")


def adjacent_convergents(x: Decimal, max_pairs: int = 12):
    p2, p1, q2, q1 = 0, 1, 1, 0
    current = x
    previous = None
    count = 0
    for _ in range(45):
        digit = int(current)
        p, q = digit * p1 + p2, digit * q1 + q2
        if q > 100000:
            break
        if previous is not None:
            pp, qq = previous
            if Decimal(p) / q > x > Decimal(pp) / qq:
                yield p, q, pp, qq
                count += 1
            elif Decimal(pp) / qq > x > Decimal(p) / q:
                yield pp, qq, p, q
                count += 1
            if count == max_pairs:
                break
        previous = (p, q)
        p2, p1, q2, q1 = p1, p, q1, q
        rest = current - digit
        if not rest:
            break
        current = 1 / rest


def entropy(p: float) -> float:
    assert 0 < p < 1
    return -p * log(p) - (1 - p) * log(1 - p)


def run() -> None:
    materialized = False
    for a in (3, 5, 7):
        Q = (1 << a) - 1
        T = unit_order(3 * pow(2, -1, Q) % Q, Q)
        beta = T * (THETA - 1) / a
        rows = []
        for p, q, pp, qq in adjacent_convergents(beta):
            assert p * qq - pp * q == 1
            plus = Decimal(p) - beta * q
            minus = beta * qq - pp
            assert 0 < plus < 1 / Decimal(q) and minus > 0
            A0 = int((minus / plus).to_integral_value(rounding=ROUND_CEILING)) + 1
            choices = [A for A in range(A0, A0 + T) if gcd(A * p + pp, T) == 1]
            assert choices, ("no gcd selector", a, p, pp, T)
            A = choices[0]
            m, k = A * q + qq, A * p + pp
            u, z = T * m, a * k
            n = u + z
            eta = Decimal(n) - THETA * u
            assert 0 < z < u and eta > 0 and gcd(u, k) == 1
            assert a * T < eta * u < a * T * (T + 1) * (T + 2)
            assert (pow(2, n, Q) - pow(3, u, Q)) % Q == 0
            if (u, k) not in {(v["u"], v["k"]) for v in rows}:
                rows.append({"u": u, "n": n, "z": z, "k": k,
                             "A": A, "eta_u": round(float(eta * u), 7)})
            if not materialized and a == 3 and 512 <= u <= 2500:
                D = (1 << n) - pow(3, u)
                assert D > 1 and D % Q == 0
                bits = [(j + 1) * k // u - j * k // u for j in range(u)]
                assert sum(bits) == k and set(bits) == {0, 1}
                rho0 = sum((1 << (j + a * (j * k // u))) *
                           pow(3, u - j - 1) for j in range(u))
                assert rho0 > 0 and rho0 % D != 0
                print("exact calibration", {"u": u, "n": n, "k": k,
                      "D_bits": D.bit_length(), "R": 1,
                      "rho0_mod_D_bits": (rho0 % D).bit_length(),
                      "zero_target": False})
                materialized = True
        p0 = float((THETA - 1) / a)
        gamma = .01
        shifted = p0 + gamma * log(3) / 2
        exponent = (2 + a * gamma * log(2)) / log(3) * entropy(shifted)
        print("a", a, "Q", Q, "T", T,
              "F0", round(2 / log(3) * entropy(p0), 8),
              "F_0.01", round(exponent, 8),
              "rows", len(rows), "first_three", rows[:3])
        assert rows and exponent < 1
    assert materialized


if __name__ == "__main__":
    run()
