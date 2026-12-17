"""Rebuild W and compare linear reverse lists with the original eight states."""

from collections import Counter, defaultdict


def m(u):
    return u ^ (u << 1) ^ (u << 2)


def mod(u):
    while u >= 4:
        u ^= 7 << (u.bit_length() - 3)
    return u


def linear(u):
    return u ^ (u >> 1) ^ (u >> 2)


def witness():
    rows = {}
    for root, positions in [(233, [2, 3, 4]), (139, [0]), (175, [0]), (161, [0, 1, 3])]:
        assert mod(root) == 0 and root & 1 and root.bit_length() == 8
        s, u = 0, root
        for i in range(max(positions) + 1):
            a, b = u & 1, (u >> 1) & 1
            assert s or a
            v = linear(u)
            t = 2 * b if not s else 0 if b else 4 if (s == 2) == bool(a) else 2
            if i in positions:
                rows[root, i] = (s, u, t, v)
            s, u = t, v
    print("W", rows)
    for state in (0, 2, 4):
        totals = []
        for k in (0, 2):
            values = [r[k + 1] for r in rows.values() if r[k] == state]
            totals.append(
                [len(values)]
                + [sum((u >> j) & 1 for u in values) for j in range(7, -1, -1)]
            )
        assert totals[0] == totals[1]
        print("W state, count and columns", state, totals[0])


ED = [
    (0, 1, 0),
    (1, 0, 0),
    (0, 1, 1),
    (2, 1, 2),
    (3, 0, 0),
    (4, 0, 0),
    (2, 1, 0),
    (5, 1, 3),
    (2, 1, 1),
    (6, 0, 0),
    (7, 1, 1),
    (1, 0, 0),
    (0, 1, 1),
    (1, 1, 2),
    (2, 0, 0),
    (5, 0, 0),
]


def direct(root, limit):
    s, u = 0, root
    seen = set()
    ret = None
    for i in range(limit + 1):
        if i and s == 0 and ret is None:
            ret = u, i
        if s == 0 and not u & 1:
            return ret, False, i
        if (s, u) in seen:
            return ret, True, i
        seen.add((s, u))
        if i == limit:
            raise AssertionError(root)
        s, e, b = ED[2 * s + (u & 1)]
        u = (m(u >> 1) if e else u >> 1) ^ b


def period(u):
    return 1 << max(0, (u.bit_length() - 1).bit_length())


def capture(u):
    while u & 1:
        prev = u
        for _ in range(period(u)):
            v = linear(u)
            if u & 1 and not v & 1 and not (prev ^ v).bit_count() % 2:
                if not u & 2:
                    return False
                assert mod(v) == 2
                u = v >> 1
                break
            u = v
        else:
            return True
    return False


def reverse(B):
    preds = set()
    if mod(B) != 1:
        return preds
    for loss in (0, 1):
        target = B << loss
        p = period(target)
        assert p <= 16
        orbit = [target]
        for _ in range(1, p):
            orbit.append(linear(orbit[-1]))
        assert linear(orbit[-1]) == target
        for i in range(1, p + 1):
            u = orbit[-i]
            prev = orbit[(-i - 1) % p]
            if (target ^ u).bit_count() % 2:
                continue
            if u & 1:
                preds.add((u, 2 * i + loss))
            if prev & 1 and (not prev & 2 or not u & 1):
                break
        else:
            raise AssertionError(target)
    return preds


def check():
    incoming = defaultdict(set)
    counts = Counter()
    high = 0
    for u in range(1, 8192, 2):
        ret, cap, n = direct(u, 512)
        assert cap == capture(u), u
        high = max(high, n)
        if ret and ret[0] < 4096:
            incoming[ret[0]].add((u, ret[1]))
        if cap and not mod(u):
            counts[u.bit_length() - 1] += 1
    print(
        "4096 odd inputs, max blocks and captured entries by degree",
        high,
        sorted(counts.items()),
    )
    hist = Counter()
    for B in range(4096):
        assert reverse(B) == incoming[B], (B, reverse(B), incoming[B])
        hist[len(incoming[B])] += 1
    for B in (91, max(incoming, key=lambda k: len(incoming[k]))):
        print("target, sources with block lengths", B, sorted(incoming[B]))
    print("4096 targets: fibre size histogram", sorted(hist.items()))
    pairs = Counter()
    for w in range(4, 1024, 2):
        if mod(w) != 1:
            continue
        sq = sum(((w >> j) & 1) << (2 * j) for j in range(10))
        u = 1 ^ (sq << 1) ^ (sq << 2)
        for v, goal in [(u, True), (u ^ 36, False)]:
            assert not mod(v) and v % 4 == 1 and v.bit_count() % 2
            ret, cap, n = direct(v, 128)
            assert cap == goal == capture(v) and ret[1] == 2
        pairs[u.bit_length() - 1] += 1
    print("matched pairs by degree", sorted(pairs.items()))


if __name__ == "__main__":
    witness()
    check()
