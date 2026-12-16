"""OO01, comparison C: exact fourth-power structure and paired map checks."""

from collections import Counter
from A import block, divide, graph, label, mul, power, split


def strip(h: int, q: int) -> tuple[int, int]:
    parts = [0] * q
    x = h
    while x:
        j = x.bit_length() - 1
        parts[j % q] ^= 1 << (j // q)
        x ^= 1 << j
    g = 0
    for r in parts:
        while r:
            g, r = r, divide(g, r)[1]
    if not g:
        return 0, 0
    a, rem = divide(h, power(g, q))
    if rem:
        raise ValueError(h)
    return a, g


def search(seed: int, q: int) -> None:
    hs = [mul(5, seed) ^ 1]
    for _ in range(512):
        hs.append(block(hs[-1], 7, 1)[0])
    seen = {}
    count = Counter()
    reported = set()
    for gap in range(33):
        for i in range(513 - gap * q):
            reduced, c = strip(hs[i] ^ (hs[i + gap * q] if gap else 0), q)
            if reduced % 2 == 0 or reduced.bit_length() > 37:
                continue
            k, j0 = split(reduced, 7, q)
            for j in range(q) if gap else [j0]:
                a = mul(k, power(7, j))
                if a.bit_length() > 37 or a in reported:
                    continue
                if a not in seen:
                    if len(seen) >= 400:
                        continue
                    if len(seen) % 32 == 0:
                        print("progress", hex(seed), q, gap, i, len(seen))
                    nodes, ed = graph(7, q, a)
                    tag = label(ed) if ed else "open"
                    seen[a] = (nodes if ed else [], tag)
                    count[tag] += 1
                    if ed:
                        print("closed", hex(seed), q, a, len(nodes), tag)
                nodes, tag = seen[a]
                if not nodes:
                    continue
                for s, (jj, beta) in enumerate(nodes):
                    alpha = mul(k, power(7, jj))
                    p, rem = divide(hs[i] ^ beta, alpha, q)
                    if rem or divide(hs[i + gap * q] ^ beta, alpha, q)[1]:
                        continue
                    _, ed = graph(7, q, a)
                    reported.add(a)
                    print("match", hex(seed), q, a, i, gap, s, p, tag)
                    if len(nodes) <= 64:
                        print("table", q, a, nodes, list(map(tuple, ed)))
                    if tag != "negative":
                        path = []
                        h = hs[i]
                        for z in range(41):
                            j1, b1 = nodes[s]
                            if h != mul(mul(k, power(7, j1)), power(p, q)) ^ b1:
                                raise ValueError(path)
                            path.append((s, p))
                            if z < 40:
                                s, e, b, _ = ed[2 * s + (p & 1)]
                                p = mul(p >> 1, power(7, e)) ^ b
                                h = block(h, 7, q)[0]
                        print("trace", hex(seed), a, path)
                    break
        if reported and gap == 0:
            break
        if len(seen) >= 400:
            break
    print("result", hex(seed), q, len(seen), dict(count), sorted(reported))


def linear(p: int) -> int:
    return mul(7, p >> 2) ^ (p & 1) ^ (3 * ((p >> 1) & 1))


def verify() -> None:
    for a, states in [(7, [0, 2]), (35, [0, 2, 4]), (107, [0, 2, 4])]:
        nodes, ed = graph(7, 4, a)
        k = split(a, 7, 4)[0]
        for s in states:
            for p in range(256):
                j, beta = nodes[s]
                h = mul(mul(k, power(7, j)), power(p, 4)) ^ beta
                v, y = s, p
                loop = not s and not p & 1
                for _ in range(1 if loop else 2):
                    v, e, b, _ = ed[2 * v + (y & 1)]
                    y = mul(y >> 1, power(7, e)) ^ b
                    h = block(h, 7, 4)[0]
                    j, beta = nodes[v]
                    if h != mul(mul(k, power(7, j)), power(y, 4)) ^ beta:
                        raise ValueError((a, s, p))
                if loop:
                    if v or y != mul(7, p >> 1):
                        raise ValueError("loop")
                elif (
                    v not in states
                    or bool(v) != (bool(s) ^ bool(p & 2))
                    or y != linear(p)
                ):
                    raise ValueError((a, s, p, v, y))
        print("paired", a, 256 * len(states))
    for d in range(1, 13):
        period = 1 << d.bit_length()
        trapped = 0
        for p in range(1 << d, 2 << d):
            z = 0
            y = p
            stop = None
            for i in range(period):
                if i and (y, z) == (p, 0):
                    raise ValueError("short")
                if stop is None and not z and not y & 1:
                    stop = i
                y, z = linear(y), z ^ ((y >> 1) & 1)
            if (y, z) != (p, 0):
                raise ValueError("period")
            if stop is None:
                trapped += 1
                if not divide(p, 7)[1] or d in (2, 4, 5, 8, 9):
                    raise ValueError(p)
            elif p == 11:
                raise ValueError("control")
        print("degree", d, period, trapped)
    _, ed = graph(7, 4, 11)
    for p in (121, 91, 38):
        f, rem = divide(mul(11, power(p, 4)) ^ 1, 5)
        if rem:
            raise ValueError("native")
        y, s = p, 0
        path = []
        for i in range(21):
            path.append((s, y, divide(y, 7)[1], f))
            if i < 20:
                s, e, b, _ = ed[2 * s + (y & 1)]
                y = mul(y >> 1, power(7, e)) ^ b
                for _ in range(4):
                    f = (mul(7, f) ^ 1) >> 1 if f & 1 else f >> 1
                if not s and (mul(5, f) ^ 1) != mul(11, power(y, 4)):
                    raise ValueError("root")
        print("control", p, path)


if __name__ == "__main__":
    verify()
    for start in [0x129, 0x4F65]:
        for size in [4, 8, 16]:
            search(start, size)
    print("complete C")
