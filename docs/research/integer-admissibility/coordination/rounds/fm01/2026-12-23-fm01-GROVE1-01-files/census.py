"""FM01 GROVE1. Exact native inverse and tower checks. Python 3.12, stdlib."""
from collections import Counter
from collections.abc import Iterator
from functools import cache
from itertools import product
from math import isqrt
import json
import sys

type Vec = tuple[int, ...]


def emit(kind: str, **kw: object) -> None:
    print(json.dumps(dict(kind=kind, **kw), separators=(",", ":")), flush=True)


def check(ok: bool, *witness: object) -> None:
    if not ok:
        emit("failure", witness=witness)
        raise ArithmeticError(witness)


def inflow(q: int, r: int, bound: int, depth: int) -> None:
    allowed = {(r * pow(2, a, q)) % q for a in range(q)}
    total, active = [0]*(depth+1), [0]*(depth+1)

    def visit(y: int, d: int) -> None:
        total[d] += 1
        if y % q not in allowed:
            return
        active[d] += 1
        if d == depth:
            return
        for a in range(1, bound+1):
            x, rem = divmod((y << a)-r, q)
            if rem == 0 and x > 0:
                check(x % 2 == 1 and q*x+r == y << a, q, r, y, a, x)
                visit(x, d+1)
    visit(1, 0)
    emit("inflow", q=q, r=r, B=bound, total=total, active=active)


def mul_pi(x: Vec) -> Vec:
    return (2*x[-1], *x[:-1])


def add(x: Vec, y: Vec) -> Vec:
    return tuple(a+b for a, b in zip(x, y, strict=True))


def one(m: int) -> Vec:
    return (1,)+(0,)*(m-1)


def times(x: Vec, q: int) -> Vec:
    return (x[0]*q,) if len(x)==1 else add(x, mul_pi(x))


