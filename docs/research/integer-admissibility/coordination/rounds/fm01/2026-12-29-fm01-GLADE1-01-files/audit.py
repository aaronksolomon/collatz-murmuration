"""Exact, independent branch audit. Tuple order 1,i,tau,i*tau or powers of alpha."""
from collections import Counter
from itertools import product
from math import isqrt
import json
import resource
from typing import Callable

Z = tuple[int, int, int, int]
Step = Callable[[Z], tuple[Z, int]]
N = 100_000


def opposed(z: Z, scale: int) -> tuple[Z, int]:
    a, b, c, d = z
    e = (a + b) & 1
    if e:
        if abs(scale) == 1:  # +/- ((3-tau)-2*i*tau)
            a, b, c, d = (
                1 + scale * (3*a + 2*c - 4*d),
                scale * (3*b + 2*d + 4*c),
                scale * (2*c - a + 2*b + 2*d),
                scale * (2*d - b - 2*a - 2*c),
            )
        else:  # scale/2 times u = (2-tau)-i*(1+tau)
            k = scale // 2
            a, b, c, d = (
                1 + k * (2*a + 2*c + b - 2*d),
                k * (2*b + 2*d - a + 2*c),
                k * (c - a + b + 2*d),
                k * (d - b - a - 2*c),
            )
    # 2/beta = (1-tau) + i*(1+tau)
    if (a+b) & 1:
        raise ArithmeticError(z)
    h, j = (a-b)//2, (a+b)//2
    return (h+c+d, j-c+d, -j-d, h+c), e


def tower(z: Z, sign: int) -> tuple[Z, int]:
    a, b, c, d = z
    if a & 1:
        # X + alpha*Y goes to mu*Y + alpha*(mu*X+1)/tau
        h = (1 + sign*a)//2
        return (sign*(b+2*d), h + sign*(c-a), -sign*b, -h-sign*c), 1
    return (b, a//2 + c, d, -a//2), 0


def orders(z: Z) -> list[int]:
    """Floor of log2 of each positive squared modulus by quadratic norm."""
    a, b, c, d = z
    s = a*a + a*c + 2*c*c + b*b + b*d + 2*d*d
    delta = b*c-a*d
    norm = s*s - 7*delta*delta
    if norm < 1:
        raise ArithmeticError(z)
    if delta == 0:
        return [s.bit_length()-1]*2
    # big = s + sqrt(7)*abs(delta), small = norm/big.
    root = isqrt(7*delta*delta)
    big = (s+root).bit_length()-1
    q = norm.bit_length()-1-big
    m, n = 1 << max(q, 0), norm << max(-q, 0)
    small = q if n > m*s + isqrt(7*(delta*m)**2) else q-1
    return [big, small] if delta > 0 else [small, big]


def panel(kind: str, scale: int) -> None:
    is_tower = kind == "tower"
    advance = tower if is_tower else opposed
    def step(z: Z) -> tuple[Z, int]:
        return advance(z, scale)

    cap = 10**(60 if is_tower else 40)
    fates: Counter[str] = Counter()
    cycles: dict[Z, tuple[int, int]] = {}
    fixed: list[tuple[int, int, int, list[int]]] = []
    for start in product(range(-3, 4), repeat=4):
        r = max(map(abs, start))
        if r == 0:
            continue
        seen: dict[Z, int] = {}
        z, odd, low, high = start, 0, 0, 0
        hit = None
        repeat = None
        for t in range(N+1):
            if z in seen:
                repeat = (seen[z], t)
                break
            if t == N:
                break
            if hit is None and max(map(abs, z)) > cap:
                hit = (t, odd)
                if not (is_tower or (r == 1 and abs(scale) == 1)):
                    break
            seen[z] = t
            z, bit = step(z)
            odd += bit
            w = 2*odd-t-1
            if w < low:
                low = w
            if w > high:
                high = w
            if t and t % 25000 == 0:
                print(json.dumps(dict(progress=[kind, scale, start, t])))
        fate = "exit" if hit else "cycle" if repeat and t < N else "timeout"
        fates[f"{r}-{fate}"] += 1
        row = dict(kind=kind, scale=scale, start=start, fate=fate, hit=hit,
                   repeat=repeat, end=t, odd=odd, span=high-low)
        if repeat:
            y, key, weight = z, z, 0
            for _ in range(t-repeat[0]):
                key = min(key, y)
                y, bit = step(y)
                weight += bit
            if y != z:
                raise ArithmeticError(start)
            row.update(key=key, period=t-repeat[0], weight=weight)
            if fate == "cycle":
                cycles[key] = (t-repeat[0], weight)
            else:
                print(json.dumps(dict(late=row)))
        elif t == N:
            logs = [] if is_tower else orders(z)
            row.update(orders=logs)
            fixed.append((odd, high-low, hit[0] if hit else N, logs))
        print(json.dumps(row))
    summary = dict(panel=[kind, scale], fates=dict(fates), cycles=len(cycles),
                   counts=sorted(Counter(cycles.values()).items()), survivors=len(fixed))
    if fixed:
        summary.update(odd_range=[min(fixed), max(fixed)],
                       span=[min(v[1] for v in fixed), max(v[1] for v in fixed)],
                       below_64=sum(v[0] < 64000 for v in fixed),
                       above_60=sum(v[0] > 60000 for v in fixed),
                       first=[min(v[2] for v in fixed), max(v[2] for v in fixed)])
        if not is_tower:
            summary.update(orders=[[min(v[3][i] for v in fixed),
                                    max(v[3][i] for v in fixed)] for i in (0,1)])
    print(json.dumps(summary))


if __name__ == "__main__":
    limit = 7*1024**3
    resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
    for name, scales in (("tower", (1,-1)), ("opposed", (2,6,1,-1))):
        for k in scales:
            panel(name, k)
