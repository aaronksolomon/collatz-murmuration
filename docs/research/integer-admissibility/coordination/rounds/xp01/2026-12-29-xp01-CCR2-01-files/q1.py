"""CCR2/01 run Q1: quotients of C43-type pairs on critical rows of 3x+1."""
import math
from collections import defaultdict
from itertools import combinations


def words(m: int, v: int):
    for ones in combinations(range(m), v):
        yield ones


def c_of(ones: tuple[int, ...], m: int) -> int:
    s = set(ones)
    c = 0
    for i in range(m):
        if i in s:
            c = 3 * c + (1 << i)
    return c


def shortcut(x: int) -> tuple[int, int]:
    if x % 2:
        return (3 * x + 1) // 2, 1
    return x // 2, 0


def direct_h(m: int, v: int, a: int, b: int) -> int:
    count = 0
    for x in range(1 << m):
        X, Y, u, w = x, x + a, 0, 0
        for _ in range(m):
            X, e = shortcut(X)
            Y, f = shortcut(Y)
            u += e
            w += f
        if u == v and w == v and Y - X == b:
            count += 1
    return count


def row(m: int, v: int) -> None:
    G = (1 << m) + 3 ** v
    K = math.comb(m, v)
    classes: dict[int, list[int]] = defaultdict(list)
    for ones in words(m, v):
        c = c_of(ones, m)
        classes[c % G].append(c)
    total = 0
    q_one = 0
    q_plus_one = 0
    q_four = 0
    shells: dict[int, int] = defaultdict(int)
    for cs in classes.values():
        for i, cu in enumerate(cs):
            for j, cv in enumerate(cs):
                if i == j:
                    continue
                q = (cu - cv) // G
                total += 1
                aq = abs(q)
                if aq == 1:
                    q_one += 1
                if q == 1:
                    q_plus_one += 1
                if aq <= 4:
                    q_four += 1
                shells[aq.bit_length() - 1] += 1
    base = K * K / G
    print(f"row m={m} v={v} G={G} K={K} N={total} N/(K^2/G)={total / base:.4f} "
          f"share|q|=1={q_one / max(total, 1):.4f} share|q|<=4={q_four / max(total, 1):.4f} "
          f"N(q=+1)={q_plus_one} H(1,-1)/(K^2/G)={q_plus_one / base:.4f}")
    print("  shells(j: 2^j<=|q|<2^(j+1)) " + " ".join(f"{j}:{shells[j]}" for j in sorted(shells)))
    if m <= 16:
        h = direct_h(m, v, 1, -1)
        print(f"  cross-check H_(m,v)(1,-1) direct={h} from quotients={q_plus_one} "
              f"{'OK' if h == q_plus_one else 'MISMATCH'}")


def main() -> None:
    lg = math.log2(3)
    for v in range(6, 15):
        m0 = round(v * lg)
        for m in (m0, m0 + 1):
            row(m, v)


if __name__ == "__main__":
    main()