def step(x: Vec, q: int = 0) -> Vec:
    v = add(times(x, q), one(len(x))) if x[0] % 2 else x
    check(v[0] % 2 == 0, x, v)
    return (*v[1:], v[0]//2)


def sub(x: Vec, y: Vec) -> Vec:
    return tuple(a-b for a, b in zip(x, y, strict=True))


def sign(x: Vec) -> int:
    # Nested integer square roots give floor(2**bits * 2**(1/m)).
    if not any(x):
        return 0
    bits = 16
    while True:
        h = 1 << bits
        v = 2*h**len(x)
        for _ in range(len(x).bit_length()-1):
            v = isqrt(v)
        lo = hi = 0
        for j, c in enumerate(x):
            a = c * h**(len(x)-1-j)
            lo += a*(v+(c<0))**j
            hi += a*(v+(c>0))**j
        if lo > 0 or hi < 0:
            return 1 if lo > 0 else -1
        bits *= 2


def conj(x: Vec) -> Vec:
    return tuple((-1)**i*a for i, a in enumerate(x))


def in_strip(x: Vec) -> bool:
    w = conj(x)
    return sign(add(w, one(len(x)))) >= 0 and sign(sub(one(len(x)), mul_pi(w))) >= 0


def inverse(y: Vec) -> Vec:
    m = len(y)
    d = sign(add(mul_pi(mul_pi(conj(y))), one(m)))
    check(d != 0, y)
    x = mul_pi(y)
    if d < 0:
        u = sub(x, one(m))
        x = (0,)*m
        for _ in range(m//2):
            x = add(x, sub(mul_pi(u), u))
            u = mul_pi(mul_pi(u))
    check(step(x)==y and in_strip(x), y, x)
    return x


def box(m: int, size: int) -> None:
    # Examine all strip vertices, including sources whose next step exits.
    vertices: set[Vec] = set()
    for a in range(size):
        for tail in product(range(size), repeat=m-1):
            x = (a, *tail)
            if any(x) and in_strip(x):
                vertices.add(x)
        if (a+1) % (256 if m==2 else 8) == 0:
            emit("box_progress", m=m, slices=a+1, strip=len(vertices))
    images: dict[Vec, Vec] = {}
    holes = set()
    for x in sorted(vertices):
        y = step(x)
        check(in_strip(y) and y not in images and inverse(y) == x, x, y)
        images[y] = x
        z = inverse(x)
        if min(z) < 0:
            holes.add(x)
    check(not holes if m==2 else (4,4,0,0) in holes, m, len(holes))
    if m == 4:
        check(inverse((4,4,0,0))==(1,3,1,-1), "witness")
    seen = set()
    exits: Counter[int] = Counter()
    certified = 0
    for start in sorted(vertices-images.keys()):
        y = start
        length = 0
        while y in vertices:
            check(y not in seen, start, y)
            seen.add(y)
            length += 1
            y = step(y)
        exits[length] += 1
        if start in holes:
            certified += length
    rings = []
    for start in sorted(vertices-seen):
        if start in seen:
            continue
        y = start
        n = u = 0
        while y not in seen:
            check(y in vertices, start, y)
            seen.add(y)
            n += 1
            u += y[0] % 2
            y = step(y)
        check(y==start, start, y)
        rings.append([start,n,u])
    check(seen==vertices, m)
    emit("box", m=m, side=size, strip=len(vertices), missing=len(holes),
         certified=certified, paths=sum(exits.values()), longest=max(exits,default=0),
         rings=rings)


def det(rows: tuple[Vec, ...]) -> int:
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i*c*det(tuple(r[:i]+r[i+1:] for r in rows[1:]))
               for i,c in enumerate(rows[0]))


@cache
def divisor(m: int, q: int, n: int, u: int) -> tuple[Vec, int, tuple[Vec, ...]]:
    a = b = one(m)
    for _ in range(n):
        a = mul_pi(a)
    for _ in range(u):
        b = times(b, q)
    d = sub(a,b)
    cols = [d]
    for _ in range(m-1):
        cols.append(mul_pi(cols[-1]))
    mat = tuple(zip(*cols, strict=True))
    norm = det(mat)
    check(norm != 0, m, q, n, u)
    # Column replacements in Cramer's rule, cached by row.
    inv = tuple(tuple(det(tuple(r[:i]+(int(j==k),)+r[i+1:]
                         for k,r in enumerate(mat))) for j in range(m)) for i in range(m))
    return d, norm, inv


def primitive(n: int) -> Iterator[Vec]:
    # Lexicographically least rotations with full period.
    a = [0]*(n+1)

    def extend(t: int, p: int) -> Iterator[Vec]:
        if t > n:
            if p == n:
                yield tuple(a[1:])
            return
        a[t] = a[t-p]
        yield from extend(t+1, p)
        if a[t-p]==0:
            a[t] = 1
            yield from extend(t+1, t)
    yield from extend(1,1)


def census(m: int, q: int, limit: int) -> None:
    totals = {}
    for n in range(1,limit+1):
        count = real = integral = 0
        hits = []
        good = {u for u in range(1,n+1) if sign(divisor(m,q,n,u)[0]) > 0}
        for w in primitive(n):
            count += 1
            u = sum(w)
            if u not in good:
                continue
            real += 1
            _, norm, inv = divisor(m,q,n,u)
            b, rho = one(m), (0,)*m
            for bit in w:
                if bit:
                    rho = add(times(rho,q), b)
                b = mul_pi(b)
            num = tuple(sum(a*c for a,c in zip(row,rho,strict=True)) for row in inv)
            if any(a % norm for a in num):
                continue
            integral += 1
            x = tuple(a//norm for a in num)
            if min(x)<0 or not any(x):
                continue
            y = x
            for j,bit in enumerate(w):
                check(y[0]%2==bit and (not j or y!=x), x, w, j, y)
                if m>1:
                    check(in_strip(y), x, w, y)
                y = step(y,q)
            check(y==x,x,w,y)
            hits.append([u,abs(norm),x,''.join(map(str,w))])
        totals[n] = count
        check(sum(d*v for d,v in totals.items() if n%d==0)==2**n,n,totals)
        emit("cycles",m=m,q=q,n=n,primitive=count,positive_gap=real,
             integral=integral,hits=hits)


def near(m: int, q: int) -> None:
    # First n on either side, plus successive records in multiplicative distance.
    best = None
    for u in range(1,33):
        a = b = one(m)
        for _ in range(u):
            a = times(a,q)
        n = 0
        while sign(sub(a,b))>0:
            n += 1
            b = mul_pi(b)
        for t in (n-1,n):
            d, norm, _ = divisor(m,q,t,u)
            # Compare M^u/B^t or its reciprocal using signed powers.
            nu, nt = (u,t) if t<n else (-u,-t)
            if best is not None:
                du, dt = nu-best[0], nt-best[1]
                l = h = one(m)
                for _ in range(abs(du)):
                    if du>0:
                        l = times(l,q)
                    else:
                        h = times(h,q)
                for _ in range(abs(dt)):
                    if dt>0:
                        h = mul_pi(h)
                    else:
                        l = mul_pi(l)
                if sign(sub(l,h)) >= 0:
                    continue
            best = nu, nt
            emit("record", m=m,q=q,n=t,u=u,D=d,I=abs(norm))


def main() -> None:
    emit("start",python=sys.version)
    for q,t in ((3,2),(5,4),(7,3)):
        for r in (1,-1):
            inflow(q,r,30,3)
            inflow(q,r,t*q,3)
            inflow(q,r,t*q-1,{3:21,5:9,7:11}[q])
    for m,q in ((1,3),(1,5),(1,7),(2,0),(4,0)):
        near(m,q)
    for m,q in ((1,7),(2,0),(4,0)):
        census(m,q,18)
    box(2,512)
    box(4,16)
    emit("complete")


if __name__=="__main__":
    main()
