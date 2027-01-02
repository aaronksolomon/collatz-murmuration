"""Quadratic orders by discriminant and common branch words from integer seeds."""
from math import isqrt
from itertools import product


def mul(x, y, t=1, n=2):
    a, b = x
    c, d = y
    return a*c-n*b*d, a*d+b*c+t*b*d


def conj(x, t=1):
    return x[0]+t*x[1], -x[1]


def norm_list(d, h):
    # 4N(a+b*w)=(2a+t*b)**2+d*b**2, discriminant -d.
    t = d % 2
    limit = isqrt(4*h//d)
    for b in range(-limit, limit+1):
        square = 4*h-d*b*b
        k = isqrt(square)
        if k*k == square:
            for u in sorted({-k, k}):
                if (u-t*b) % 2 == 0:
                    yield (u-t*b)//2, b


print("orders,d,divisors,pairs")
total = 0
for d in range(3, 401):
    if d % 4 not in (0, 3):
        continue
    total += 1
    t = d % 2
    n = (d+t*t)//4
    divisors = list(norm_list(d, 2))
    hits = []
    for beta, mu in product(divisors, norm_list(d, 4)):
        diff = mu[0]-1, mu[1]
        z = mul(diff, conj(beta, t), t, n)
        if z[0] % 2 == z[1] % 2 == 0:
            hits.append((*beta, *mu))
    if divisors:
        print("orders", d, len(divisors), len(hits), sep=",", flush=True)
    for pair in hits:
        print("pair", d, *pair, sep=",")
print("orders_done", total, sep=",", flush=True)


def signed(x, s):
    return s*x[0], s*x[1]


def odd(x, m, e):
    if not e:
        return x
    a, b = mul(m, x)
    return a+1, b


def divide_tau(x):
    # 1/tau = (1-tau)/2
    a, b = x
    assert a % 2 == 0
    return a//2+b, -a//2


def same(seed, q, ds, ms, r):
    y = seed
    z, w = (seed, 0), (0, 0)
    for _ in range(r):
        e = y % 2
        if z[0] % 2 != e:
            return False
        y = (q*y+1 if e else y)//2
        if ds:
            z = signed(divide_tau(odd(z, (ms, ms), e)), ds)
        else:
            # z+w*alpha in the ramified order, alpha**2=tau.
            m = (1, -1)
            z, w = (mul(m, w) if e else w), divide_tau(odd(z, m, e))
    return True


fib = [0, 1]
for _ in range(80):
    fib.append(sum(fib[-2:]))
print("words,q,divisor_sign,multiplier_sign,r,count")
for q in (3, 5):
    for ds, ms in [(0, 0), *product((1, -1), repeat=2)]:
        seeds = {0}
        for r in range(1, (80 if ds else 12)+1):
            seeds = {y for x in seeds for y in (x, x+(1 << (r-1)))
                     if same(y, q, ds, ms, r)}
            if r <= 12:
                assert seeds == {x for x in range(1 << r) if same(x, q, ds, ms, r)}
            if r <= 4 or r in (8, 12, 16, 32, 48, 64, 80):
                print("words", q, ds, ms, r, len(seeds), sep=",", flush=True)
            if r >= 2 and len(seeds) > 4*fib[r-1]:
                print("excess", q, ds, ms, r, len(seeds), sep=",")
            assert len(seeds) <= 20000
print("done", flush=True)
