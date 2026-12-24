"""GROVE1 / 02. Independent replay and exact conditional forecasts."""
import json
from functools import cache

H, N = 512, 81


def emit(kind: str, **kw: object) -> None:
    print(json.dumps(dict(kind=kind, **kw), separators=(",", ":")), flush=True)


def step(s: int) -> int:
    t, bit = divmod(s, 2)
    return t*5+3 if bit else t


@cache
def words(twice: int, n: int) -> int:
    # Count fair homogeneous continuations, checking time zero too.
    if twice <= 2*H:
        return 0
    counts = [1]
    wall = 2*H
    low = 0
    value = twice
    for _ in range(n):
        wall *= 2
        if value <= wall:
            low += 1
            value *= 5
        counts = [a+b for a,b in zip([0]+counts, counts+[0])]
        counts[:low] = [0]*low
    return sum(counts)


def main() -> None:
    live = {x:step(x) for x in range(1,H+1) if step(x)>H}
    emit("start", exits=len(live), scale=str(1<<N))
    expected = sum(words(2*y,N) for y in live.values())
    for j in range(N):
        even = odd = shift = 0
        returns = []
        nxt = {}
        for x,y in live.items():
            a = words(y,N-j-1)
            b = words(5*y,N-j-1)
            if y%2:
                odd += b-a
                shift += 2*(words(5*y+1,N-j-1)-b)
            else:
                even += b-a
            z = step(y)
            if z>H:
                nxt[x] = z
            else:
                returns.append(x)
        emit("step", j=j, alive=len(live), forecast=str(expected),
             parity=str((odd-even)<<j), shift=str(shift<<j), hits=returns)
        expected += (odd-even+shift)<<j
        live = nxt
        if expected != sum(words(2*y,N-j-1) for y in live.values())<<(j+1):
            raise ArithmeticError(j)
    emit("complete", alive=len(live), forecast=str(expected), survivors=list(live))


if __name__=="__main__":
    main()
