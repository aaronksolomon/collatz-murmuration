"""CCR1/04 run 1: E by enumeration, and D's index by discriminants, over Q(sqrt(-7))."""

import sympy as sp

X = sp.symbols("x")
BOUND = 12


def norm(u: int, v: int, t: int) -> int:
    """Norm of u + v*b, where b^2 = t*b - 2."""
    return u * u + t * u * v + 2 * v * v


def mul(p: tuple[int, int], q: tuple[int, int], t: int) -> tuple[int, int]:
    """(u1 + v1 b)(u2 + v2 b) with b^2 = t b - 2."""
    u1, v1 = p
    u2, v2 = q
    return (u1 * u2 - 2 * v1 * v2, u1 * v2 + u2 * v1 + t * v1 * v2)


def quartic(t: int, a0: int, a1: int) -> sp.Poly:
    c3 = -(2 * a0 + t * a1)
    c2 = a0 * a0 + t * a0 * a1 + 2 * a1 * a1 + t
    c1 = -(t * a0 + 4 * a1)
    return sp.Poly(X**4 + c3 * X**3 + c2 * X**2 + c1 * X + 2, X)


def main() -> None:
    fields = 0
    not_tot_complex = 0
    disc_fail = 0
    both_ge_one = []
    float_exact_disagree = 0
    identity_fail = 0
    polys = {}
    for t in (1, -1):
        for a0 in range(-BOUND, BOUND + 1, 2):
            for a1 in range(-BOUND, BOUND + 1):
                f = quartic(t, a0, a1)
                if len(sp.factor_list(f.as_expr())[1]) != 1 or sp.factor_list(f.as_expr())[1][0][1] != 1:
                    continue
                fields += 1
                if sp.count_roots(f) != 0:
                    not_tot_complex += 1
                    continue
                na = norm(a0, a1, t)
                a2 = mul((a0, a1), (a0, a1), t)
                delta = (a2[0], a2[1] - 4)  # a^2 - 4b
                nd = norm(delta[0], delta[1], t)
                if sp.discriminant(f.as_expr(), X) != (1 - a0 * a1) ** 2 * 49 * nd:
                    disc_fail += 1
                # Exact test of min(x,y) >= 1, i.e. x + y <= 3, i.e. Na + sqrt(nd) <= 6.
                exact_ge_one = na < 6 and nd <= (6 - na) ** 2
                # Floating check of the moduli and of 2(x+y) = Na + |a^2-4b|.
                roots = [complex(r) for r in sp.Poly(f).nroots(n=30)]
                mods = sorted({round(abs(r) ** 2, 9) for r in roots})
                if len(mods) == 1:
                    mods = mods * 2
                x, y = mods[0], mods[-1]
                if abs(x * y - 2) > 1e-6 or abs(2 * (x + y) - (na + nd**0.5)) > 1e-6:
                    identity_fail += 1
                float_ge_one = min(x, y) >= 1 - 1e-9
                if float_ge_one != exact_ge_one:
                    float_exact_disagree += 1
                if exact_ge_one:
                    both_ge_one.append((t, a0, a1, str(f.as_expr()), x, y))
                polys[str(f.as_expr())] = (t, a0, a1, x, y)
    print(f"box |a0|,|a1| <= {BOUND}, a0 even, t = +-1")
    print(f"irreducible quartics (fields): {fields}")
    print(f"with a real root (not totally complex): {not_tot_complex}")
    print(f"disc f != (1 - a0 a1)^2 * 49 * N(a^2 - 4b): {disc_fail}")
    print(f"xy = 2 or 2(x+y) = Na + |a^2-4b| failing (float): {identity_fail}")
    print(f"float and exact tests of min(x,y) >= 1 disagreeing: {float_exact_disagree}")
    print(f"cases with both squared moduli >= 1: {len(both_ge_one)}")
    for row in both_ge_one:
        print(f"  t={row[0]} a0={row[1]} a1={row[2]} f={row[3]} x={row[4]:.6f} y={row[5]:.6f}")
    for name in ("x**4 - x**2 + 2", "x**4 + x**2 + 2", "x**4 - 3*x**3 + 3*x**2 - 2*x + 2",
                 "x**4 + 3*x**3 + 3*x**2 + 2*x + 2"):
        hit = polys.get(name)
        if hit is None:
            print(f"table row {name}: not in the enumeration")
        else:
            t, a0, a1, x, y = hit
            print(f"table row {name}: t={t} a=({a0})+({a1})b moduli {x**0.5:.3f}, {y**0.5:.3f}")


if __name__ == "__main__":
    main()
