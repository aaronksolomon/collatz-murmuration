"""Finite controls for the short-shift and upper truncation arguments."""


def changes(x: int, j: int) -> list[int]:
    bits = format(x % (1 << j), f"0{j}b")[::-1]
    return [i for i in range(1, j) if bits[i] != bits[i - 1]]


def short_blocks(j: int) -> int:
    n = j - 1
    upper = n + n // 3
    best = [3 * n] * 3
    for x in range(1, 1 << j, 2):
        a, b, c = (changes(x * k, j) for k in (1, 3, 9))
        doubles = sorted(set(a).intersection(b))
        if any(v - u < 3 for u, v in zip([0] + doubles, doubles)):
            raise ArithmeticError(("spacing", j, x, doubles))
        score = len(a) + len(b)
        if score > upper or (9 * x % (1 << j) == 1 and score != upper):
            raise ArithmeticError(("pair", j, x, score))
        running = 0
        for i, indices in enumerate((a, b, c)):
            running += sum(k >= 2 for k in indices)
            best[i] = min(best[i], running)
        if x == 1 and best != [0, 1, 3]:
            raise ArithmeticError(("unit", j, best))
    if best != [0, 1, 3]:
        raise ArithmeticError(("minimum", j, best))
    print("short blocks", j, best, upper)
    return 1 << n


def rows_at_width(j: int) -> int:
    modulus = 1 << j
    rows = (16 * j + 24) // 25
    signs = (1, -1)
    totals = [0, 0]
    bottom = omitted = full = 0
    x = 1
    for t in range(rows):
        for i, sign in enumerate(signs):
            y = sign * x % modulus
            totals[i] += ((y ^ (y << 1)) & (modulus - 2)).bit_count()
        y = 3 * x
        padded = x ^ (x << 1)
        high = (padded >> j).bit_count()
        next_high = ((y ^ (y << 1)) >> j).bit_count()
        width = 1 + max(0, y.bit_length() + 1 - j)
        if 2 * high + next_high > 2 * width:
            raise ArithmeticError(("block width", j, t))
        full += padded.bit_count()
        bottom += padded & 1
        omitted += high
        x = y
    if bottom != rows or bottom + totals[0] + omitted != full:
        raise ArithmeticError(("pads", j, totals, full, omitted))
    for shift in (-2, -1, 1, 2, 3):
        pair = []
        for sign in signs:
            x = sign * pow(3, shift, modulus) % modulus
            score = 0
            for _ in range(rows):
                score += ((x ^ (x >> 1)) & ((modulus >> 1) - 1)).bit_count()
                x = x * 3 % modulus
            pair.append(score)
        if min(pair) < min(totals):
            raise ArithmeticError(("shift", j, shift, pair, totals))
    return rows


def run() -> None:
    count = sum(short_blocks(j) for j in range(8, 17))
    edges = 0
    for j in range(8, 1025):
        edges += rows_at_width(j)
        if j % 128 == 0:
            print("through", j, edges)
    print("complete", count, 1024 - 7, edges)


if __name__ == "__main__":
    run()
