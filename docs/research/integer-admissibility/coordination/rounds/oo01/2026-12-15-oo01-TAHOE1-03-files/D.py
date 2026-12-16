"""OO01, final entrance checks."""

from A import block, graph, label, mul, power, split, divide
from C import linear, strip


def entrance() -> None:
    for f, i, a, q, p in [
        (0x47, 3, 35, 4, 2),
        (0x5785, 7, 35, 4, 8),
        (0x4155, 2, 1029, 8, 2),
        (0x155, 2, 21, 8, 2),
        (0x1041, 10, 5189, 8, 2),
        (0x129, 92, 403, 16, 2),
    ]:
        h = mul(5, f) ^ 1
        path = [h]
        for _ in range(i):
            h = block(h, 7, 1)[0]
            path.append(h)
        print("entry", hex(f), a, q, p, path)
        if h != mul(a, power(p, q)):
            raise ValueError(path)
    nodes, ed = graph(7, 16, 403)
    k = split(403, 7, 16)[0]
    for s in (0, 2):
        for p in range(256):
            j, beta = nodes[s]
            h = mul(mul(k, power(7, j)), power(p, 16)) ^ beta
            v, y = s, p
            loop = not s and not p & 1
            for _ in range(1 if loop else 2):
                v, e, b, _ = ed[2 * v + (y & 1)]
                y = mul(y >> 1, power(7, e)) ^ b
                h = block(h, 7, 16)[0]
                j, beta = nodes[v]
                if h != mul(mul(k, power(7, j)), power(y, 16)) ^ beta:
                    raise ValueError((s, p))
            if loop:
                if v or y != mul(7, p >> 1):
                    raise ValueError("loop")
            elif (
                v not in (0, 2) or bool(v) != (bool(s) ^ bool(p & 2)) or y != linear(p)
            ):
                raise ValueError((s, p, v, y))
    print("verified 512")


def search() -> None:
    h = mul(5, 0x4F65) ^ 1
    data = {q: {} for q in (4, 8, 16, 32, 64)}
    run = [0, 0]
    longest = [(0, 0), (0, 0)]
    for i in range(8193):
        if i % 256 == 0:
            print("progress", i, h.bit_length() - 1, [len(x) for x in data.values()])
        for q, candidates in data.items():
            if h & 1 == 0 and (h & -h).bit_length() <= q:
                continue
            a, p = strip(h, q)
            if a & 1 and p >= 2 and a.bit_length() <= 129:
                candidates.setdefault(a, (i, p))
        if i < 8192:
            h, u = block(h, 7, 1)
            run[u] += 1
            run[1 - u] = 0
            longest[u] = max(longest[u], (run[u], i + 1 - run[u]))
    print("max", longest)
    for q, candidates in data.items():
        shortlist = sorted(
            candidates,
            key=lambda a: (
                a.bit_length() - q * (candidates[a][1].bit_length() - 1),
                candidates[a][0],
            ),
        )[:128]
        print("best", q, [(a, candidates[a]) for a in shortlist[:4]])
        for idx, a in enumerate(shortlist):
            nodes, ed = graph(7, q, a)
            if not ed or label(ed) == "negative":
                continue
            i, p = candidates[a]
            k, j = split(a, 7, q)
            s = 0
            p = mul(p, strip(divide(a, mul(k, power(7, j)))[0], q)[1])
            print("hit", q, i, idx, a, s, p, k, j, label(ed), len(nodes))
            print("table", nodes, list(map(tuple, ed)))
            path = []
            h = mul(5, 0x4F65) ^ 1
            for _ in range(i):
                h = block(h, 7, 1)[0]
            for z in range(41):
                j, beta = nodes[s]
                if h != mul(mul(k, power(7, j)), power(p, q)) ^ beta:
                    raise ValueError(path)
                path.append((s, p))
                if z < 40:
                    s, e, b, _ = ed[s * 2 + (p & 1)]
                    p = mul(p >> 1, power(7, e)) ^ b
                    h = block(h, 7, q)[0]
            print("path", path)
            break
        else:
            print("no hit", q, len(shortlist))


if __name__ == "__main__":
    entrance()
    search()
    print("complete D")
