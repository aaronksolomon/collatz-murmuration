"""Run 1 of CITRINE1/01: the mediant sequence for 3^k1 against 2^(k1+k2)."""
from fractions import Fraction

LIMIT: int = 40000
VEGA: list[tuple[int, int]] = [
    (2, 1), (7, 4), (12, 7), (53, 31), (94, 55), (253, 148), (412, 241),
    (665, 389), (971, 568), (15601, 9126), (31867, 18641),
]


def side(k1: int, k2: int) -> int:
    """Sign of 3^k1 - 2^(k1+k2): +1 means lambda > 1 (PG), -1 means lambda < 1 (PP)."""
    a, b = 3 ** k1, 2 ** (k1 + k2)
    return (a > b) - (a < b)


def lam(k1: int, k2: int, digits: int = 15) -> str:
    scaled = (3 ** k1 * 10 ** digits) // 2 ** (k1 + k2)
    text = str(scaled).rjust(digits + 1, "0")
    return text[:-digits] + "." + text[-digits:]


def mediants(limit: int) -> list[tuple[int, int, int]]:
    low, high = (0, 1), (1, 0)
    out: list[tuple[int, int, int]] = [(0, 1, -1), (1, 0, 1)]
    while True:
        new = (low[0] + high[0], low[1] + high[1])
        if new[0] > limit:
            return out
        s = side(*new)
        out.append((new[0], new[1], s))
        if s < 0:
            low = new
        else:
            high = new


def convergents(limit: int) -> list[tuple[int, int]]:
    """Convergents n/u of log2(3) with u <= limit, from exact comparisons only."""
    seq = mediants(limit)
    out: list[tuple[int, int]] = []
    prev_side = 0
    last: tuple[int, int] | None = None
    for k1, k2, s in seq[2:]:
        if prev_side and s != prev_side and last is not None:
            out.append(last)
        prev_side, last = s, (k1, k2)
    return out


def main() -> None:
    seq = mediants(LIMIT)
    table = {(k1, k2): s for k1, k2, s in seq}
    conv = set(convergents(LIMIT))
    print("mediant sequence, k1 <= %d: %d entries" % (LIMIT, len(seq)))
    for k1, k2, s in seq:
        tag = "PG" if s > 0 else "PP"
        mark = "convergent" if (k1, k2) in conv else ""
        print(f"{k1:6d} {k2:6d} {k1 + k2:6d} {tag} {lam(k1, k2)} {mark}")
    print("VEGA1/03 pairs:")
    for q, p in VEGA:
        s = side(q, p)
        tag = "PG" if s > 0 else "PP"
        print(
            f"({q},{p}) n/u={Fraction(q + p, q)} side={tag} "
            f"in_sequence={(q, p) in table} convergent={(q, p) in conv} lambda={lam(q, p)}"
        )


if __name__ == "__main__":
    main()
