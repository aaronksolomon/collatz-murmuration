"""Whole-loss test. Search invariant one-parameter charts, check the two-coordinate system."""

from collections import Counter


def mul(a, b):
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
    return z


def divide(a, b, q=1):
    c = 0
    for i in range((a.bit_length() - b.bit_length()) // q, -1, -1):
        if a >> (i * q + b.bit_length() - 1) & 1:
            a ^= b << (i * q)
            c |= 1 << i
    return c, a


def split(h, q):
    parts = [0] * q
    while h:
        i = h.bit_length() - 1
        parts[i % q] |= 1 << (i // q)
        h ^= 1 << i
    return parts


def strip(h, q):
    g = 0
    for r in split(h, q):
        while r:
            g, r = r, divide(g, r)[1]
    if g <= 1:
        return h, g
    a, rem = divide(h, sum(1 << (j * q) for j in range(g.bit_length()) if g >> j & 1))
    assert rem == 0
    return a, g


def H(h):
    if h & 1:
        return (h ^ 3) >> 1
    return (h ^ (h << 1) ^ (h << 2)) >> 1


def step(p, r):
    if p & 1:
        return r ^ 1, p >> 1
    return r ^ (r << 1) ^ p, r ^ (p >> 1) ^ p


def closure(k, q, j, beta):
    alpha = [k]
    for _ in range(1, q):
        alpha.append(mul(alpha[-1], 7))
    nodes = [(j, beta)]
    idx = {nodes[0]: 0}
    edges = []
    for s, (j, beta) in enumerate(nodes):
        for a in (0, 1):
            h = beta ^ (a * alpha[j])
            u = 0
            for _ in range(q):
                u += 1 - (h & 1)
                h = H(h)
            e, jj = divmod(j + u, q)
            b, rem = divide(h, alpha[jj], q)
            if rem.bit_length() > 193:
                return "degree", len(nodes), None
            key = jj, rem
            if key not in idx:
                if len(nodes) >= 512:
                    return "states", len(nodes), None
                idx[key] = len(nodes)
                nodes.append(key)
            edges.append((s, a, idx[key], e, b, u))
    losses = [r for r in edges if r[-1] == 0]
    return (
        (
            "loop"
            if any(r[0] == r[2] for r in losses)
            else "loss"
            if losses
            else "positive"
        ),
        len(nodes),
        (nodes, edges),
    )


def main():
    start = mul(5, 0x4F65) ^ 1
    h = start
    p, r = split(h, 2)
    run = 0
    longest = (0, 0)
    pool = {q: {} for q in (2, 4, 8, 16, 32, 64)}
    for i in range(8193):
        if i % 1024 == 0:
            print("orbit", i, h.bit_length() - 1)
        if i % 2 == 0:
            assert [p, r] == split(h, 2)
        for q, candidates in pool.items():
            if len(candidates) >= 48:
                continue
            for off in (0, 1):
                v = h ^ off
                if not v or (v & 1 == 0 and (v & -v).bit_length() <= q):
                    continue
                a, g = strip(v, q)
                if a & 1 and g >= 2 and a.bit_length() <= 129:
                    candidates.setdefault(a, (i, g, off))
                    if len(candidates) >= 48:
                        break
        if i == 8192:
            break
        run = run + 1 if h & 1 else 0
        if run > longest[0]:
            longest = run, i + 1 - run
        h = H(h)
        p, r = step(p, r)
    print(
        "longest loss", longest, "end degrees", p.bit_length() - 1, r.bit_length() - 1
    )
    h = start
    n, first = longest
    for i in range(first + n + 1):
        if i in (first, first + 1, first + n - 1, first + n):
            p, r = split(h, 2)
            print(
                "phase",
                i,
                "degrees",
                p.bit_length() - 1,
                r.bit_length() - 1,
                "v_x(h+1)",
                ((h ^ 1) & -(h ^ 1)).bit_length() - 1,
            )
        if i < first + n:
            h = H(h)
    for q, candidates in pool.items():
        hist = Counter()
        tests = []
        for a, (i, g, off) in candidates.items():
            k, j = a, 0
            while not divide(k, 7)[1]:
                k = divide(k, 7)[0]
                j += 1
            tests.append((k, j % q, off, i, a, g))
        if q <= 4:
            alpha = 1
            for j in range(q):
                g, off = divide(start, alpha, q)
                tests.append((1, j, off, 0, alpha, g))
                alpha = mul(alpha, 7)
        for test in tests:
            k, j, beta, i, a, g = test
            tag, states, res = closure(k, q, j, beta)
            hist[tag] += 1
            if res:
                nodes, edges = res
                print(
                    "closed",
                    q,
                    test,
                    tag,
                    states,
                    "loss examples",
                    [z for z in edges if not z[-1]][:3],
                )
                if states <= 16:
                    print(nodes, edges)
        print("graphs", q, len(tests), sorted(hist.items()))


if __name__ == "__main__":
    main()
