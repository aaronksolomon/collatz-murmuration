"""Four successive branch digits. Compare direct words to a transported graph."""
from collections import Counter
from itertools import product


def word(y, m, b, length):
    ans = 0
    for j in range(length):
        e = y % 2
        ans += e << j
        y = b * (m*y + 1 if e else y) // 2
    return ans


def graph(q, m, b, a, c, r):
    # Number of matching inputs y mod 2**r for critical state a*y+c.
    if r == 0:
        return 1
    if c % 2:
        return 0
    size = 1 << r
    h = m * a * pow(q, -1, size) % size
    smaller = size // 2
    return (graph(q, m, b, b*a % smaller, (b*c//2) % smaller, r-1)
            + graph(q, m, b, b*h % smaller, (b*(m*c+1-h)//2) % smaller, r-1))


def test(q):
    slopes = range(1, 16, 2)
    hist = Counter()
    maximum = -1
    best = None
    seeds = 0
    for m, b in product((1, 7, 9, 15), range(1, 8, 2)):
        original = [word(y, q, 1, 4) for y in range(16)]
        other = [word(y, m, b, 4) for y in range(16)]
        assert len(set(original)) == len(set(other)) == 16
        for a, c in product(slopes, range(16)):
            ok = [original[y] == other[(a*y+c) % 16] for y in range(16)]
            count = sum(ok)
            assert ok[:8] == ok[8:]
            assert count == graph(q, m, b, a, c, 4)
            if count == 16:
                for y in range(16):
                    w = a*y+c
                    assert w % 2 == y % 2
                    yp = (q*y+1 if y % 2 else y)//2
                    wp = b*(m*w+1 if w % 2 else w)//2
                    assert (wp - a*yp - c) % 8 == 0
                assert c == 0 and b == 1 and (m-q) % 8 == 0
            if a == 1 and c == 0:
                seeds = max(seeds, count)
            hist[count] += 1
            if count > maximum:
                maximum = count
                best = m, b, a, c
    assert sum(hist.values()) == 2048
    print(q, sum(hist.values()), *(hist[i] for i in range(0, 17, 2)),
          maximum, *best, seeds, sep=",", flush=True)


print("q,total,n0,n2,n4,n6,n8,n10,n12,n14,n16,max,m,b,A,B,seed_max")
for q in range(1, 16, 2):
    test(q)
