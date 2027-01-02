"""CCR1/04 run 2: is the critical multiplier in the power order Z[beta]? Against D's prediction."""

import sympy as sp

BOUND = 12


def main() -> None:
    cases = agree = disagree = nonintegral = proper = 0
    for t in (1, -1):
        for a0 in range(-BOUND, BOUND + 1, 2):
            for a1 in range(-BOUND, BOUND + 1):
                cases += 1
                # Coordinates in the basis 1, b, beta, b*beta of E; b^2 = t b - 2.
                m = sp.Matrix([
                    [1, 0, 0, 0],
                    [0, 0, 1, 0],
                    [0, -1, a0, a1],
                    [2 * a1, -(a0 + t * a1), a0 * a0 - 2 * a1 * a1, 2 * a0 * a1 + t * a1 * a1 - 1],
                ])
                # beta^2 = p + q beta with p = -b, q = a = a0 + a1 b. Multiply by (1 + t b).
                def times(u: int, v: int) -> tuple[int, int]:
                    # (u + v b)(1 + t b) = u + (t u + v) b + t v b^2 = (u - 2 t v) + (t u + v + t*t*v) b
                    return (u - 2 * t * v, t * u + v + v)
                p = times(0, -1)
                q = times(a0, a1)
                num = [p[0], p[1], q[0], q[1]]  # beta^2 (1 + t b), to be divided by -2
                if any(c % 2 for c in num):
                    nonintegral += 1
                    continue
                mu = sp.Matrix([[sp.Rational(-c, 2) for c in num]])
                coords = mu * m.inv()
                in_a = all(c.q == 1 for c in coords)
                predicted = abs(1 - a0 * a1) == 1
                if abs(1 - a0 * a1) > 1:
                    proper += 1
                if in_a == predicted:
                    agree += 1
                else:
                    disagree += 1
    print(f"cases {cases}; mu not integral in E: {nonintegral}")
    print(f"cases where Z[beta] is a proper suborder of E (|1 - a0 a1| > 1): {proper}")
    print(f"membership of mu in Z[beta] agrees with D's prediction: {agree}; disagrees: {disagree}")


if __name__ == "__main__":
    main()
