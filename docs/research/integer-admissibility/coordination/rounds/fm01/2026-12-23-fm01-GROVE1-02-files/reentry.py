"""GROVE1/02. First return after an upcrossing, no floating point."""
import json
from collections import Counter
from collections.abc import Iterator
from functools import cache
from math import comb, isqrt

type Point = tuple[int, int]
type Value = tuple[int, int, int]  # (a + sqrt(2)*b)/c, c>0


def emit(kind: str, **kw: object) -> None:
    print(json.dumps({"kind": kind, **kw}, separators=(",", ":")), flush=True)


def check(ok: bool, *context: object) -> None:
    if not ok:
        emit("failure", context=context)
        raise ArithmeticError(context)


def positive(a: int, b: int) -> bool:
    if b == 0:
        return a > 0
    if b > 0:
        return a >= 0 or 2*b*b > a*a
    return a > 0 and a*a > 2*b*b


def larger(x: Value, y: Value) -> bool:
    a,b,c = x
    d,e,f = y
    return positive(a*f-c*d,b*f-c*e)


def ppm(x: Value) -> int:
    a,b,c = x
    lo,hi = 0,1000001
    while hi-lo>1:
        j = (lo+hi)//2
        if positive(j*c-1000000*a,-1000000*b):
            hi = j
        else:
            lo = j
    return lo


def step(x: Point) -> Point:
    a,b = x
    return (a+b,b+(a+1)//2) if a%2 else (b,a//2)


def strip(x: Point) -> bool:
    a,b = x
    return positive(a+1,-b) and positive(1+2*b,-a)


def points(bound: int) -> Iterator[Point]:
    for b in range(bound):
        u = isqrt(2*b*b)
        for a in (u,u+1):
            if (a or b) and strip((a,b)):
                yield a,b


def small() -> None:
    window = {x for x in points(512) if x[0]<512}
    heads = window - {step(x) for x in window}
    check(len(window)==617 and len(heads)==128, len(window),len(heads))
    joins: dict[Point,Point] = {}
    for start in sorted(heads):
        x = start
        inside = 0
        mark = None
        while x in window:
            if x == (7,5):
                mark = inside
            inside += 1
            x = step(x)
        out = x
        cap = 32768 if mark is not None else 2048
        for t in range(1,cap+1):
            x = step(x)
            if x in window:
                check(x in heads and x not in joins.values(), start,x)
                joins[start] = x
                break
        emit("chain", start=start, inside=inside, mark=mark, exit=out, steps=t,
             hit=joins.get(start), bits=x[0].bit_length())
    closed = []
    for start in sorted(joins):
        x = start
        while x in joins:
            x = joins[x]
            if x <= start:
                if x == start:
                    closed.append(start)
                break
    emit("splice", joins=len(joins), closed=closed)


@cache
def barrier(q: int, n: int, u: int) -> Value:
    if q:
        return 1<<n,0,q**u
    # p^n M^(-u), with M^(-1)=p-1.
    a,b = ((0,1) if n%2 else (1,0))
    for _ in range(u):
        a,b = 2*b-a,a-b
    return a<<(n//2),b<<(n//2),1


def prediction(q: int) -> None:
    top = (q,0,2) if q else (2,1,2)
    unit = (1,0,1)
    states = Counter({(0,unit):1})
    for n in range(1,65):
        nxt: Counter[tuple[int,Value]] = Counter()
        for (u,peak),count in states.items():
            for v in (u,u+1):
                wall = barrier(q,n,v)
                if larger(top,wall):
                    nxt[v, wall if larger(wall,peak) else peak] += count
        states = nxt
        if n not in (8,12,16,32,64):
            continue
        for terminal in (False,True):
            a = b = 0
            c = q**n if q else 1
            counts = states if not terminal else {
                (u,barrier(q,n,u)):comb(n,u) for u in range(n+1)}
            for (_,peak),count in counts.items():
                if not larger(top,peak):
                    continue
                x,y,z = peak if larger(peak,unit) else unit
                if q:
                    a += (q*z-2*x)*(c//z)*count
                else:
                    # (top-peak)/(top-1) = 1-2*y + (1-x)*p
                    a += (1-2*y)*count
                    b += (1-x)*count
            value = a,b,(c*(q-2) if q else 1)<<n
            emit("model",q=q,n=n,terminal=terminal,value=value,ppm=ppm(value))


def observe(q: int, r: int, d: int) -> None:
    h = 1<<d
    times: Counter[int] = Counter()
    terminal = 0
    if q:
        for x in range(1,h+1,2):
            y = (q*x+r)//2
            if y<=h:
                continue
            first = 0
            for i in range(1,d*d+1):
                y = (q*y+r)//2 if y%2 else y//2
                if not first and y<=h:
                    first = i
                if i==16:
                    terminal += int(y>h)
                if i>=16 and first:
                    break
            times[first] += 1
    else:
        for a,b in points(h):
            if a%2==0 or positive(a-h,b):
                continue
            x = step((a,b))
            if not positive(x[0]-h,x[1]):
                continue
            first = 0
            for i in range(1,d*d+1):
                x = step(x)
                higher = positive(x[0]-h,x[1])
                if not higher and not first:
                    first = i
                if i==16:
                    terminal += int(higher)
                if i>=16 and first:
                    break
            times[first] += 1
    total = sum(times.values())
    alive = {t:sum(v for i,v in times.items() if i==0 or i>t)
             for t in (d,16,32,64,d*d)}
    emit("observed",q=q,r=r,d=d,exits=total,alive=alive,terminal=terminal,
         last=max(times),hist=sorted(times.items()))


def main() -> None:
    emit("start")
    for q in (0,3,5,7):
        prediction(q)
    small()
    for d in (8,12,16):
        for q,r in ((0,1),(3,1),(3,-1),(5,1),(7,1)):
            observe(q,r,d)
    emit("complete")


if __name__=="__main__":
    main()
