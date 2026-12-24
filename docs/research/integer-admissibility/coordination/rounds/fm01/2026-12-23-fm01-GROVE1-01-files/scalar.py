"""Quartic scalar starts. Independent nested quadratic signs and inverse formula."""
import json
from collections import Counter

type State = tuple[int, int, int, int]


def emit(**kw: object) -> None:
    print(json.dumps(kw, separators=(",", ":")), flush=True)


def check(flag: bool, *context: object) -> None:
    if not flag:
        emit(failure=context)
        raise ArithmeticError(context)


def sign2(u: int, v: int) -> int:
    """Sign of u + v sqrt(2)."""
    if u == 0:
        return (v > 0)-(v < 0)
    if u < 0:
        return -sign2(-u, -v)
    return 1 if v >= 0 or u*u > 2*v*v else -1


def sign4(a: int, b: int, c: int, d: int) -> int:
    """Sign of a - bp + cp^2 - dp^3, p fourth root of 2."""
    s = sign2(a, c)
    t = sign2(b, d)
    if s == 0:
        return -t
    if s != t:
        return s
    # Compare (a+c sqrt(2))^2 - sqrt(2) (b+d sqrt(2))^2.
    return s * sign2(a*a+2*c*c-4*b*d, 2*a*c-b*b-2*d*d)


def strip(x: State) -> bool:
    a,b,c,d = x
    return sign4(a+1,b,c,d) >= 0 and sign4(1+2*d,a,b,c) >= 0


def step(x: State) -> State:
    a,b,c,d = x
    if a % 2:
        return a+b,b+c,c+d,d+(a+1)//2
    return b,c,d,a//2


def pre(y: State) -> State:
    a,b,c,d = y
    mark = sign4(1+2*c,2*d,a,b)
    check(mark!=0, y)
    if mark > 0:
        x = (2*d,a,b,c)
    else:
        h = 1+2*(a-b+c-d)
        x = (h,a-h,b-a+h,c-b+a-h)
    check(strip(x) and step(x)==y, y, x)
    return x


def main() -> None:
    counts: Counter[str] = Counter()
    for start in range(1,416,2):
        y = (start,0,0,0)
        for _ in range(4):
            check(y[0] % 2 == 1, start, y)
            y = step(y)
        check(strip(y), start, y)
        x = y
        result = "undecided"
        for k in range(1,257):
            x = pre(x)
            if min(x) < 0:
                result = "hole"
                break
            if x == y:
                result = "periodic"
                break
        counts[result] += 1
        emit(start=start, k=k, result=result, terminal=x)
    emit(complete=dict(counts))


if __name__=="__main__":
    main()
