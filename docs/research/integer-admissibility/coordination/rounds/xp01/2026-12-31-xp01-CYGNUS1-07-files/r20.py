import math


def elems_of_norm(D, n):
    """Elements a + b*omega of norm n in the order of discriminant -D."""
    out = []
    if D % 4 == 0:
        k = D // 4  # omega^2 = -k, N(a+b w) = a^2 + k b^2
        for b in range(-int(math.isqrt(n)) - 1, int(math.isqrt(n)) + 2):
            r = n - k * b * b
            if r < 0:
                continue
            a = math.isqrt(r)
            if a * a == r:
                out += {(a, b), (-a, b)}
    else:
        k = (D + 1) // 4  # omega^2 = omega - k, N(a + b w) = a^2 + a b + k b^2
        bmax = int(math.isqrt(4 * n // D + 1)) + 2
        for b in range(-bmax, bmax + 1):
            for a in range(-3 * (n + 2) - 3 * abs(b), 3 * (n + 2) + 3 * abs(b) + 1):
                if a * a + a * b + k * b * b == n:
                    out.append((a, b))
    return sorted(set(out))


def mul(D, x, y):
    a, b = x
    c, d = y
    if D % 4 == 0:
        k = D // 4
        return (a * c - k * b * d, a * d + b * c)
    k = (D + 1) // 4
    # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2, w^2 = w - k
    return (a * c - k * b * d, a * d + b * c + b * d)


def divisible(D, x, beta):
    """Is x in beta * R?  x / beta = x * conj(beta) / N(beta)."""
    a, b = beta
    if D % 4 == 0:
        conj = (a, -b)
    else:
        conj = (a + b, -b)  # conj(w) = 1 - w
    p = mul(D, x, conj)
    n = mul(D, beta, conj)[0]
    return p[0] % n == 0 and p[1] % n == 0


for D in range(3, 401):
    if D % 4 not in (0, 3):
        continue
    betas = elems_of_norm(D, 2)
    if not betas:
        continue
    mus = elems_of_norm(D, 4)
    hits = []
    for beta in betas:
        for mu in mus:
            if divisible(D, (mu[0] - 1, mu[1]), beta):
                tr = 2 * mu[0] + (0 if D % 4 == 0 else mu[1])
                hits.append((beta, mu, tr))
    print(f"D={D}: elements of norm 2: {betas}; critical (beta, mu, trace of mu): {hits}")
