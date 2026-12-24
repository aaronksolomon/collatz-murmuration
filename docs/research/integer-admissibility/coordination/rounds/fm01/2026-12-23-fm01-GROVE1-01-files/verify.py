"""Verify quartic witnesses forward, without the search, inverse, or sign code."""
import json
from pathlib import Path

type Vec = tuple[int, int, int, int]


def main() -> None:
    scale = 10**18
    low = 1189207115002721066
    high = low+1
    if not low**4 < 2*scale**4 < high**4:
        raise ArithmeticError("invalid isolating interval")
    lines = Path("run2.jsonl").read_text(encoding="utf-8").splitlines()
    tested = 0
    steps = 0
    for row in map(json.loads, lines):
        if "start" not in row:
            continue
        a = row["start"]
        k = row["k"]
        x: Vec = tuple(row["terminal"])
        if a != 2*tested+1 or k < 1 or k > 59 or min(x) >= 0:
            raise ValueError(row)
        # Bound w(x) strictly between -1 and 1/p using integer endpoints.
        c = [v*(-1)**j*scale**(3-j) for j,v in enumerate(x)]
        lo = sum(min(v*low**j,v*high**j) for j,v in enumerate(c))
        hi = sum(max(v*low**j,v*high**j) for j,v in enumerate(c))
        if lo <= -(scale**3) or hi*high >= scale**4:
            raise ArithmeticError(row)
        for _ in range(k):
            b,c1,d,f = x
            if b % 2:
                x = b+c1,c1+d,d+f,f+(b+1)//2
            else:
                x = c1,d,f,b//2
        h = (a+1)//2
        if x != (3*h-1,4*h,6*h,4*h):
            raise ArithmeticError((row,x))
        tested += 1
        steps += k
        if tested % 32 == 0:
            print(tested,steps,flush=True)
    if tested != 208:
        raise ValueError(tested)
    print("complete",tested,steps,flush=True)


if __name__ == "__main__":
    main()
