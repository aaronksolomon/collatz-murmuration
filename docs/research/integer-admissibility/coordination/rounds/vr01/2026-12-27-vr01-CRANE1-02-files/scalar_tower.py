"""Every positive scalar start in the fourth-root tower (VR01 CRANE1, wave 2, item 16).

Written from GROVE1/01 sections 2, 3 and 7 only; the author's code (scalar.py, verify.py) was
not read.  Ring Z[pi], pi^4 = 2, z = (a0, a1, a2, a3) = sum a_i pi^i, p = 2^(1/4) real.
S(z) = z/pi = (a1, a2, a3, a0/2) for even a0; ((1+pi)z + 1)/pi = (a0+a1, a1+a2, a2+a3,
(a0+2a3+1)/2) for odd a0.  w(z) = z(-p) = a0 - a1 p + a2 p^2 - a3 p^3; J = [-1, 1/p].
Inverse in the strip: x = pi*y = (2f, b, c, d) when 1 + p^2 w(y) > 0, else
x = (pi*y - 1)/(1 + pi) = (l, b-l, c-b+l, d-c+b-l), l = 1 + 2(b - c + d - f).
All sign decisions are exact: quantities P - p R with P, R in Z[sqrt2].
For each odd 1 <= a <= 415: check the four initial odd steps reach (3h-1, 4h, 6h, 4h),
h = (a+1)/2, with w strictly inside J; then invert, checking S(x) = y and w(x) in J at each step,
until the first negative coefficient.  Prints the counts and the extreme cases.
"""


def sgn_r2(u: int, v: int) -> int:
    """Sign of u + v*sqrt(2)."""
    if u >= 0 and v >= 0:
        return 1 if (u or v) else 0
    if u <= 0 and v <= 0:
        return -1
    s = u * u - 2 * v * v  # sign of |u| - |v| sqrt2
    return (1 if u > 0 else -1) * (1 if s > 0 else -1 if s < 0 else 0)


def sgn_p(P: tuple[int, int], R: tuple[int, int]) -> int:
    """Sign of P - p*R, P, R in Z[sqrt2] as (u, v), p = 2^(1/4)."""
    sP, sR = sgn_r2(*P), sgn_r2(*R)
    if sR == 0:
        return sP
    if sP == 0:
        return -sR
    if sP != sR:
        return sP
    # same sign s: P - pR = (P^2 - sqrt2 R^2)/(P + pR)
    pu, pv = P
    ru, rv = R
    P2 = (pu * pu + 2 * pv * pv, 2 * pu * pv)
    R2 = (ru * ru + 2 * rv * rv, 2 * ru * rv)
    # sqrt2 * R2 = (2*R2[1], R2[0])
    d = (P2[0] - 2 * R2[1], P2[1] - R2[0])
    return sP * sgn_r2(*d)


def w_cmp_upper(x) -> int:
    """Sign of 1 + p^2 w(x) = (1 + 2 a2 + a0 sqrt2) - p (2 a3 + a1 sqrt2)."""
    a0, a1, a2, a3 = x
    return sgn_p((1 + 2 * a2, a0), (2 * a3, a1))


def in_J(x) -> tuple[bool, bool]:
    """(w >= -1, w <= 1/p) exactly; also returns strictness via a second call."""
    a0, a1, a2, a3 = x
    lo = sgn_p((a0 + 1, a2), (a1, a3))             # w + 1 = (a0+1 + a2 r2) - p (a1 + a3 r2)
    hi = sgn_p((1 + 2 * a3, a1), (a0, a2))         # 1 - p w = (1 + 2a3 + a1 r2) - p (a0 + a2 r2)
    return lo, hi


def S(z):
    a0, a1, a2, a3 = z
    if a0 % 2 == 0:
        return (a1, a2, a3, a0 // 2)
    t = a0 + 2 * a3 + 1
    return (a0 + a1, a1 + a2, a2 + a3, t // 2)


def inverse(y):
    b, c, d, f = y
    if w_cmp_upper(y) > 0:
        return (2 * f, b, c, d)
    l = 1 + 2 * (b - c + d - f)
    return (l, b - l, c - b + l, d - c + b - l)


def main() -> None:
    results = []
    bad = 0
    for a in range(1, 416, 2):
        z = (a, 0, 0, 0)
        for _ in range(4):
            if z[0] % 2 == 0:
                bad += 1
            z = S(z)
        h = (a + 1) // 2
        if z != (3 * h - 1, 4 * h, 6 * h, 4 * h):
            bad += 1
        lo, hi = in_J(z)
        if not (lo > 0 and hi > 0):
            bad += 1
        y, steps = z, 0
        while min(y) >= 0:
            x = inverse(y)
            steps += 1
            lo, hi = in_J(x)
            if S(x) != y or lo < 0 or hi < 0:
                bad += 1
                break
            y = x
            if steps > 10000:
                bad += 1
                break
        results.append((a, steps, y))
    worst = max(results, key=lambda r: r[1])
    print(f"starts {len(results)}; check failures {bad}; max inverse steps {worst[1]} at a={worst[0]}, "
          f"endpoint {worst[2]}; a=1: {results[0][1]} steps to {results[0][2]}")
    print("steps histogram:", sorted({s for _, s, _ in results}))


if __name__ == "__main__":
    main()
