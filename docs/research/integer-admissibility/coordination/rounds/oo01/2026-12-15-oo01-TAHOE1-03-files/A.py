"""OO01 TAHOE1/03. Little-endian polynomial masks in characteristic two."""

from collections import Counter
from functools import cache
from typing import NamedTuple


def mul(a: int, b: int) -> int:
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
    return z


def divide(a: int, b: int, q: int = 1) -> tuple[int, int]:
    """Write a = b * c(x^q) + r with no pivot monomials in r."""
    c = 0
    for i in range((a.bit_length() - b.bit_length()) // q, -1, -1):
        if a >> (i * q + b.bit_length() - 1) & 1:
            a ^= b << (i * q)
            c |= 1 << i
    return c, a


def block(h: int, m: int, q: int) -> tuple[int, int]:
    u = 0
    for _ in range(q):
        if h & 1:
            h = (h ^ 3) >> 1
        else:
            h = mul(h, m) >> 1
            u += 1
    return h, u


class Edge(NamedTuple):
    dst: int
    e: int
    b: int
    u: int


@cache
def power(m: int, j: int) -> int:
    return 1 if j == 0 else mul(m, power(m, j - 1))


def split(a: int, m: int, q: int) -> tuple[int, int]:
    j = 0
    while a and not divide(a, m)[1]:
        a = divide(a, m)[0]
        j += 1
    return a, j % q


def graph(m: int, q: int, base: int):
    k, j0 = split(base, m, q)
    nodes = [(j0, 0)]
    ids = {nodes[0]: 0}
    edges = []
    for j, beta in nodes:
        alpha = mul(k, power(m, j))
        for a in (0, 1):
            z, u = block(beta ^ (alpha * a), m, q)
            e, jj = divmod(j + u, q)
            b, rem = divide(z, mul(k, power(m, jj)), q)
            key = jj, rem
            if key not in ids:
                if len(nodes) >= 512 or rem.bit_length() > 97:
                    return nodes, None
                ids[key] = len(nodes)
                nodes.append(key)
            edges.append(Edge(ids[key], e, b, u))
    return nodes, edges


def label(edges: list[Edge]) -> str:
    n = len(edges) // 2
    d = [0] * n
    for _ in range(n):
        changed = False
        for i, (dst, e, _, _) in enumerate(edges):
            new = d[i // 2] + 2 * e - 1
            if new < d[dst]:
                d[dst] = new
                changed = True
        if not changed:
            break
    else:
        return "negative"
    phi = {0: 0}
    for i, (dst, e, _, _) in enumerate(edges):
        if i == 0:
            continue
        val = phi[i // 2] + 2 * e - 1
        if phi.setdefault(dst, val) != val:
            return "mixed"
    return "neutral"


def follow(edges: list[Edge], a: int, m: int) -> tuple[str, int, int, int, int]:
    seen = {}
    s = 0
    low = high = a.bit_length() - 1
    for i in range(513):
        if s == 0 and not (a & 1):
            return "rise", i, 0, low, high
        if (s, a) in seen:
            j = seen[s, a]
            hit = any(v == 0 and z >= j for (v, _), z in seen.items())
            return "root" if hit else "away", j, i - j, low, high
        if i == 512 or high > 24:
            return "cap", i, 0, low, high
        seen[s, a] = i
        s, e, b, _ = edges[2 * s + (a & 1)]
        a = mul(a >> 1, power(m, e)) ^ b
        low = min(low, a.bit_length() - 1)
        high = max(high, a.bit_length() - 1)
    raise RuntimeError("unreachable")


def seeds(m: int) -> set[tuple[int, int]]:
    cases = set()
    controls, _ = graph(7, 4, 35)
    for f in (
        [0x47, 0x75, 0x129, 0x155, 0x1041, 0x4155, 0x4F65, 0x5785] if m == 7 else [11]
    ):
        h = mul(m ^ 2, f) ^ 1
        hits, bases = {}, {}
        for i in range(65):
            if m == 7:
                for r in (1, 2):
                    for idx, (j, beta) in enumerate(controls):
                        a = mul(13, power(7, j))
                        c, rem = divide(
                            h ^ (beta if r == 1 else mul(beta, beta)),
                            a if r == 1 else mul(a, a),
                            4 * r,
                        )
                        if not rem:
                            hits.setdefault(r, (i, idx, c))
            v = (h & -h).bit_length() - 1
            for q in (2, 4, 8, 16):
                if q not in bases and v % q == 0:
                    k, j = split(h >> v, m, q)
                    base = mul(k, power(m, j))
                    bases[q] = (i, base)
                    cases.add((q, base))
            if i < 64:
                h = block(h, m, 1)[0]
        print("seed", m, hex(f), hits, bases)
    return cases


if __name__ == "__main__":
    for M in (7, 5):
        special = seeds(M) | {(4, 35), (2, 3)}
        cases = special | {(q, a) for q in (2, 4) for a in range(1, 128, 2)}
        stats = Counter()
        for q, a in sorted(cases):
            nodes, edges = graph(M, q, a)
            status = "open" if edges is None else label(edges)
            stats[status] += 1
            counts, first = Counter(), {}
            k, j = split(a, M, q)
            alpha = mul(k, power(M, j))
            if edges:
                for c in range(1, 128, 2):
                    p = mul(M, c)
                    h = mul(alpha, power(p, q))
                    mode = "a" if divide(h ^ 1, M ^ 2)[1] else "n"
                    rec = follow(edges, p, M)
                    key = mode + rec[0]
                    counts[key] += 1
                    if rec[0] in ("root", "away"):
                        first.setdefault(key, (p,) + rec[1:])
            print(
                "base",
                M,
                q,
                a,
                alpha,
                len(nodes),
                status,
                "*" if (q, a) in special else "-",
                dict(counts),
                first,
            )
            if (
                edges
                and len(nodes) <= 32
                and ((q, a) in special or status == "neutral")
            ):
                print("table", M, q, a, nodes, list(map(tuple, edges)))
        print("totals", M, dict(stats))
    print("complete A")
