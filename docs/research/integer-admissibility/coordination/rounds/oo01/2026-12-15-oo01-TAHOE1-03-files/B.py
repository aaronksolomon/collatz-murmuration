"""Additional phases and exact witness replays for OO01."""

from collections import Counter
from A import block, divide, graph, label, mul, power, split


def remove(h: int, m: int, q: int) -> int:
    k, j = split(h, m, q)
    for g in range(3, 1 << ((k.bit_length() - 1) // q + 1), 2):
        gq = power(g, q)
        while k and not divide(k, gq)[1]:
            k = divide(k, gq)[0]
    return mul(k, power(m, j))


def table(m: int, q: int, a: int):
    nodes, edges = graph(m, q, a)
    print("graph", m, q, a, label(edges), nodes, list(map(tuple, edges)))
    return nodes, edges


def phases() -> None:
    for f in [0x47, 0x75, 0x129, 0x155, 0x1041, 0x4155, 0x4F65, 0x5785]:
        hs = [mul(5, f) ^ 1]
        for _ in range(128):
            hs.append(block(hs[-1], 7, 1)[0])
        for a in [7, 35, 107, 119]:
            nodes, edges = graph(7, 4, a)
            k = split(a, 7, 4)[0]
            for r in [1, 2]:
                for i, h in enumerate(hs):
                    for s, (j, b) in enumerate(nodes):
                        alpha = mul(k, power(7, j))
                        p, rem = divide(h ^ power(b, r), power(alpha, r), 4 * r)
                        if rem:
                            continue
                        path = []
                        for z in range(17):
                            path.append((s, p))
                            j, b = nodes[s]
                            expect = power(mul(mul(k, power(7, j)), power(p, 4)) ^ b, r)
                            if h != expect:
                                raise ValueError(path)
                            if z < 16:
                                s, e, b, _ = edges[2 * s + (p & 1)]
                                p = mul(p >> 1, power(7, e)) ^ b
                                h = block(h, 7, 4 * r)[0]
                        print("hit", hex(f), a, r, i, path)
                        break
                    else:
                        continue
                    break
        for q in (4, 8):
            count = Counter()
            found = []
            for i, h in enumerate(hs[:33]):
                v = (h & -h).bit_length() - 1
                if v % q:
                    continue
                a = remove(h >> v, 7, q)
                if a.bit_length() > 33:
                    count["large"] += 1
                    continue
                nodes, edges = graph(7, q, a)
                tag = label(edges) if edges else "open"
                count[tag] += 1
                if tag in ("neutral", "mixed"):
                    found.append((i, a, tag, len(nodes)))
            print("other", hex(f), q, dict(count), found)


def witnesses() -> None:
    for m, q, a in [(7, 4, 11), (7, 2, 81), (5, 4, 11), (5, 4, 19)]:
        nodes, edges = table(m, q, a)
        k = split(a, m, q)[0]
        counts = Counter()
        examples = set()
        for c in range(1, 128, 2):
            p = mul(m, c)
            f, rem = divide(mul(a, power(p, q)) ^ 1, m ^ 2)
            if rem:
                counts["auxiliary"] += 1
                continue
            s = 0
            seen, path, roots = {}, [], []
            for i in range(513):
                j, b = nodes[s]
                if mul(m ^ 2, f) ^ 1 != mul(mul(k, power(m, j)), power(p, q)) ^ b:
                    raise ValueError(path)
                if not s:
                    roots.append((i, p, p.bit_length() - 1, divide(p, m)[1]))
                if not s and not p & 1:
                    counts["rise"] += 1
                    break
                if (s, p) in seen:
                    lo = seen[s, p]
                    kind = (
                        "root" if not s or any(y[0] >= lo for y in roots) else "away",
                        bool(lo),
                        len({y[2] for y in roots}) == 1,
                    )
                    counts[kind] += 1
                    if kind not in examples:
                        print("witness", m, q, a, c, kind, lo, roots, path)
                        examples.add(kind)
                    break
                if i == 512 or p.bit_length() > 25:
                    counts["cap"] += 1
                    break
                seen[s, p] = i
                path.append((s, p, f))
                s, e, b, _ = edges[2 * s + (p & 1)]
                p = mul(p >> 1, power(m, e)) ^ b
                for _ in range(q):
                    f = (mul(m, f) ^ 1) >> 1 if f & 1 else f >> 1
        print("replayed", m, q, a, dict(counts))


def deeper() -> None:
    for a in (7, 35, 107, 119):
        nodes, edges = table(7, 4, a)
        phi = {0: 0}
        for i, (dst, e, _, _) in enumerate(edges):
            if i:
                val = phi[i // 2] + 2 * e - 1
                if phi.setdefault(dst, val) != val:
                    raise ValueError(phi)
        print("potential", a, phi)
        counts = Counter()
        for c in range(1, 8192, 2):
            p = mul(7, c)
            s = 0
            seen = {}
            for i in range(4097):
                if not s and not p & 1:
                    counts["rise"] += 1
                    break
                if (s, p) in seen:
                    h = mul(a, power(mul(7, c), 4))
                    print(
                        "capture",
                        a,
                        c,
                        seen[s, p],
                        i,
                        divide(h ^ 1, 5)[1],
                        divide(mul(h, h) ^ 1, 5)[1],
                    )
                    counts["capture"] += 1
                    break
                if i == 4096 or p.bit_length() > 25:
                    print("capped", a, c, i, s, p)
                    counts["cap"] += 1
                    break
                seen[s, p] = i
                s, e, b, _ = edges[2 * s + (p & 1)]
                p = mul(p >> 1, power(7, e)) ^ b
            if c % 512 == 511:
                print("check", a, c, dict(counts))


if __name__ == "__main__":
    phases()
    witnesses()
    deeper()
    print("complete B")
